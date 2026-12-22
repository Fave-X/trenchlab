"""TrenchLab CLI.

  python -m trenchlab scan            one scan, print the table
  python -m trenchlab run             loop forever (every scan_interval_minutes), collect data
  python -m trenchlab report          lab report: funnel, outcomes, near misses, exit grid
  python -m trenchlab probe [MINT]    save raw API responses to probe/ to verify field mappings
"""
import argparse
import json
import os
import sys
import time
from datetime import datetime

from .gecko import Gecko
from .audit import Auditor, RUGCHECK, GOPLUS
from .db import DB
from .scanner import run_cycle
from .filters import buys_per_buyer
from .lab import build_report, compact_samples
from .cluster import CabalFinder
from .paper import PaperTrader
from .notify import telegram
from .http import get_json


def load_cfg(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def fmt_usd(x):
    if x is None:
        return "-"
    if x >= 1e6:
        return f"${x / 1e6:.2f}M"
    if x >= 1e3:
        return f"${x / 1e3:.0f}k"
    return f"${x:.0f}"


def print_table(rows, show_all=False, now=None):
    passed = [r for r in rows if r[6]]
    scouted = [r for r in rows if r[2] and not r[6]]
    print(f"\n{datetime.now():%Y-%m-%d %H:%M}  scanned {len(rows)} | passed scout {len(scouted) + len(passed)}"
          f" | FINAL PASS {len(passed)}")
    hdr = f"{'':2}{'symbol':<12}{'score':>6}{'liq':>8}{'1h vol':>8}{'buyers':>7}{'b/buyer':>8}{'b/s':>11}{'1h%':>7}{'age':>6}  flags / kill reasons"
    show = passed + scouted + ([r for r in rows if not r[2]] if show_all else [])
    if not show:
        print("  nothing passed scout this cycle (normal - most pools should die)")
        return
    print(hdr)
    for _, p, sp, kills, flags, sc, final in show:
        mark = "OK" if final else ("~ " if sp else "x ")
        bpb = buys_per_buyer(p)
        bs = f"{p.buys_h1}/{p.sells_h1}" if p.buys_h1 is not None else "-"
        age = p.age_hours(now)
        why = " ".join(flags) if final else ", ".join(kills[:3])
        print(f"{mark:2}{(p.symbol or '?')[:11]:<12}{(sc if sc is not None else 0):>6.0f}{fmt_usd(p.liquidity_usd):>8}"
              f"{fmt_usd(p.vol_h1):>8}{(p.buyers_h1 or 0):>7}{(bpb or 0):>8.2f}{bs:>11}"
              f"{(p.chg_h1 or 0):>6.0f}%{(age or 0):>5.1f}h  {why}")
        if final:
            print(f"   {p.gecko_url()}")
    if passed:
        print("\n  Paper signals only. Manually check holders + Bubblemaps before any real money.")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="trenchlab")
    ap.add_argument("cmd", choices=["scan", "run", "report", "probe", "coresight-probe", "wallets", "wallets2", "alive", "compact", "bot"])
    ap.add_argument("mint", nargs="?")
    ap.add_argument("--config", default="config.json")
    ap.add_argument("--db", default="trenchlab.db")
    ap.add_argument("--all", action="store_true", help="also show killed pools in the table")
    ap.add_argument("--keep-days", type=float, default=7.0)
    ap.add_argument("--vacuum", action="store_true")
    ap.add_argument("--no-vacuum", action="store_true")
    args = ap.parse_args(argv)

    cfg = load_cfg(args.config)
    gecko = Gecko(cfg["network"], cfg.get("gecko_min_seconds_between_calls", 2.5))

    if args.cmd == "probe":
        os.makedirs("probe", exist_ok=True)
        net = cfg["network"]
        dumps = {"new_pools": f"/networks/{net}/new_pools?page=1&include=base_token",
                 "trending": f"/networks/{net}/trending_pools?page=1&duration=1h&include=base_token"}
        for name, path in dumps.items():
            data = gecko.raw(path)
            with open(f"probe/gecko_{name}.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            print(f"saved probe/gecko_{name}.json")
            if not args.mint and data and data.get("data"):
                rel = data["data"][0].get("relationships", {})
                args.mint = rel.get("base_token", {}).get("data", {}).get("id", "").split("_", 1)[-1]
        if args.mint:
            for name, url in (("rugcheck", RUGCHECK), ("goplus", GOPLUS)):
                try:
                    data = get_json(url.format(mint=args.mint), min_interval=1.5)
                except Exception as e:
                    data = {"error": str(e)}
                with open(f"probe/{name}_{args.mint[:8]}.json", "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=2)
                print(f"saved probe/{name}_{args.mint[:8]}.json")
        print("Send the probe/ folder to Claude to verify the field mappings.")
        return 0

    if args.cmd == "coresight-probe":
        from . import coresight
        key = os.environ.get("CORESIGHT_API_KEY", "").strip()
        if not key:
            print("[coresight] CORESIGHT_API_KEY is not set")
            return 1
        res = coresight.probe(key, out_dir="probe")
        return 0 if res.get("calls", {}).get("status") == 200 else 1

    db = DB(args.db)
    if args.cmd == "alive":
        from . import alive
        src = json.load(open("research/coresight_winners.json"))
        rows = alive.run(src["tokens"], gecko, Auditor(cfg), CabalFinder(cfg, db))
        db.commit()
        with open("ALIVE.md", "w") as f:
            f.write(alive.markdown(rows, src.get("captured_at", "?")))
        with open("research/alive.json", "w") as f:
            json.dump(rows, f, indent=1)
        print("[alive] " + ", ".join(f"{s} {sum(r['status'] == s for r in rows)}"
                                     for s in ("thriving", "alive", "fading", "dead")))
        return 0
    if args.cmd == "wallets2":
        from . import walletfinder
        winners = json.load(open("research/coresight_winners.json"))["tokens"]
        rows = walletfinder.run_v2(cfg, winners)
        print(f"[v2] {len(rows)} profiled; copy candidates: {sum(r['verdict'] == 'COPY CANDIDATE' for r in rows)}")
        return 0
    if args.cmd == "wallets":
        from . import walletfinder
        winners = json.load(open("research/coresight_winners.json"))["tokens"]
        n = cfg["walletfinder"]["dead_controls"]
        dead = [r[0] for r in db.conn.execute(
            """SELECT p.token_mint FROM pools p
               WHERE p.first_liq >= 30000 AND p.token_mint LIKE '%pump' AND p.first_seen_ts >= ?
                 AND (EXISTS (SELECT 1 FROM samples s WHERE s.pool_address = p.pool_address
                              AND s.price_usd <= p.first_price * 0.1)
                      OR EXISTS (SELECT 1 FROM pool_outcomes o WHERE o.pool_address = p.pool_address
                                 AND o.min_price IS NOT NULL AND o.min_price <= p.first_price * 0.1))
               GROUP BY p.token_mint ORDER BY p.first_seen_ts DESC LIMIT ?""",
            (time.time() - 14 * 86400, n))]
        print(f"[wallets] {len(winners)} winners, {len(dead)} dead control tokens")
        rows = walletfinder.run(cfg, winners, dead)
        print(f"[wallets] wrote {len(rows)} rows; copy candidates: {sum(r['copy_candidate'] == 'YES' for r in rows)}")
        return 0
    if args.cmd == "compact":
        before_mb = os.path.getsize(args.db) / 1e6 if os.path.exists(args.db) else 0.0
        vac = True if args.vacuum else (False if args.no_vacuum else None)
        stats = compact_samples(db, cfg, time.time(), keep_days=args.keep_days, vacuum=vac)
        db.conn.close()
        after_mb = os.path.getsize(args.db) / 1e6 if os.path.exists(args.db) else 0.0
        total_del = stats["samples_deleted"] + stats["stragglers_deleted"] + stats["orphans_deleted"]
        print(
            f"[compact] summarized {stats['pools']} pools, deleted {total_del} samples "
            f"(stragglers {stats['stragglers_deleted']}, orphans {stats['orphans_deleted']}), "
            f"db {before_mb:.1f}MB -> {after_mb:.1f}MB (vacuum={stats['vacuumed']})"
        )
        return 0
    if args.cmd == "report":
        print(build_report(db, cfg, time.time()))
        return 0
    if args.cmd == "bot":
        from . import bot
        res = bot.run_bot_cycle(db, cfg, notifier=telegram)
        print(f"[bot] evaluated {len(res)} candidates")
        for item in res:
            print(f"  {item.get('status'):<11} {item.get('symbol') or item.get('mint','')[:8]:<12} {item.get('reason','')}")
        return 0

    auditor = Auditor(cfg)
    cabal = CabalFinder(cfg, db)
    if not cabal.enabled:
        print("[cluster] HELIUS_API_KEY not set - cabal finder off")
    trader = PaperTrader(cfg, db, notify=telegram) if cfg.get("paper", {}).get("enabled") else None
    trader_c = (PaperTrader(cfg, db, notify=telegram, book="C")
                if cfg.get("paper", {}).get("enabled") and cfg.get("copytrade", {}).get("enabled") else None)
    trader_b = (PaperTrader(cfg, db, notify=telegram, book="B")
                if cfg.get("paper", {}).get("enabled") and cfg.get("pullback", {}).get("enabled") else None)
    cs_on = bool(cfg.get("paper", {}).get("enabled") and cfg.get("coresight", {}).get("enabled")
                 and os.environ.get("CORESIGHT_API_KEY", "").strip())
    trader_d = PaperTrader(cfg, db, notify=telegram, book="D") if cs_on else None
    trader_e = PaperTrader(cfg, db, notify=telegram, book="E") if cs_on else None
    trader_f = (PaperTrader(cfg, db, notify=telegram, book="F")
                if cfg.get("paper", {}).get("enabled") and cfg.get("velocity", {}).get("enabled") else None)
    trader_g = (PaperTrader(cfg, db, notify=telegram, book="G")
                if cs_on and cfg.get("coresight_g", {}).get("enabled") else None)
    trader_h = (PaperTrader(cfg, db, notify=telegram, book="H")
                if cfg.get("paper", {}).get("enabled") and cfg.get("mature_rotation", {}).get("enabled") else None)
    trader_i = (PaperTrader(cfg, db, notify=telegram, book="I")
                if cfg.get("paper", {}).get("enabled") and cfg.get("organic_breadth", {}).get("enabled") else None)
    trader_j = (PaperTrader(cfg, db, notify=telegram, book="J")
                if cfg.get("paper", {}).get("enabled") and cfg.get("midcap_sweetspot", {}).get("enabled") else None)
    trader_k = (PaperTrader(cfg, db, notify=telegram, book="K")
                if cfg.get("paper", {}).get("enabled") and cfg.get("donchian_breakout", {}).get("enabled") else None)
    trader_l = (PaperTrader(cfg, db, notify=telegram, book="L")
                if cfg.get("paper", {}).get("enabled") and cfg.get("velocity_eu_us", {}).get("enabled") else None)
    if trader is not None:
        print(f"[paper] pricing mode: {trader.q.mode}"
              + ("" if trader.q.mode == "jupiter" else " (add JUPITER_API_KEY for real Jupiter quotes)"))
    if args.cmd == "scan":
        rows, tracked = run_cycle(gecko, auditor, db, cfg, cabal=cabal, trader=trader,
                                  trader_b=trader_b, trader_c=trader_c, trader_d=trader_d, trader_e=trader_e,
                                  trader_f=trader_f, trader_g=trader_g, trader_h=trader_h, trader_i=trader_i,
                                  trader_j=trader_j, trader_k=trader_k, trader_l=trader_l)
        print_table(rows, args.all)
        print(f"  tracking {tracked} pools for outcomes")
        if cabal.enabled:
            print(f"  cabal finder: {cabal.runs_this_cycle} research checks, "
                  f"helius credits today {db.credits_used(time.time())}/{cfg['cluster']['daily_credit_budget']}")
        return 0

    # run loop
    interval = cfg.get("scan_interval_minutes", 5) * 60
    print(f"TrenchLab running every {interval // 60} min. Ctrl+C to stop. Data -> {args.db}")
    cycles = 0
    while True:
        start = time.time()
        try:
            rows, tracked = run_cycle(gecko, auditor, db, cfg, cabal=cabal, trader=trader,
                                      trader_b=trader_b, trader_c=trader_c, trader_d=trader_d, trader_e=trader_e,
                                      trader_f=trader_f, trader_g=trader_g, trader_h=trader_h, trader_i=trader_i,
                                      trader_j=trader_j, trader_k=trader_k, trader_l=trader_l)
            print_table(rows)
            print(f"  tracking {tracked} pools for outcomes")
            cycles += 1
            if cycles % 12 == 0:
                auditor._cache.clear()  # re-check audits roughly hourly
        except KeyboardInterrupt:
            raise
        except Exception as e:
            print(f"[run] cycle failed, will retry: {e}")
        time.sleep(max(5, interval - (time.time() - start)))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nstopped.")
