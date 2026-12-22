"""Book K: Donchian 6h Consolidation Breakout + Anti-Staircase + Breakeven-Lock."""
import json

from .gecko import Pool


def run(db, auditor, trader_k, cfg, now, log=print):
    """Scan actively tracked pools for clean 6h consolidation breakouts and paper-enter Book K."""
    dcfg = cfg.get("donchian_breakout") or {}
    if not dcfg.get("enabled") or trader_k is None:
        return 0

    ignore = {s.upper() for s in dcfg.get("ignore_symbols", [])}
    min_age_h = float(dcfg.get("min_age_hours", 24))
    min_liq = float(dcfg.get("min_liquidity_usd", 80000))
    min_samples = int(dcfg.get("min_samples_6h", 15))
    max_rng = float(dcfg.get("max_range_ratio", 1.6))
    min_bo = float(dcfg.get("min_breakout_pct", 3.0)) / 100.0
    max_bo = float(dcfg.get("max_breakout_pct", 25.0)) / 100.0
    min_red = float(dcfg.get("min_red_bar_frac", 0.30))

    min_sells = int(dcfg.get("min_sells_h1", 20))
    min_sellers = int(dcfg.get("min_sellers_h1", 15))
    min_buyers = int(dcfg.get("min_buyers_h1", 30))
    max_bs = float(dcfg.get("max_buy_sell_ratio", 6.0))
    max_bpb = float(dcfg.get("max_buys_per_buyer", 4.0))

    audit_on = bool(cfg.get("audit", {}).get("enabled", True) and auditor is not None)
    rows = db.conn.execute(
        "SELECT * FROM pools WHERE track_until_ts >= ? AND COALESCE(audit_passed, 1) != 0",
        (now,),
    ).fetchall()

    entered = 0
    for p in rows:
        sym = (p["symbol"] or "").upper()
        if sym in ignore:
            continue
        mint = p["token_mint"] or p["pool_address"]
        if db.paper_traded_token(mint, "K"):
            continue
        ct = p["pool_created_ts"]
        if ct is not None and (now - ct) / 3600.0 < min_age_h:
            continue

        addr = p["pool_address"]
        latest = db.latest_sample(addr, since=now - 900)
        if not latest:
            continue
        cur_px, cur_liq = latest["price_usd"], latest["liquidity_usd"]
        if not cur_px or cur_px <= 0 or not cur_liq or cur_liq < min_liq:
            continue

        past6 = db.conn.execute(
            """SELECT ts, price_usd FROM samples
               WHERE pool_address=? AND ts BETWEEN ? AND ? AND price_usd > 0 AND liquidity_usd > 0
               ORDER BY ts ASC""",
            (addr, now - 24000, now - 1800),
        ).fetchall()
        if len(past6) < min_samples:
            continue
        prices = [r["price_usd"] for r in past6]
        pk6, lo6 = max(prices), min(prices)
        if lo6 <= 0 or pk6 / lo6 > max_rng:
            continue
        if not (pk6 * (1.0 + min_bo) < cur_px < pk6 * (1.0 + max_bo)):
            continue

        # Anti-staircase gate: real markets oscillate with down-bars; slow-rug wash pumps climb monotonically
        diffs = [prices[i] - prices[i - 1] for i in range(1, len(prices))]
        if not diffs or (sum(1 for d in diffs if d < 0) / len(diffs)) < min_red:
            continue

        # Real two-way orderflow check from latest metrics observation
        obs_row = db.conn.execute(
            "SELECT metrics FROM observations WHERE pool_address=? AND metrics IS NOT NULL ORDER BY ts DESC LIMIT 1",
            (addr,),
        ).fetchone()
        if not obs_row:
            continue
        try:
            m = json.loads(obs_row["metrics"] or "{}")
        except Exception:
            continue
        sells = m.get("sells_h1") or 0
        sellers = m.get("sellers_h1") or 0
        buyers = m.get("buyers_h1") or 0
        buys = m.get("buys_h1") or 0
        if sells < min_sells or sellers < min_sellers or buyers < min_buyers:
            continue
        if buys > max_bs * max(sells, 1) or buys / max(buyers, 1) > max_bpb:
            continue

        # Live audit gate if never audited
        if p["audit_passed"] is None and audit_on:
            ok, akills, notes = auditor.audit(mint)
            db.set_audit(addr, ok, akills, notes)
            if not ok:
                continue

        pool_obj = Pool(
            address=addr,
            network=p["network"],
            name=p["name"] or "",
            symbol=p["symbol"] or "",
            token_mint=mint,
            created_ts=ct,
            price_usd=cur_px,
            liquidity_usd=cur_liq,
        )
        db.extend_tracking(addr, now + 36 * 3600)
        if trader_k.on_signal(pool_obj, 0, now):
            entered += 1

    return entered
