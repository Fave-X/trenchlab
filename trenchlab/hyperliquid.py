"""Hyperliquid Perpetual Futures Paper Trading (Books M & N).

Read-only public API (https://api.hyperliquid.xyz/info) — zero API keys, zero wallet signing.
- Book M: Dollar-neutral Funding-Rate Carry (50% long 5 lowest-funding / 50% short 5 highest-funding, 48h rebalance).
- Book N: BTC-Regime-Gated Z-Score Mean Reversion (short >= +2.5σ spikes; long <= -2.8σ only when BTC > EMA168).
"""
import json
import math
import time
import urllib.error
import urllib.request

HL_URL = "https://api.hyperliquid.xyz/info"


def hl_post(payload, timeout=20):
    req = urllib.request.Request(
        HL_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "trenchlab-hl/1.0"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_universe(post=hl_post):
    meta, ctxs = post({"type": "metaAndAssetCtxs"})
    univ = {}
    for u, c in zip(meta.get("universe") or [], ctxs or []):
        name = u.get("name")
        if not name:
            continue
        mark = float(c.get("markPx") or 0)
        if mark <= 0:
            continue
        univ[name] = {
            "mark_px": mark,
            "funding": float(c.get("funding") or 0),
            "day_vol": float(c.get("dayNtlVlm") or 0),
            "oi_usd": float(c.get("openInterest") or 0) * mark,
        }
    return univ


def fetch_candles(coin, start_ms, end_ms, interval="1h", post=hl_post):
    bars = post({
        "type": "candleSnapshot",
        "req": {"coin": coin, "interval": interval, "startTime": int(start_ms), "endTime": int(end_ms)},
    })
    return [
        (int(b["t"]), float(b["o"]), float(b["h"]), float(b["l"]), float(b["c"]))
        for b in (bars or [])
    ]


def fetch_funding_avg(coin, lookback_hours, now_ms, fallback=0.0, post=hl_post):
    try:
        fh = post({
            "type": "fundingHistory",
            "coin": coin,
            "startTime": int(now_ms - lookback_hours * 3600 * 1000),
            "endTime": int(now_ms),
        })
        if fh:
            return sum(float(x.get("fundingRate") or 0) for x in fh) / len(fh)
    except Exception:
        pass
    return fallback


def _select_liquid_coins(univ, cfg_blk):
    min_vol = float(cfg_blk.get("min_vol_usd", 500_000))
    min_oi = float(cfg_blk.get("min_oi_usd", 500_000))
    max_n = int(cfg_blk.get("max_universe", 35))
    ranked = [
        (info["day_vol"], coin)
        for coin, info in univ.items()
        if info["day_vol"] >= min_vol and info["oi_usd"] >= min_oi and info["mark_px"] > 0
    ]
    ranked.sort(reverse=True)
    return [coin for _, coin in ranked[:max_n]]


def open_hl_pos(db, book, coin, side, px, notional, now, fee_side, stop_pct=None, tp_pct=None, max_hold_hours=None, meta=None):
    entry_fee = notional * fee_side
    db.conn.execute("UPDATE hl_banks SET cash = cash - ? WHERE book = ?", (entry_fee, book))
    cur = db.conn.execute(
        """INSERT INTO hl_positions(
               book, coin, side, entry_ts, entry_px, notional_usd, entry_fee_usd,
               stop_pct, tp_pct, max_hold_hours, last_px, last_mark_ts,
               cum_funding_usd, meta_json
           ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,0.0,?)""",
        (
            book, coin, int(side), now, px, notional, entry_fee,
            stop_pct, tp_pct, max_hold_hours, px, now,
            json.dumps(meta or {}, separators=(",", ":")),
        ),
    )
    return cur.lastrowid


def close_hl_pos(db, pos, exit_px, now, fee_side, reason, cum_funding=None):
    cf = pos["cum_funding_usd"] if cum_funding is None else cum_funding
    price_pnl = pos["side"] * pos["notional_usd"] * (exit_px / pos["entry_px"] - 1.0)
    exit_fee = pos["notional_usd"] * fee_side
    # entry_fee_usd was already deducted from cash on open
    cash_delta = price_pnl + cf - exit_fee
    realized_net = cash_delta - pos["entry_fee_usd"]
    db.conn.execute("UPDATE hl_banks SET cash = cash + ? WHERE book = ?", (cash_delta, pos["book"]))
    db.conn.execute(
        """UPDATE hl_positions
           SET last_px=?, last_mark_ts=?, cum_funding_usd=?,
               exit_ts=?, exit_px=?, exit_fee_usd=?, exit_reason=?, realized_pnl=?
           WHERE id=?""",
        (exit_px, now, cf, now, exit_px, exit_fee, reason, realized_net, pos["id"]),
    )
    return realized_net


def mark_and_accrue(db, book, univ, now):
    """Update mark price & proportional hourly funding on open positions; return (unrealized_pnl, open_rows)."""
    opens = db.hl_open_positions(book)
    total_u = 0.0
    updated = []
    for pos in opens:
        info = univ.get(pos["coin"])
        if info:
            mark_px = info["mark_px"]
            hr_fund = info["funding"]
        else:
            mark_px = pos["last_px"] or pos["entry_px"]
            hr_fund = 0.0
        dt_h = min(max((now - pos["last_mark_ts"]) / 3600.0, 0.0), 4.0)
        df = -pos["side"] * pos["notional_usd"] * hr_fund * dt_h
        new_cf = pos["cum_funding_usd"] + df
        db.conn.execute(
            "UPDATE hl_positions SET last_px=?, last_mark_ts=?, cum_funding_usd=? WHERE id=?",
            (mark_px, now, new_cf, pos["id"]),
        )
        u_pnl = pos["side"] * pos["notional_usd"] * (mark_px / pos["entry_px"] - 1.0) + new_cf
        total_u += u_pnl
        d = dict(pos)
        d["last_px"] = mark_px
        d["last_mark_ts"] = now
        d["cum_funding_usd"] = new_cf
        updated.append(d)
    return total_u, updated


def _record_equity(db, book, univ, now):
    bank = db.hl_bank(book)
    opens = db.hl_open_positions(book)
    u = 0.0
    for pos in opens:
        px = pos["last_px"] if pos["last_px"] is not None else pos["entry_px"]
        u += pos["side"] * pos["notional_usd"] * (px / pos["entry_px"] - 1.0) + pos["cum_funding_usd"]
    eq = bank["cash"] + u
    db.conn.execute(
        "INSERT INTO hl_equity(ts, book, equity, cash, open_count) VALUES (?,?,?,?,?)",
        (now, book, eq, bank["cash"], len(opens)),
    )
    return eq


def run_book_m_funding_carry(db, univ, cfg, now, post=hl_post, log=print, sleep_s=0.06):
    mc = (cfg.get("hyperliquid") or {}).get("book_m") or {}
    if not mc.get("enabled", True):
        return 0
    fee_side = float(mc.get("fee_side_pct", 0.06)) / 100.0
    db.ensure_hl_bank("M", float(mc.get("start_usd", 500.0)), now)
    bank = db.hl_bank("M")
    u_pnl, opens = mark_and_accrue(db, "M", univ, now)

    rebal_s = float(mc.get("rebalance_hours", 48)) * 3600.0
    opened = 0
    if bank["last_action_ts"] == 0 or (now - bank["last_action_ts"]) >= rebal_s:
        coins = _select_liquid_coins(univ, mc)
        k_top = int(mc.get("k_top", 5))
        lb_h = float(mc.get("lookback_hours", 72))
        if len(coins) >= 2 * k_top:
            now_ms = int(now * 1000)
            scored = []
            for coin in coins:
                fb = univ[coin]["funding"]
                avg_f = fetch_funding_avg(coin, lb_h, now_ms, fallback=fb, post=post)
                scored.append((avg_f, coin))
                if sleep_s > 0:
                    time.sleep(sleep_s)
            scored.sort()
            targets = {}
            for avg_f, c in scored[:k_top]:
                targets[(c, 1)] = avg_f
            for avg_f, c in scored[-k_top:]:
                targets[(c, -1)] = avg_f

            # Close positions no longer in target basket
            keep = set()
            for pos in opens:
                key = (pos["coin"], pos["side"])
                if key not in targets:
                    exit_px = univ.get(pos["coin"], {}).get("mark_px", pos["last_px"] or pos["entry_px"])
                    close_hl_pos(db, pos, exit_px, now, fee_side, "rebalance", cum_funding=pos["cum_funding_usd"])
                else:
                    keep.add(key)

            # Recompute equity after closes
            bank_after = db.hl_bank("M")
            u_keep = sum(
                p["side"] * p["notional_usd"] * (p["last_px"] / p["entry_px"] - 1.0) + p["cum_funding_usd"]
                for p in opens if (p["coin"], p["side"]) in keep
            )
            eq_now = max(bank_after["cash"] + u_keep, 0.0)
            leg_notional = (eq_now * 0.50) / k_top

            for (c, side), avg_f in targets.items():
                if (c, side) in keep or leg_notional <= 1.0:
                    continue
                px = univ[c]["mark_px"]
                open_hl_pos(db, "M", c, side, px, leg_notional, now, fee_side, meta={"avg_funding": avg_f})
                opened += 1
            db.hl_set_last_action("M", now)
    _record_equity(db, "M", univ, now)
    db.commit()
    return opened


def _compute_ema(values, period):
    if not values:
        return None
    alpha = 2.0 / (period + 1.0)
    ema = values[0]
    for v in values[1:]:
        ema = alpha * v + (1.0 - alpha) * ema
    return ema


def run_book_n_zscore_regime(db, univ, cfg, now, post=hl_post, log=print, sleep_s=0.06):
    nc = (cfg.get("hyperliquid") or {}).get("book_n") or {}
    if not nc.get("enabled", True):
        return 0
    fee_side = float(nc.get("fee_side_pct", 0.06)) / 100.0
    db.ensure_hl_bank("N", float(nc.get("start_usd", 500.0)), now)
    bank = db.hl_bank("N")
    _, opens = mark_and_accrue(db, "N", univ, now)

    stop_pct = float(nc.get("stop_pct", 10.0))
    tp_pct = float(nc.get("tp_pct", 12.0))
    max_hold_h = float(nc.get("max_hold_hours", 72.0))
    still_open = []
    for pos in opens:
        mark_px = pos["last_px"] or pos["entry_px"]
        ret_pct = pos["side"] * (mark_px / pos["entry_px"] - 1.0) * 100.0
        held_h = (now - pos["entry_ts"]) / 3600.0
        if ret_pct <= -stop_pct:
            close_hl_pos(db, pos, mark_px, now, fee_side, "stop", cum_funding=pos["cum_funding_usd"])
        elif ret_pct >= tp_pct:
            close_hl_pos(db, pos, mark_px, now, fee_side, "tp", cum_funding=pos["cum_funding_usd"])
        elif held_h >= max_hold_h:
            close_hl_pos(db, pos, mark_px, now, fee_side, "time", cum_funding=pos["cum_funding_usd"])
        else:
            still_open.append(pos)

    opened = 0
    max_open = int(nc.get("max_open_positions", 5))
    new_hour = bank["last_action_ts"] == 0 or (int(now // 3600) != int(bank["last_action_ts"] // 3600))
    if new_hour:
        if len(still_open) < max_open:
            now_ms = int(now * 1000)
            ema_h = int(nc.get("btc_ema_hours", 168))
            lb = int(nc.get("lookback_hours", 72))
            z_short = float(nc.get("z_short", 2.5))
            z_long = float(nc.get("z_long", 2.8))
            cd_s = float(nc.get("cooldown_hours", 24.0)) * 3600.0

            btc_bull = False
            try:
                btc_bars = fetch_candles("BTC", now_ms - (ema_h + 24) * 3600 * 1000, now_ms, "1h", post=post)
                btc_closes = [b[4] for b in btc_bars[:-1]] if len(btc_bars) >= 2 else [b[4] for b in btc_bars]
                if len(btc_closes) >= 20:
                    ema = _compute_ema(btc_closes, ema_h)
                    btc_bull = bool(ema and btc_closes[-1] > ema)
            except Exception as e:
                log(f"[HL-N] BTC regime candle failed: {e}")

            held_coins = {p["coin"] for p in still_open}
            cd_rows = db.conn.execute(
                "SELECT DISTINCT coin FROM hl_positions WHERE book='N' AND entry_ts >= ?",
                (now - cd_s,),
            ).fetchall()
            cd_coins = {r["coin"] for r in cd_rows}

            coins = _select_liquid_coins(univ, nc)
            cands = []
            for coin in coins:
                if coin in held_coins or coin in cd_coins:
                    continue
                try:
                    bars = fetch_candles(coin, now_ms - (lb + 4) * 3600 * 1000, now_ms, "1h", post=post)
                    if sleep_s > 0:
                        time.sleep(sleep_s)
                    # Use completed bars only (exclude currently forming bar)
                    comp = bars[:-1] if len(bars) >= lb + 2 else bars
                    if len(comp) < lb + 1:
                        continue
                    win = [b[4] for b in comp[-(lb + 1) : -1]]
                    cur_px = comp[-1][4]
                    mu = sum(win) / len(win)
                    sd = math.sqrt(sum((x - mu) ** 2 for x in win) / len(win))
                    if sd <= 0:
                        continue
                    z = (cur_px - mu) / sd
                    if z >= z_short:
                        cands.append((abs(z), -1, coin, z))
                    elif z <= -z_long and btc_bull:
                        cands.append((abs(z), 1, coin, z))
                except Exception:
                    continue

            cands.sort(reverse=True)
            bank_after = db.hl_bank("N")
            u_now = sum(
                p["side"] * p["notional_usd"] * (p["last_px"] / p["entry_px"] - 1.0) + p["cum_funding_usd"]
                for p in still_open
            )
            eq_now = max(bank_after["cash"] + u_now, 0.0)
            slot_notional = eq_now / max_open

            for _, side, coin, z in cands:
                if len(still_open) + opened >= max_open or slot_notional <= 1.0:
                    break
                px = univ[coin]["mark_px"]
                open_hl_pos(
                    db, "N", coin, side, px, slot_notional, now, fee_side,
                    stop_pct=stop_pct, tp_pct=tp_pct, max_hold_hours=max_hold_h,
                    meta={"z": round(z, 2), "btc_bull": btc_bull},
                )
                opened += 1
        db.hl_set_last_action("N", now)

    _record_equity(db, "N", univ, now)
    db.commit()
    return opened


def sync_and_trade(db, cfg, now, post=hl_post, log=print, sleep_s=0.06):
    if not (cfg.get("hyperliquid") or {}).get("enabled"):
        return 0, 0
    univ = fetch_universe(post=post)
    nm = run_book_m_funding_carry(db, univ, cfg, now, post=post, log=log, sleep_s=sleep_s)
    nn = run_book_n_zscore_regime(db, univ, cfg, now, post=post, log=log, sleep_s=sleep_s)
    return nm, nn


def _book_summary(db, book):
    bank = db.hl_bank(book)
    if not bank:
        return None
    opens = db.hl_open_positions(book)
    closed = db.hl_closed_positions(book)
    open_fees = sum(p["entry_fee_usd"] for p in opens)
    realized = sum(p["realized_pnl"] or 0.0 for p in closed)
    u_pnl = sum(
        p["side"] * p["notional_usd"] * (((p["last_px"] or p["entry_px"]) / p["entry_px"]) - 1.0)
        + p["cum_funding_usd"]
        for p in opens
    )
    eq = bank["cash"] + u_pnl
    fund_total = sum(p["cum_funding_usd"] for p in opens) + sum(p["cum_funding_usd"] for p in closed)
    peak, mdd = -math.inf, 0.0
    for s in db.hl_snapshots(book):
        peak = max(peak, s["equity"])
        if peak > 0:
            mdd = min(mdd, s["equity"] / peak - 1.0)
    reconciles = abs((bank["cash"] + open_fees) - (bank["start_usd"] + realized)) < 0.01
    return {
        "bank": bank, "opens": opens, "closed": closed, "equity": eq,
        "realized": realized, "fund_total": fund_total, "mdd": mdd, "reconciles": reconciles,
    }


def hyperliquid_report(db):
    labels = {
        "M": "M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)",
        "N": "N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)",
    }
    lines = []
    w = lines.append
    for book in ("M", "N"):
        st = _book_summary(db, book)
        if not st:
            continue
        bank, opens, closed = st["bank"], st["opens"], st["closed"]
        started = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(bank["created_ts"]))
        ret_pct = st["equity"] / bank["start_usd"] - 1.0
        w("")
        w("=" * 64)
        w(f"HYPERLIQUID PERPS BOOK {labels[book]}")
        w(f"  pricing: live Hyperliquid mark (0.06%/side) | start ${bank['start_usd']:.2f} on {started}")
        w("=" * 64)
        w(f"equity ${st['equity']:.2f} ({ret_pct:+.1%}) | cash ${bank['cash']:.2f} | open {len(opens)} | "
          f"funding ${st['fund_total']:+.2f} | max drawdown {st['mdd']:.1%}")
        w(f"ledger reconciles: {'YES' if st['reconciles'] else 'NO - investigate'}")
        if closed:
            wins = sum(1 for p in closed if (p["realized_pnl"] or 0) > 0)
            avg_pct = sum((p["realized_pnl"] or 0) / p["notional_usd"] for p in closed) / len(closed)
            w(f"closed {len(closed)} | win {wins}/{len(closed)} ({wins/len(closed):.0%}) | "
              f"avg net {avg_pct:+.2%} | realized ${st['realized']:+.2f}")
            if len(closed) < 100:
                w(f"  (n={len(closed)} < 100: forward verification in progress)")
        if opens:
            w("open:")
            for p in opens:
                side_lbl = "LONG " if p["side"] == 1 else "SHORT"
                px = p["last_px"] or p["entry_px"]
                pnl = p["side"] * p["notional_usd"] * (px / p["entry_px"] - 1.0) + p["cum_funding_usd"]
                w(f"  {side_lbl} {p['coin']:<10} ${p['notional_usd']:.2f}  entry {p['entry_px']:.5g} -> {px:.5g} "
                  f"({pnl:+.2f}, fnd {p['cum_funding_usd']:+.3f})")
        if closed:
            w("last trades:")
            for p in closed[-8:]:
                side_lbl = "L" if p["side"] == 1 else "S"
                pct = (p["realized_pnl"] or 0) / p["notional_usd"]
                w(f"  [{side_lbl}] {p['coin']:<10} {p['realized_pnl']:+.2f} ({pct:+.1%})  {p['exit_reason']}")
    return "\n".join(lines)
