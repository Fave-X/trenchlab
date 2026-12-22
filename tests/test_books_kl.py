"""Tests for Breakeven-Lock exit, Book K (Donchian 6h breakout + anti-staircase), and Book L (EU/US velocity)."""
from datetime import datetime, timezone
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from trenchlab.db import DB
from trenchlab import donchian
from trenchlab.gecko import Pool
from trenchlab.paper import PaperTrader
from trenchlab.scanner import run_cycle

ROOT = os.path.join(os.path.dirname(__file__), "..")
with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
    CFG = json.load(f)


class _FakeGecko:
    def __init__(self, pools):
        self._pools = pools

    def new_pools(self, page=1):
        return self._pools if page == 1 else []

    def trending_pools(self, page=1):
        return []

    def pools_multi(self, addrs):
        return []


class _FakeAuditor:
    def __init__(self, ok=True, kills=None):
        self.ok = ok
        self.kills = kills or []
        self.known_accounts = {}

    def audit(self, mint):
        return self.ok, self.kills, ""


def _seed_pool(db, addr, mint, sym, now, age_h, prices, liq=120000.0, audit_passed=1, sells=50, sellers=30, buyers=80, buys=90):
    p = Pool(
        address=addr, network="solana", name=f"{sym} / SOL", symbol=sym,
        token_mint=mint, created_ts=now - age_h * 3600,
        price_usd=prices[-1], liquidity_usd=liq,
    )
    db.upsert_first_seen(p, now - 24000, [], now + 3600)
    if audit_passed is not None:
        db.set_audit(addr, bool(audit_passed), [] if audit_passed else ["mint_active"], "")
    # Spread 6h base samples evenly from now - 22000 to now - 2200
    n = len(prices)
    step = (22000 - 2200) / max(n - 1, 1)
    for i, px in enumerate(prices):
        db.add_sample(addr, now - 22000 + i * step, px, liq)
    # Latest metrics observation
    m = {"sells_h1": sells, "sellers_h1": sellers, "buyers_h1": buyers, "buys_h1": buys}
    db.conn.execute(
        "INSERT INTO observations(ts, pool_address, source, scout_pass, kills, flags, score, score_parts, final_pass, metrics) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (now - 600, addr, "test", 0, "[]", "[]", None, "{}", 0, json.dumps(m)),
    )
    db.commit()


class BooksKLTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self._tmp.name, "kl.db")
        self.db = DB(self.db_path)

    def tearDown(self):
        self.db.conn.close()
        self._tmp.cleanup()

    def test_breakeven_lock_and_trail_priority(self):
        cfg = json.loads(json.dumps(CFG))
        now = 1_700_000_000.0
        # Book K: stop -20, BE arm +20 -> floor +3, trail arm +35 -> dist 20
        p1 = Pool(address="p_be", network="solana", name="BE", symbol="BE", token_mint="m_be", price_usd=1.0, liquidity_usd=200000.0)
        p2 = Pool(address="p_tr", network="solana", name="TR", symbol="TR", token_mint="m_tr", price_usd=1.0, liquidity_usd=200000.0)
        self.db.upsert_first_seen(p1, now, [], now + 86400)
        self.db.upsert_first_seen(p2, now, [], now + 86400)
        self.db.add_sample("p_be", now, 1.0, 200000.0)
        self.db.add_sample("p_tr", now, 1.0, 200000.0)

        tk = PaperTrader(cfg, self.db, book="K")
        tk.on_signal(p1, 0, now)
        tk.on_signal(p2, 0, now)

        # p_be peaks at +26% (arms BE at +20%, not trail at +35%), then drops to +4% gross (~+1.9% net <= +3%) -> breakeven
        self.db.add_sample("p_be", now + 600, 1.26, 200000.0)
        self.db.add_sample("p_tr", now + 600, 1.50, 200000.0)
        tk.manage(now + 600)

        self.db.add_sample("p_be", now + 1200, 1.04, 200000.0)
        self.db.add_sample("p_tr", now + 1200, 1.15, 200000.0)  # dropped >20% off 1.50 peak -> trail (NOT breakeven)
        tk.manage(now + 1200)

        reasons = {r["token_mint"]: r["exit_reason"] for r in self.db.closed_positions("K")}
        self.assertEqual(reasons["m_be"], "breakeven")
        self.assertEqual(reasons["m_tr"], "trail")

    def test_book_k_donchian_accepts_oscillating_rejects_staircase_and_bad(self):
        cfg = json.loads(json.dumps(CFG))
        now = 1_700_000_000.0
        # Real oscillating tight 6h base (range ~1.18, red_frac > 40%)
        osc = [1.00, 0.96, 1.02, 0.95, 1.04, 0.98, 1.06, 1.01, 1.05, 0.99, 1.03, 0.97, 1.08, 1.02, 1.07, 1.03]
        _seed_pool(self.db, "p_ok", "m_ok", "REAL", now, 48, osc)
        self.db.add_sample("p_ok", now - 60, 1.17, 120000.0)  # +8.3% above pk6=1.08

        # Monotonic staircase scam (0% red bars!)
        stair = [1.00 + i * 0.005 for i in range(16)]
        _seed_pool(self.db, "p_sc", "m_sc", "SCAM", now, 48, stair)
        self.db.add_sample("p_sc", now - 60, 1.18, 120000.0)

        # No breakout (still inside range)
        _seed_pool(self.db, "p_nb", "m_nb", "FLAT", now, 48, osc)
        self.db.add_sample("p_nb", now - 60, 1.05, 120000.0)

        # Too young (age 6h < 24h)
        _seed_pool(self.db, "p_yg", "m_yg", "YOUNG", now, 6, osc)
        self.db.add_sample("p_yg", now - 60, 1.17, 120000.0)

        # Failed audit
        _seed_pool(self.db, "p_au", "m_au", "BAD", now, 48, osc, audit_passed=0)
        self.db.add_sample("p_au", now - 60, 1.17, 120000.0)

        tk = PaperTrader(cfg, self.db, book="K")
        n = donchian.run(self.db, _FakeAuditor(ok=True), tk, cfg, now)
        self.assertEqual(n, 1)
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("K")], ["m_ok"])

    def test_book_l_velocity_eu_us_session_gate(self):
        cfg = json.loads(json.dumps(CFG))
        cfg["coresight"]["enabled"] = False
        ts_asia = datetime(2026, 12, 22, 3, 0, tzinfo=timezone.utc).timestamp()
        ts_us = datetime(2026, 12, 22, 15, 0, tzinfo=timezone.utc).timestamp()

        def make_pool(mint, ts):
            return Pool(
                address=f"pool_{mint}", network="solana", name=mint, symbol=mint,
                token_mint=mint, created_ts=ts - 7200, price_usd=0.05,
                liquidity_usd=50000.0, vol_h1=130000.0, buys_h1=150, sells_h1=60,
                buyers_h1=90, chg_h1=12.0,
            )

        tl = PaperTrader(cfg, self.db, book="L")
        # Asia 03:00 UTC -> skipped
        run_cycle(_FakeGecko([make_pool("ASIA", ts_asia)]), _FakeAuditor(ok=True), self.db, cfg,
                  now=ts_asia, alert=False, dex_fetch=lambda *a, **kw: {}, trader_l=tl)
        self.assertEqual(len(self.db.open_positions("L")), 0)

        # US 15:00 UTC -> entered
        run_cycle(_FakeGecko([make_pool("USRUN", ts_us)]), _FakeAuditor(ok=True), self.db, cfg,
                  now=ts_us, alert=False, dex_fetch=lambda *a, **kw: {}, trader_l=tl)
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("L")], ["USRUN"])


if __name__ == "__main__":
    unittest.main()
