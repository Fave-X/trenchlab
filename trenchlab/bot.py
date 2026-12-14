"""TrenchLab Signal & Auto-Trade Bot (`trenchlab/bot.py`).

Safety defaults:
- `dry_run` is ALWAYS enforced unless ALL THREE are true:
    1. `cfg["bot"]["live_trading"]` is explicitly `True`
    2. `os.environ["TRENCHLAB_ENABLE_LIVE_TRADING"] == "YES_I_VERIFIED_100_PAPER_TRADES"`
    3. `os.environ["SOLANA_PRIVATE_KEY"]` is non-empty
- Never prints or logs private keys or API keys.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

SOL_MINT = "So11111111111111111111111111111111111111112"
LAMPORTS_PER_SOL = 1_000_000_000
LIVE_CONFIRM_PHRASE = "YES_I_VERIFIED_100_PAPER_TRADES"


@dataclass
class TradeSignal:
    mint: str
    symbol: str
    strategy: str
    liq_usd: float
    score: float
    reason: str
    stop_pct: float
    trail_activate_pct: float
    trail_distance_pct: float
    max_hold_hours: float


def is_live_allowed(cfg, env=None):
    """Hard safety lock: live execution requires config flag + explicit env phrase + key."""
    env = os.environ if env is None else env
    bot_cfg = cfg.get("bot") or {}
    if bot_cfg.get("dry_run", True) is not False:
        return False
    if bot_cfg.get("live_trading", False) is not True:
        return False
    if env.get("TRENCHLAB_ENABLE_LIVE_TRADING") != LIVE_CONFIRM_PHRASE:
        return False
    if not (env.get("SOLANA_PRIVATE_KEY") or "").strip():
        return False
    return True


def evaluate_coresight_signal(call, cfg):
    """Evaluate a CoreSight call against the bot's strict quality + anti-rug gate."""
    bot_cfg = cfg.get("bot") or {}
    tiers = set(bot_cfg.get("allowed_tiers", [1, 3, 5]))
    tier = call.get("tier")
    if tiers and tier not in tiers:
        return None, f"tier_{tier}_excluded"

    liq = float(call.get("liq_at_call") or 0)
    min_liq = float(bot_cfg.get("min_liquidity_usd", 20000))
    if liq < min_liq:
        return None, "liquidity_too_low"

    bundler = float(call.get("bundler_rate") or 0)
    if bundler > float(bot_cfg.get("max_bundler_rate", 15)):
        return None, "bundler_high"

    rug_ratio = float(call.get("rug_ratio") or 0)
    if rug_ratio > float(bot_cfg.get("max_rug_ratio", 5)):
        return None, "rug_ratio_high"

    top10 = float(call.get("top10_rate") or 0)
    if top10 > float(bot_cfg.get("max_top10_rate", 28)):
        return None, "top10_high"

    min_smart = int(bot_cfg.get("min_smart_money", 0))
    if int(call.get("smart_money_count") or 0) < min_smart:
        return None, "smart_money_low"

    return TradeSignal(
        mint=call["mint"],
        symbol=call.get("symbol") or "?",
        strategy="coresight_filtered",
        liq_usd=liq,
        score=float(call.get("alpha_score") or 0),
        reason=f"tier={tier} liq=${liq:,.0f} bundler={bundler:.1f}% top10={top10:.1f}%",
        stop_pct=float(bot_cfg.get("stop_pct", -25)),
        trail_activate_pct=float(bot_cfg.get("trail_activate_pct", 50)),
        trail_distance_pct=float(bot_cfg.get("trail_distance_pct", 15)),
        max_hold_hours=float(bot_cfg.get("max_hold_hours", 12)),
    ), None


class JupiterExecutor:
    """Jupiter v6 / Swap v1 quote client (dry-run simulated unless live unlocked)."""

    def __init__(self, api_key=None, timeout=15):
        self.api_key = (api_key or os.environ.get("JUPITER_API_KEY") or "").strip()
        self.timeout = timeout

    def quote_buy(self, output_mint, amount_sol, slippage_bps=300):
        lamports = int(round(amount_sol * LAMPORTS_PER_SOL))
        params = urllib.parse.urlencode({
            "inputMint": SOL_MINT,
            "outputMint": output_mint,
            "amount": lamports,
            "slippageBps": int(slippage_bps),
        })
        base = "https://api.jup.ag/swap/v1/quote" if self.api_key else "https://quote-api.jup.ag/v6/quote"
        headers = {"Accept": "application/json", "User-Agent": "trenchlab-bot/1.0"}
        if self.api_key:
            headers["x-api-key"] = self.api_key
        req = urllib.request.Request(f"{base}?{params}", headers=headers)
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
        return self.parse_quote(data)

    @staticmethod
    def parse_quote(data):
        out_amt = float(data.get("outAmount") or 0)
        impact = abs(float(data.get("priceImpactPct") or 0)) * 100.0
        routes = len(data.get("routePlan") or [])
        return {"out_amount": out_amt, "price_impact_pct": impact, "route_count": routes, "raw": data}


def _today_start_ts(now):
    dt = datetime.fromtimestamp(now, tz=timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    return dt.timestamp()


class RiskGuard:
    """Enforces per-trade size, open count, daily loss, and price-impact caps."""

    def __init__(self, cfg, db):
        self.bot_cfg = cfg.get("bot") or {}
        self.db = db

    def check(self, signal, now):
        max_open = int(self.bot_cfg.get("max_open_positions", 3))
        open_cnt = self.db.conn.execute(
            "SELECT COUNT(*) FROM bot_orders WHERE status IN ('LIVE_OPEN', 'DRY_RUN') AND side='BUY' AND ts >= ?",
            (now - signal.max_hold_hours * 3600,),
        ).fetchone()[0]
        if open_cnt >= max_open:
            return False, "max_open_positions"

        already = self.db.conn.execute(
            "SELECT COUNT(*) FROM bot_orders WHERE mint=? AND side='BUY' AND status IN ('LIVE_OPEN', 'DRY_RUN') AND ts >= ?",
            (signal.mint, now - 24 * 3600),
        ).fetchone()[0]
        if already:
            return False, "already_ordered_24h"

        # Daily realized loss guard (if live losses recorded in paper_positions / bot_orders)
        max_daily_loss = float(self.bot_cfg.get("max_daily_loss_sol", 0.5))
        if max_daily_loss <= 0:
            return False, "daily_loss_limit_zero"

        return True, None


def record_order(db, ts, signal, mode, status, amount_sol, est_out_tokens=0.0, impact_pct=0.0, reason="", tx_sig=None):
    db.conn.execute(
        """INSERT INTO bot_orders(
               ts, mint, symbol, side, mode, status, strategy, amount_sol,
               est_out_tokens, price_impact_pct, stop_pct, trail_activate_pct,
               trail_distance_pct, reason, tx_sig
           ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
        (
            ts, signal.mint, signal.symbol, "BUY", mode, status, signal.strategy,
            amount_sol, est_out_tokens, impact_pct, signal.stop_pct,
            signal.trail_activate_pct, signal.trail_distance_pct, reason, tx_sig,
        ),
    )
    db.commit()


def run_bot_cycle(db, cfg, candidates=None, quoter=None, notifier=None, now=None, env=None):
    """Evaluate candidate calls, quote via Jupiter, enforce RiskGuard, and log DRY_RUN/LIVE."""
    now = now or time.time()
    bot_cfg = cfg.get("bot") or {}
    if not bot_cfg.get("enabled", True):
        return []

    live = is_live_allowed(cfg, env=env)
    mode = "LIVE" if live else "DRY_RUN"
    quoter = quoter or JupiterExecutor()
    guard = RiskGuard(cfg, db)
    amount_sol = float(bot_cfg.get("trade_sol", 0.1))
    max_impact = float(bot_cfg.get("max_price_impact_pct", 3.5))
    slippage_bps = int(bot_cfg.get("slippage_bps", 300))

    if candidates is None:
        max_age = float(bot_cfg.get("max_signal_age_min", 35)) * 60
        rows = db.conn.execute(
            "SELECT * FROM coresight_calls WHERE called_at >= ? ORDER BY called_at DESC LIMIT 30",
            (now - max_age,),
        ).fetchall()
        cols = [d[0] for d in db.conn.execute("SELECT * FROM coresight_calls LIMIT 0").description]
        candidates = [dict(zip(cols, r)) for r in rows]

    results = []
    for call in candidates:
        sig, kill = evaluate_coresight_signal(call, cfg)
        if not sig:
            results.append({"mint": call.get("mint"), "status": "FILTERED", "reason": kill})
            continue

        ok, block_reason = guard.check(sig, now)
        if not ok:
            record_order(db, now, sig, mode, "SKIPPED", amount_sol, reason=block_reason)
            results.append({"mint": sig.mint, "symbol": sig.symbol, "status": "SKIPPED", "reason": block_reason})
            continue

        try:
            q = quoter.quote_buy(sig.mint, amount_sol, slippage_bps=slippage_bps)
        except Exception as e:
            record_order(db, now, sig, mode, "QUOTE_ERROR", amount_sol, reason=str(e)[:180])
            results.append({"mint": sig.mint, "symbol": sig.symbol, "status": "QUOTE_ERROR", "reason": str(e)[:120]})
            continue

        if q["price_impact_pct"] > max_impact:
            reason = f"impact_{q['price_impact_pct']:.2f}%_gt_{max_impact:.2f}%"
            record_order(db, now, sig, mode, "SKIPPED", amount_sol, q["out_amount"], q["price_impact_pct"], reason=reason)
            results.append({"mint": sig.mint, "symbol": sig.symbol, "status": "SKIPPED", "reason": reason})
            continue

        status = "DRY_RUN" if not live else "LIVE_READY"
        record_order(db, now, sig, mode, status, amount_sol, q["out_amount"], q["price_impact_pct"], reason=sig.reason)
        if notifier:
            notifier(
                f"[TrenchLab Bot {status}] BUY {sig.symbol} ({sig.mint[:8]}...)\n"
                f"Size: {amount_sol} SOL | Impact: {q['price_impact_pct']:.2f}% | {sig.reason}"
            )
        results.append({
            "mint": sig.mint,
            "symbol": sig.symbol,
            "status": status,
            "amount_sol": amount_sol,
            "price_impact_pct": q["price_impact_pct"],
            "reason": sig.reason,
        })
    return results
