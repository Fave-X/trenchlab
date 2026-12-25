"""One scan cycle: SCOUT -> ANALYST score -> AUDITOR -> CABAL FINDER -> log everything -> sample prices."""
import time
from datetime import datetime, timezone

from .filters import scout, buys_per_buyer
from .score import score as score_pool
from .notify import telegram
from . import dexscreener
from . import pullback
from . import copytrade
from . import coresight
from . import donchian


def fetch_candidates(gecko, cfg, log=print):
    seen = {}
    for page in range(1, cfg.get("gecko_new_pools_pages", 3) + 1):
        try:
            for p in gecko.new_pools(page):
                seen.setdefault(p.address, p)
        except Exception as e:
            log(f"[scout] new_pools page {page} failed: {e}")
    for page in range(1, cfg.get("gecko_trending_pages", 2) + 1):
        try:
            for p in gecko.trending_pools(page):
                seen[p.address] = p  # trending data is at least as fresh
        except Exception as e:
            log(f"[scout] trending page {page} failed: {e}")
    ignore = {s.upper() for s in cfg.get("ignore_base_symbols", [])}
    return [p for p in seen.values() if (p.symbol or "").upper() not in ignore]


def _passes_real_2way(p, blk, now):
    ignore = {s.upper() for s in blk.get("ignore_symbols", [])}
    if (p.symbol or "").upper() in ignore:
        return False
    age = p.age_hours(now)
    if age is None or age < blk.get("min_age_hours", 0):
        return False
    if (p.liquidity_usd or 0) < blk.get("min_liquidity_usd", 0):
        return False
    sells = p.sells_h1 or 0
    sellers = p.sellers_h1 or 0
    buyers = p.buyers_h1 or 0
    buys = p.buys_h1 or 0
    if sells < blk.get("min_sells_h1", 20) or sellers < blk.get("min_sellers_h1", 15):
        return False
    if buyers < blk.get("min_buyers_h1", 50):
        return False
    if buys > blk.get("max_buy_sell_ratio", 6.0) * max(sells, 1):
        return False
    if buys / max(buyers, 1) > blk.get("max_buys_per_buyer", 4.0):
        return False
    chg = p.chg_h1
    if chg is None or not (blk.get("min_chg_h1_pct", -100) <= chg <= blk.get("max_chg_h1_pct", 100)):
        return False
    return True


def run_cycle(gecko, auditor, db, cfg, now=None, log=print, alert=True, cabal=None, dex_fetch=None,
              trader=None, trader_b=None, trader_c=None, trader_d=None, trader_e=None,
              trader_f=None, trader_g=None, trader_h=None, trader_i=None, trader_j=None,
              trader_k=None, trader_l=None):
    now = now if now is not None else time.time()
    if dex_fetch is None:
        from .http import get_json as dex_fetch
    lab = cfg["lab"]
    track_s = lab["track_hours"] * 3600
    threshold = cfg["score"]["pass_threshold"]

    pools = fetch_candidates(gecko, cfg, log)
    results = []
    research = []  # near-miss pools to run the cabal finder on for measurement only
    if cabal is not None:
        cabal.runs_this_cycle = 0
    for p in pools:
        passed, kills, flags = scout(p, cfg, now)
        sc, parts, final, audit = None, {}, False, None
        if passed:
            sc, parts = score_pool(p)
            if sc < threshold:
                kills = kills + [f"score_below({sc})"]
            elif cfg["audit"].get("enabled", True) and auditor is not None:
                audit = auditor.audit(p.token_mint)  # (ok, kills, notes)
                kills = kills + audit[1]
                final = audit[0]
            else:
                final = True
            if final and cabal is not None and cabal.enabled:
                known = auditor.known_accounts.get(p.token_mint) if auditor is not None else None
                res = cabal.check(p.token_mint, now, known)
                if res is not None:
                    kills = kills + res[0]
                    final = not res[0]
            elif cabal is not None:
                research.append(p)
        elif (cabal is not None and len(kills) == 1
              and kills[0] in cfg["cluster"]["research_single_kill_rules"]
              and (p.liquidity_usd or 0) >= cfg["cluster"]["research_min_liquidity_usd"]):
            research.append(p)

        trackable = (p.liquidity_usd or 0) >= lab["min_liquidity_to_track_usd"]
        db.upsert_first_seen(p, now, kills, now + track_s if trackable else now)
        if audit is not None:
            db.set_audit(p.address, *audit)
        if final:
            db.mark_first_pass(p.address, now, p.price_usd, sc)
            db.extend_tracking(p.address, now + track_s)
            if trader is not None:
                trader.on_signal(p, sc, now)
        if trader_f is not None and cfg.get("velocity", {}).get("enabled"):
            vcfg = cfg["velocity"]
            v_ok = (
                (p.liquidity_usd or 0) >= vcfg.get("min_liquidity_usd", 30000)
                and (p.vol_h1 or 0) >= vcfg.get("min_vol_to_liq", 2.0) * (p.liquidity_usd or 1)
                and (p.buys_h1 or 0) > vcfg.get("min_buy_sell_ratio", 1.5) * max(p.sells_h1 or 0, 1)
                and (p.buyers_h1 or 0) >= vcfg.get("min_buyers_h1", 50)
            )
            if v_ok:
                if audit is None and cfg["audit"].get("enabled", True) and auditor is not None:
                    audit = auditor.audit(p.token_mint)
                    db.set_audit(p.address, *audit)
                audit_ok = True if (not cfg["audit"].get("enabled", True) or auditor is None) else bool(audit and audit[0])
                cabal_ok = True
                if audit_ok and cabal is not None and cabal.enabled:
                    known = auditor.known_accounts.get(p.token_mint) if auditor is not None else None
                    res_f = cabal.check(p.token_mint, now, known)
                    if res_f is not None and res_f[0]:
                        cabal_ok = False
                if audit_ok and cabal_ok:
                    db.extend_tracking(p.address, now + track_s)
                    db.add_sample(p.address, now, p.price_usd, p.liquidity_usd)
                    trader_f.on_signal(p, sc or 0, now)
        if trader_l is not None and cfg.get("velocity_eu_us", {}).get("enabled"):
            lcfg = cfg["velocity_eu_us"]
            utc_hr = datetime.fromtimestamp(now, tz=timezone.utc).hour
            if lcfg.get("utc_hour_start", 8) <= utc_hr < lcfg.get("utc_hour_end", 22):
                l_ok = (
                    (p.liquidity_usd or 0) >= lcfg.get("min_liquidity_usd", 30000)
                    and (p.vol_h1 or 0) >= lcfg.get("min_vol_to_liq", 2.0) * (p.liquidity_usd or 1)
                    and (p.buys_h1 or 0) > lcfg.get("min_buy_sell_ratio", 1.5) * max(p.sells_h1 or 0, 1)
                    and (p.buyers_h1 or 0) >= lcfg.get("min_buyers_h1", 50)
                )
                if l_ok:
                    if audit is None and cfg["audit"].get("enabled", True) and auditor is not None:
                        audit = auditor.audit(p.token_mint)
                        db.set_audit(p.address, *audit)
                    audit_ok = True if (not cfg["audit"].get("enabled", True) or auditor is None) else bool(audit and audit[0])
                    cabal_ok = True
                    if audit_ok and cabal is not None and cabal.enabled:
                        known = auditor.known_accounts.get(p.token_mint) if auditor is not None else None
                        res_l = cabal.check(p.token_mint, now, known)
                        if res_l is not None and res_l[0]:
                            cabal_ok = False
                    if audit_ok and cabal_ok:
                        db.extend_tracking(p.address, now + track_s)
                        db.add_sample(p.address, now, p.price_usd, p.liquidity_usd)
                        trader_l.on_signal(p, sc or 0, now)
        if trader_h is not None and cfg.get("mature_rotation", {}).get("enabled"):
            hcfg = cfg["mature_rotation"]
            if _passes_real_2way(p, hcfg, now) and (p.vol_h1 or 0) >= hcfg.get("min_vol_h1_usd", 25000):
                if audit is None and cfg["audit"].get("enabled", True) and auditor is not None:
                    audit = auditor.audit(p.token_mint)
                    db.set_audit(p.address, *audit)
                audit_ok = True if (not cfg["audit"].get("enabled", True) or auditor is None) else bool(audit and audit[0])
                if audit_ok:
                    db.extend_tracking(p.address, now + max(track_s, 36 * 3600))
                    db.add_sample(p.address, now, p.price_usd, p.liquidity_usd)
                    trader_h.on_signal(p, sc or 0, now)
        if trader_i is not None and cfg.get("organic_breadth", {}).get("enabled"):
            icfg = cfg["organic_breadth"]
            if (_passes_real_2way(p, icfg, now)
                    and (p.buyers_h1 or 0) > icfg.get("min_buyer_seller_ratio", 1.15) * max(p.sellers_h1 or 0, 1)):
                if audit is None and cfg["audit"].get("enabled", True) and auditor is not None:
                    audit = auditor.audit(p.token_mint)
                    db.set_audit(p.address, *audit)
                audit_ok = True if (not cfg["audit"].get("enabled", True) or auditor is None) else bool(audit and audit[0])
                cabal_ok = True
                if audit_ok and cabal is not None and cabal.enabled:
                    known = auditor.known_accounts.get(p.token_mint) if auditor is not None else None
                    res_i = cabal.check(p.token_mint, now, known)
                    if res_i is not None and res_i[0]:
                        cabal_ok = False
                if audit_ok and cabal_ok:
                    db.extend_tracking(p.address, now + track_s)
                    db.add_sample(p.address, now, p.price_usd, p.liquidity_usd)
                    trader_i.on_signal(p, sc or 0, now)
        if trader_j is not None and cfg.get("midcap_sweetspot", {}).get("enabled"):
            jcfg = cfg["midcap_sweetspot"]
            fdv = p.fdv_usd or 0
            if (_passes_real_2way(p, jcfg, now)
                    and (p.vol_h1 or 0) >= jcfg.get("min_vol_h1_usd", 20000)
                    and jcfg.get("min_fdv_usd", 1_000_000) <= fdv <= jcfg.get("max_fdv_usd", 20_000_000)):
                if audit is None and cfg["audit"].get("enabled", True) and auditor is not None:
                    audit = auditor.audit(p.token_mint)
                    db.set_audit(p.address, *audit)
                audit_ok = True if (not cfg["audit"].get("enabled", True) or auditor is None) else bool(audit and audit[0])
                if audit_ok:
                    db.extend_tracking(p.address, now + max(track_s, 36 * 3600))
                    db.add_sample(p.address, now, p.price_usd, p.liquidity_usd)
                    trader_j.on_signal(p, sc or 0, now)
        # log an observation when the pool is new, when its decision changes, or while it passes scout
        prev = db.last_obs_state(p.address)
        if prev is None or passed or prev != (int(passed), int(final)):
            db.add_observation(now, p, passed, kills, flags, sc, parts, final,
                               keep_metrics=trackable or passed or final)
        if (trackable or final or db.has_open_position(p.address)) and db.sample_due(p.address, now):
            db.add_sample(p.address, now, p.price_usd, p.liquidity_usd)
        results.append(("pool", p, passed, kills, flags, sc, final))

        if final and alert and not db.was_alerted(p.address):
            bpb = buys_per_buyer(p)
            msg = (f"TRENCHLAB PASS (paper)\n${p.symbol}  score {sc}\n"
                   f"liq ${p.liquidity_usd:,.0f} | 1h vol ${p.vol_h1:,.0f}\n"
                   f"buyers 1h {p.buyers_h1} | buys/buyer {bpb:.2f}\n"
                   f"1h {p.chg_h1:+.0f}% | {' '.join(flags)}\n{p.gecko_url()}\n"
                   "Verify holders + Bubblemaps yourself. NFA.")
            telegram(msg)
            db.mark_alerted(p.address, now)
    db.commit()

    # research: cabal-check a few near misses so the lab can test the signal on non-passers too
    if cabal is not None and cabal.enabled:
        research.sort(key=lambda q: -(q.liquidity_usd or 0))
        for q in research:
            if cabal.runs_this_cycle >= cfg["cluster"]["max_research_per_run"]:
                break
            known = auditor.known_accounts.get(q.token_mint) if auditor is not None else None
            if known is None and auditor is not None and cfg["audit"].get("use_rugcheck", True):
                auditor.audit(q.token_mint)  # fetch RugCheck once to learn AMM/pool accounts
                known = auditor.known_accounts.get(q.token_mint)
            cabal.check(q.token_mint, now, known, research=True)
        db.commit()

    # sample prices for everything still being tracked that we didn't just see
    seen_now = {p.address for p in pools}
    to_track = [a for a in db.tracked_addresses(now) if a not in seen_now and db.sample_due(a, now)]
    if to_track:
        got = {}
        try:  # DexScreener first: much higher rate limit than GeckoTerminal
            got = dexscreener.prices_multi(to_track, cfg["network"], fetch=dex_fetch,
                                           expected_base=db.mints_for(to_track))
        except Exception as e:
            log(f"[lab] dexscreener tracking failed: {e}")
        got = {a: v for a, v in got.items() if db.sample_is_sane(a, *v)}  # bad DexScreener rows -> Gecko
        missing = [a for a in to_track if a not in got]
        cap = cfg["lab"].get("max_gecko_fallback_pools", 240)
        if len(missing) > cap:
            # GeckoTerminal rate-limits shared GitHub IPs; retries can push a run past its time limit.
            # Price what matters most: open paper positions first, then the biggest pools (book B's universe).
            held = {pos["pool_address"] for pos in db.open_positions()}
            liq = {a: (db.get_pool(a)["first_liq"] or 0) if db.get_pool(a) else 0 for a in missing}
            missing.sort(key=lambda a: (a not in held, -liq[a]))
            log(f"[lab] gecko fallback capped: {cap} of {len(missing)} pools")
            missing = missing[:cap]
        if missing:
            try:
                for tp in gecko.pools_multi(missing):
                    got[tp.address] = (tp.price_usd, tp.liquidity_usd)
            except Exception as e:
                log(f"[lab] gecko tracking fallback failed for {len(missing)} pools: {e}")
        for addr, (px, liq) in got.items():
            db.add_sample(addr, now, px, liq)
        db.commit()
    for pos in db.open_positions():
        db.extend_tracking(pos["pool_address"], now + 3600)
    if trader is not None:
        trader.manage(now)
    if trader_b is not None:
        if cabal is not None:
            cabal.runs_this_cycle = 0
        try:
            n = pullback.run(db, gecko, auditor, cabal, trader_b, cfg, now, log)
            if n:
                log(f"[B] {n} pullback entr{'y' if n == 1 else 'ies'}")
        except Exception as e:  # book B must never break the main scan
            log(f"[B] pullback scan failed: {e}")
        trader_b.manage(now)
    if trader_c is not None:
        try:
            ne, nx = copytrade.run(db, trader_c, cfg, now, log=log)
            if ne or nx:
                log(f"[C] copied {ne} buy(s), mirrored {nx} sell(s)")
        except Exception as e:  # book C must never break the main scan
            log(f"[C] copy-trading cycle failed: {e}")
        trader_c.manage(now)
    if cfg.get("coresight", {}).get("enabled"):
        try:
            na, nd, ne = coresight.sync_and_trade(
                db, cfg, now, trader_d=trader_d, trader_e=trader_e,
                auditor=auditor, cabal=cabal, log=log, trader_g=trader_g,
            )
            if na or nd or ne:
                log(f"[CS] archived {na} call(s); book D +{nd}, book E +{ne}")
        except Exception as e:  # CoreSight must never break the main scan
            log(f"[CS] sync failed: {e}")
    if trader_d is not None:
        trader_d.manage(now)
    if trader_e is not None:
        trader_e.manage(now)
    if trader_f is not None:
        trader_f.manage(now)
    if trader_g is not None:
        trader_g.manage(now)
    if trader_h is not None:
        trader_h.manage(now)
    if trader_i is not None:
        trader_i.manage(now)
    if trader_j is not None:
        trader_j.manage(now)
    if trader_k is not None and cfg.get("donchian_breakout", {}).get("enabled"):
        try:
            nk = donchian.run(db, auditor, trader_k, cfg, now, log=log)
            if nk:
                log(f"[K] {nk} donchian breakout entr{'y' if nk == 1 else 'ies'}")
        except Exception as e:  # book K must never break the main scan
            log(f"[K] donchian scan failed: {e}")
        trader_k.manage(now)
    if trader_l is not None:
        trader_l.manage(now)
    if cfg.get("hyperliquid", {}).get("enabled"):
        try:
            from . import hyperliquid
            nm, nn = hyperliquid.sync_and_trade(db, cfg, now, log=log)
            if nm or nn:
                log(f"[HL] book M +{nm}, book N +{nn}")
        except Exception as e:  # Hyperliquid must never break the main scan
            log(f"[HL] sync failed: {e}")
    return [r for r in results if r[0] == "pool"], len(to_track)
