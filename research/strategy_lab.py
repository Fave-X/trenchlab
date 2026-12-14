"""Walk-forward strategy audit across CoreSight calls (777 calls + real OHLCV candles)
and TrenchLab on-chain pool history (39,798 pools / 259,680 samples).

Usage:
    python research/strategy_lab.py <trenchlab.db> <backup-Thu.db> [--no-candles]
"""
import argparse
import json
import math
import sqlite3
import statistics
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

GECKO = "https://api.geckoterminal.com/api/v2"
UA = "trenchlab-research/1.0"
ROUND_TRIP_COST = 0.04  # 4% realistic slippage + DEX + priority fee
STAKE_USD = 25.0


def _get_json(url, timeout=15):
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception:
        return 0, None


def fetch_token_candles(mint, called_at, cache):
    if mint in cache:
        return cache[mint]
    time.sleep(0.45)
    code, body = _get_json(f"{GECKO}/networks/solana/tokens/{mint}/pools?page=1")
    if code == 429:
        time.sleep(3.0)
        code, body = _get_json(f"{GECKO}/networks/solana/tokens/{mint}/pools?page=1")
    if code != 200 or not body or not body.get("data"):
        cache[mint] = []
        return []
    # Pick highest-liquidity pool
    pools = sorted(
        body["data"],
        key=lambda p: float(((p.get("attributes") or {}).get("reserve_in_usd")) or 0),
        reverse=True,
    )
    pool_addr = pools[0]["attributes"]["address"]
    # Fetch 5m candles covering [called_at, called_at + 12h] (144 candles -> limit=200)
    before_ts = int(called_at + 14 * 3600)
    time.sleep(0.45)
    code2, body2 = _get_json(
        f"{GECKO}/networks/solana/networks/solana/pools/{pool_addr}/ohlcv/minute?aggregate=5&before_timestamp={before_ts}&limit=200"
    )
    if code2 == 404:
        code2, body2 = _get_json(
            f"{GECKO}/networks/solana/pools/{pool_addr}/ohlcv/minute?aggregate=5&before_timestamp={before_ts}&limit=200"
        )
    if code2 == 429:
        time.sleep(3.0)
        code2, body2 = _get_json(
            f"{GECKO}/networks/solana/pools/{pool_addr}/ohlcv/minute?aggregate=5&before_timestamp={before_ts}&limit=200"
        )
    ohlcv = (((body2 or {}).get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []
    # Sort oldest first: [ts, open, high, low, close, vol]
    ohlcv = sorted(ohlcv, key=lambda c: c[0])
    cache[mint] = ohlcv
    return ohlcv


def simulate_candle_trade(candles, entry_ts, stop_pct, trail_arm_pct, trail_dist_pct, fixed_tp_pct=None, max_hold_s=12 * 3600):
    """Simulate realistic entry at `entry_ts` close/open and exit across 5m candles."""
    if not candles:
        return None
    entry_c = None
    start_idx = 0
    for i, c in enumerate(candles):
        if c[0] >= entry_ts - 300:
            entry_c = c
            start_idx = i
            break
    if entry_c is None or entry_c[0] > entry_ts + 1800:
        return None
    entry_px = float(entry_c[4] or entry_c[1] or 0)
    if entry_px <= 0:
        return None

    stop_px = entry_px * (1.0 + stop_pct / 100.0)
    peak_px = entry_px
    trail_armed = False
    trail_stop_px = 0.0
    exit_px = entry_px
    reason = "time"

    for c in candles[start_idx + 1 :]:
        ts, o, h, l, close, _ = c
        if ts - entry_ts > max_hold_s:
            exit_px = float(close or o or entry_px)
            reason = "time"
            break
        o, h, l, close = float(o), float(h), float(l), float(close)
        # Conservative order: check stop before high on same bar
        if l <= stop_px:
            exit_px = stop_px
            reason = "stop"
            break
        if fixed_tp_pct is not None and h >= entry_px * (1.0 + fixed_tp_pct / 100.0):
            exit_px = entry_px * (1.0 + fixed_tp_pct / 100.0)
            reason = "tp"
            break
        if h > peak_px:
            peak_px = h
            if trail_arm_pct is not None and (peak_px / entry_px - 1.0) * 100.0 >= trail_arm_pct:
                trail_armed = True
                trail_stop_px = peak_px * (1.0 - trail_dist_pct / 100.0)
        if trail_armed and l <= trail_stop_px:
            exit_px = trail_stop_px
            reason = "trail"
            break
        exit_px = close

    gross_ret = exit_px / entry_px - 1.0
    net_ret = (1.0 + gross_ret) * (1.0 - ROUND_TRIP_COST) - 1.0
    return {"net_pct": net_ret * 100.0, "pnl_usd": STAKE_USD * net_ret, "reason": reason}


def summarize_trades(trades):
    if not trades:
        return {"n": 0, "win_pct": 0.0, "avg_pct": 0.0, "med_pct": 0.0, "exp_usd": 0.0, "total_usd": 0.0}
    wins = sum(1 for t in trades if t["net_pct"] > 0)
    nets = [t["net_pct"] for t in trades]
    pnls = [t["pnl_usd"] for t in trades]
    return {
        "n": len(trades),
        "win_pct": round(100.0 * wins / len(trades), 1),
        "avg_pct": round(statistics.mean(nets), 2),
        "med_pct": round(statistics.median(nets), 2),
        "exp_usd": round(statistics.mean(pnls), 2),
        "total_usd": round(sum(pnls), 2),
    }


def summarize_peaks(rows):
    if not rows:
        return {"n": 0, "med_peak": 0.0, "p2x": 0.0, "p5x": 0.0, "p10x": 0.0}
    peaks = [r["peak_multiple"] for r in rows if r["peak_multiple"] is not None]
    if not peaks:
        return {"n": 0, "med_peak": 0.0, "p2x": 0.0, "p5x": 0.0, "p10x": 0.0}
    return {
        "n": len(peaks),
        "med_peak": round(statistics.median(peaks), 2),
        "p2x": round(100.0 * sum(1 for x in peaks if x >= 2.0) / len(peaks), 1),
        "p5x": round(100.0 * sum(1 for x in peaks if x >= 5.0) / len(peaks), 1),
        "p10x": round(100.0 * sum(1 for x in peaks if x >= 10.0) / len(peaks), 1),
    }


def audit_coresight(db_path, fetch_candles=True):
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute("SELECT * FROM coresight_calls WHERE peak_multiple IS NOT NULL ORDER BY called_at ASC")]
    con.close()

    split = int(len(rows) * 0.6)
    train, test = rows[:split], rows[split:]

    rules = [
        ("ALL_CALLS", lambda r: True),
        ("TIER_1", lambda r: r["tier"] == 1),
        ("TIER_2", lambda r: r["tier"] == 2),
        ("TIER_3", lambda r: r["tier"] == 3),
        ("TIER_5", lambda r: r["tier"] == 5),
        ("BUNDLER_0", lambda r: (r["bundler_rate"] or 0) == 0),
        ("BUNDLER_LE_15", lambda r: (r["bundler_rate"] or 999) <= 15),
        ("RUG_0", lambda r: (r["rug_ratio"] or 0) == 0),
        ("TOP10_LE_25", lambda r: (r["top10_rate"] or 999) <= 25),
        ("SMART_5_PLUS", lambda r: (r["smart_money_count"] or 0) >= 5),
        ("LIQ_GE_20K", lambda r: (r["liq_at_call"] or 0) >= 20000),
        ("RULE_E_CURRENT", lambda r: (r["liq_at_call"] or 0) >= 10000 and (r["bundler_rate"] or 0) <= 20 and (r["rug_ratio"] or 0) <= 10 and (r["top10_rate"] or 0) <= 30),
        ("T1_OR_T5_CLEAN", lambda r: r["tier"] in (1, 5) and (r["bundler_rate"] or 0) <= 15 and (r["rug_ratio"] or 0) <= 10 and (r["liq_at_call"] or 0) >= 10000),
        ("CLEAN_HIGH_LIQ", lambda r: (r["liq_at_call"] or 0) >= 20000 and (r["bundler_rate"] or 0) <= 15 and (r["top10_rate"] or 0) <= 28 and (r["rug_ratio"] or 0) <= 5),
        ("ALPHA_GE_60_CLEAN", lambda r: (r["alpha_score"] or 0) >= 60 and (r["bundler_rate"] or 0) <= 20 and (r["top10_rate"] or 0) <= 30),
    ]

    factor_table = []
    for name, fn in rules:
        tr = summarize_peaks([r for r in train if fn(r)])
        te = summarize_peaks([r for r in test if fn(r)])
        factor_table.append((name, tr, te))

    candle_results = []
    if fetch_candles:
        # Take last 55 calls from test slice that pass >= $10k liq OR all CLEAN_HIGH_LIQ / T1_OR_T5_CLEAN in test
        cand_pool = [r for r in test if (r["liq_at_call"] or 0) >= 10000][-55:]
        cache = {}
        print(f"Fetching historical 5m candles for {len(cand_pool)} out-of-sample CoreSight calls...", flush=True)
        for r in cand_pool:
            fetch_token_candles(r["mint"], r["called_at"], cache)
        covered = sum(1 for r in cand_pool if cache.get(r["mint"]))
        print(f"Candle coverage: {covered}/{len(cand_pool)}", flush=True)

        strategies = [
            ("ALL_LIQ10K", lambda r: True),
            ("RULE_E_CURRENT", lambda r: (r["bundler_rate"] or 0) <= 20 and (r["rug_ratio"] or 0) <= 10 and (r["top10_rate"] or 0) <= 30),
            ("CLEAN_HIGH_LIQ", lambda r: (r["liq_at_call"] or 0) >= 20000 and (r["bundler_rate"] or 0) <= 15 and (r["top10_rate"] or 0) <= 28),
            ("T1_OR_T5_CLEAN", lambda r: r["tier"] in (1, 5) and (r["bundler_rate"] or 0) <= 15),
        ]
        exits = [
            ("S-15_T+30/10", -15, 30, 10, None),
            ("S-25_T+50/15", -25, 50, 15, None),
            ("S-25_TP2x", -25, None, None, 100),
            ("S-35_T+40/15", -35, 40, 15, None),
        ]
        for sname, sfn in strategies:
            subset = [r for r in cand_pool if sfn(r) and cache.get(r["mint"])]
            for delay_lbl, delay_s in [("15m_Starter", 900), ("1m_Pro", 60)]:
                for ex_lbl, stop_p, arm_p, dist_p, tp_p in exits:
                    trades = []
                    for r in subset:
                        t = simulate_candle_trade(cache[r["mint"]], r["called_at"] + delay_s, stop_p, arm_p, dist_p, tp_p)
                        if t:
                            trades.append(t)
                    candle_results.append((sname, delay_lbl, ex_lbl, summarize_trades(trades)))
    return len(train), len(test), factor_table, candle_results


def audit_pools(db_path):
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    pools = [dict(r) for r in con.execute("SELECT * FROM pools WHERE first_seen_ts IS NOT NULL ORDER BY first_seen_ts ASC")]
    # Map cluster info by token_mint
    clusters = {}
    for r in con.execute("SELECT token_mint, metrics FROM clusters"):
        try:
            clusters[r["token_mint"]] = json.loads(r["metrics"] or "{}")
        except Exception:
            pass
    # Map first observation with metrics
    obs = {}
    for r in con.execute("SELECT pool_address, ts, metrics FROM observations WHERE metrics IS NOT NULL ORDER BY ts ASC"):
        addr = r["pool_address"]
        if addr in obs:
            continue
        try:
            m = json.loads(r["metrics"] or "{}")
        except Exception:
            continue
        ct = m.get("created_ts")
        obs[addr] = {
            "age_hours": (r["ts"] - ct) / 3600.0 if ct else None,
            "buys_h1": m.get("buys_h1"),
            "sells_h1": m.get("sells_h1"),
            "unique_buyers_h1": m.get("buyers_h1"),
            "vol_h1": m.get("vol_h1"),
            "liquidity_usd": m.get("liquidity_usd"),
        }
    # Load samples grouped by pool
    samples = {}
    for r in con.execute("SELECT pool_address, ts, price_usd, liquidity_usd FROM samples ORDER BY pool_address, ts"):
        samples.setdefault(r["pool_address"], []).append((r["ts"], r["price_usd"], r["liquidity_usd"]))
    con.close()

    split = int(len(pools) * 0.6)
    train_addrs = {p["pool_address"] for p in pools[:split]}
    test_addrs = {p["pool_address"] for p in pools[split:]}

    def eval_pool(p, stop_pct, arm_pct, dist_pct):
        s_list = samples.get(p["pool_address"]) or []
        if len(s_list) < 3:
            return None
        # Filter obvious data-gap / 0-liq artifacts
        entry_ts, entry_px, entry_liq = s_list[0]
        if not entry_px or entry_px <= 0 or not entry_liq or entry_liq <= 0:
            return None
        peak_px = entry_px
        trail_armed = False
        trail_stop = 0.0
        stop_px = entry_px * (1.0 + stop_pct / 100.0)
        exit_px = entry_px
        prev_px = entry_px
        for ts, px, liq in s_list[1:]:
            if ts - entry_ts > 24 * 3600:
                break
            if not px or px <= 0 or not liq or liq <= 0:
                continue
            # Reject impossible >50x single-step glitch
            if px / prev_px > 50 or prev_px / px > 50:
                return None
            prev_px = px
            if px <= stop_px:
                exit_px = px
                break
            if px > peak_px:
                peak_px = px
                if (peak_px / entry_px - 1.0) * 100.0 >= arm_pct:
                    trail_armed = True
                    trail_stop = peak_px * (1.0 - dist_pct / 100.0)
            if trail_armed and px <= trail_stop:
                exit_px = px
                break
            exit_px = px
        gross = exit_px / entry_px - 1.0
        net = (1.0 + gross) * (1.0 - ROUND_TRIP_COST) - 1.0
        return {"net_pct": net * 100.0, "pnl_usd": STAKE_USD * net}

    formats = [
        ("ALL_TRACKED_BASELINE", lambda p, o, c: o and (o["liquidity_usd"] or 0) >= 10000),
        ("EARLY_HIGH_BUYERS_CLEAN", lambda p, o, c: o and c and (o["age_hours"] or 99) <= 2.0 and (o["liquidity_usd"] or 0) >= 20000 and (o["unique_buyers_h1"] or 0) >= 100 and (c["largest_cluster_pct"] or 99) < 15 and (c["fresh_pct"] or 99) < 20),
        ("VELOCITY_BREAKOUT", lambda p, o, c: o and (o["liquidity_usd"] or 0) >= 30000 and (o["vol_h1"] or 0) >= 2.0 * (o["liquidity_usd"] or 1) and (o["buys_h1"] or 0) > 1.5 * (o["sells_h1"] or 1) and (not c or (c["largest_cluster_pct"] or 0) < 15)),
        ("BROAD_RETAIL_ZERO_CABAL", lambda p, o, c: o and c and (o["liquidity_usd"] or 0) >= 35000 and (o["unique_buyers_h1"] or 0) >= 150 and (c["largest_cluster_pct"] or 99) < 10 and (c["same_slot_pct"] or 99) == 0 and (c["fresh_pct"] or 99) < 15),
    ]

    results = []
    for fname, ffn in formats:
        for ex_lbl, stop_p, arm_p, dist_p in [("S-10_T+20/10", -10, 20, 10), ("S-15_T+30/10", -15, 30, 10), ("S-25_T+50/15", -25, 50, 15)]:
            tr_trades, te_trades = [], []
            for p in pools:
                addr = p["pool_address"]
                o = obs.get(addr)
                c = clusters.get(p["token_mint"])
                if not ffn(p, o, c):
                    continue
                res = eval_pool(p, stop_p, arm_p, dist_p)
                if res:
                    if addr in train_addrs:
                        tr_trades.append(res)
                    else:
                        te_trades.append(res)
            results.append((fname, ex_lbl, summarize_trades(tr_trades), summarize_trades(te_trades)))
    return len(train_addrs), len(test_addrs), results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("trench_db")
    ap.add_argument("backup_db")
    ap.add_argument("--no-candles", action="store_true")
    args = ap.parse_args()

    tr_cs, te_cs, cs_factors, cs_candles = audit_coresight(args.trench_db, fetch_candles=not args.no_candles)
    tr_pl, te_pl, pool_res = audit_pools(args.backup_db)

    lines = [
        "# TrenchLab Strategy Lab — Walk-Forward Audit",
        "",
        "Generated from live `trenchlab.db` (777 CoreSight calls) and `backup-Thu.db` (39,798 Solana pools).",
        "All trade simulations deduct **4.0% round-trip slippage/fees** on **$25/trade**.",
        "",
        "## 1. CoreSight 777-Call Factor Audit (60%% Train n=%d / 40%% Out-of-Sample Test n=%d)" % (tr_cs, te_cs),
        "",
        "| Filter Rule | Train n | Train Med Peak | Train >=2x | Test n | Test Med Peak | Test >=2x | Test >=5x |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for name, tr, te in cs_factors:
        lines.append(f"| `{name}` | {tr['n']} | {tr['med_peak']}x | {tr['p2x']}% | {te['n']} | {te['med_peak']}x | {te['p2x']}% | {te['p5x']}% |")

    if cs_candles:
        lines += [
            "",
            "## 2. CoreSight Real Historical 5m Candle Backtest (Out-of-Sample, 4% Round-Trip Cost)",
            "",
            "| Filter | Entry Delay | Exit Rule | Trades | Win % | Avg Net % | Med Net % | Expectancy / $25 |",
            "|---|---|---|---:|---:|---:|---:|---:|",
        ]
        for sname, delay_lbl, ex_lbl, st in cs_candles:
            lines.append(f"| `{sname}` | {delay_lbl} | `{ex_lbl}` | {st['n']} | {st['win_pct']}% | {st['avg_pct']:+.2f}% | {st['med_pct']:+.2f}% | ${st['exp_usd']:+.2f} |")

    lines += [
        "",
        "## 3. On-Chain Pool Scanner Formats (60%% Train n=%d / 40%% Out-of-Sample Test n=%d)" % (tr_pl, te_pl),
        "",
        "| Format | Exit Rule | Train n | Train Win% | Train Exp | Test n | Test Win% | Test Avg% | Test Exp / $25 |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for fname, ex_lbl, tr, te in pool_res:
        lines.append(f"| `{fname}` | `{ex_lbl}` | {tr['n']} | {tr['win_pct']}% | ${tr['exp_usd']:+.2f} | {te['n']} | {te['win_pct']}% | {te['avg_pct']:+.2f}% | ${te['exp_usd']:+.2f} |")

    report = "\n".join(lines) + "\n"
    out = Path(__file__).resolve().parent / "STRATEGY_REPORT.md"
    out.write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
