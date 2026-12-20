"""Tests for fixed take_profit_pct exit, Book H (mature_rotation), and Book I (organic_breadth)."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from trenchlab.db import DB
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


class _FakeCabal:
    def __init__(self, kills=None):
        self.enabled = True
        self.runs_this_cycle = 0
        self._kills = kills or []

    def check(self, mint, now, known=None, research=False):
        return (self._kills, {})


class BooksHITests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self._tmp.name, "hi.db")
        self.db = DB(self.db_path)

    def tearDown(self):
        self.db.conn.close()
        self._tmp.cleanup()

    def test_fixed_take_profit_closes_with_tp_and_leaves_other_books_alone(self):
        cfg = json.loads(json.dumps(CFG))
        now = 1_700_000_000.0
        p = Pool(
            address="pool_tp",
            network="solana",
            name="TP / SOL",
            symbol="TP",
            token_mint="MintTP111",
            created_ts=now - 48 * 3600,
            price_usd=1.0,
            liquidity_usd=200000.0,
        )
        self.db.upsert_first_seen(p, now, [], now + 48 * 3600)
        self.db.add_sample(p.address, now, 1.0, 200000.0)

        # Book H has take_profit_pct: 35
        th = PaperTrader(cfg, self.db, book="H")
        th.on_signal(p, 50, now)
        # Book A has no take_profit_pct (trail_activate_pct: 20, trail_distance_pct: 10)
        ta = PaperTrader(cfg, self.db, book="A")
        ta.on_signal(p, 50, now)

        # Jump +45% next cycle -> Book H must close with "tp"; Book A stays open
        self.db.add_sample(p.address, now + 600, 1.45, 200000.0)
        th.manage(now + 600)
        ta.manage(now + 600)

        closed_h = self.db.closed_positions("H")
        self.assertEqual(len(closed_h), 1)
        self.assertEqual(closed_h[0]["exit_reason"], "tp")
        self.assertEqual(len(self.db.open_positions("A")), 1)

    def test_book_h_mature_rotation_filters(self):
        cfg = json.loads(json.dumps(CFG))
        cfg["coresight"]["enabled"] = False
        now = 1_700_000_000.0

        valid = Pool(
            address="pool_h_ok", network="solana", name="OK / SOL", symbol="OKMEME",
            token_mint="MintHOK", created_ts=now - 36 * 3600, price_usd=0.05,
            liquidity_usd=150000.0, vol_h1=40000.0, buys_h1=100, sells_h1=60,
            buyers_h1=70, sellers_h1=40, chg_h1=5.0,
        )
        honeypot = Pool(
            address="pool_h_hp", network="solana", name="HP / SOL", symbol="SCAM",
            token_mint="MintHHP", created_ts=now - 36 * 3600, price_usd=0.05,
            liquidity_usd=150000.0, vol_h1=40000.0, buys_h1=200, sells_h1=0,
            buyers_h1=80, sellers_h1=0, chg_h1=5.0,
        )
        too_high_ratio = Pool(
            address="pool_h_rat", network="solana", name="RAT / SOL", symbol="RAT",
            token_mint="MintHRAT", created_ts=now - 36 * 3600, price_usd=0.05,
            liquidity_usd=150000.0, vol_h1=40000.0, buys_h1=150, sells_h1=20,
            buyers_h1=80, sellers_h1=20, chg_h1=5.0,
        )
        young = Pool(
            address="pool_h_yng", network="solana", name="YNG / SOL", symbol="YNG",
            token_mint="MintHYNG", created_ts=now - 5 * 3600, price_usd=0.05,
            liquidity_usd=150000.0, vol_h1=40000.0, buys_h1=100, sells_h1=60,
            buyers_h1=70, sellers_h1=40, chg_h1=5.0,
        )
        wrapped = Pool(
            address="pool_h_btc", network="solana", name="WBTC / SOL", symbol="WBTC",
            token_mint="MintHBTC", created_ts=now - 360 * 3600, price_usd=90000.0,
            liquidity_usd=500000.0, vol_h1=100000.0, buys_h1=100, sells_h1=60,
            buyers_h1=70, sellers_h1=40, chg_h1=1.0,
        )

        th = PaperTrader(cfg, self.db, book="H")
        run_cycle(
            _FakeGecko([valid, honeypot, too_high_ratio, young, wrapped]),
            _FakeAuditor(ok=True), self.db, cfg, now=now, alert=False,
            dex_fetch=lambda *a, **kw: {}, trader_h=th,
        )
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("H")], ["MintHOK"])

        # Failed audit must block Book H
        bad_audit = Pool(
            address="pool_h_bad", network="solana", name="BAD / SOL", symbol="BADM",
            token_mint="MintHBAD", created_ts=now - 36 * 3600, price_usd=0.05,
            liquidity_usd=150000.0, vol_h1=40000.0, buys_h1=100, sells_h1=60,
            buyers_h1=70, sellers_h1=40, chg_h1=5.0,
        )
        run_cycle(
            _FakeGecko([bad_audit]), _FakeAuditor(ok=False, kills=["mint_active"]),
            self.db, cfg, now=now + 60, alert=False,
            dex_fetch=lambda *a, **kw: {}, trader_h=th,
        )
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("H")], ["MintHOK"])

    def test_book_i_organic_breadth_filters_and_cabal(self):
        cfg = json.loads(json.dumps(CFG))
        cfg["coresight"]["enabled"] = False
        now = 1_700_000_000.0

        valid = Pool(
            address="pool_i_ok", network="solana", name="ORG / SOL", symbol="ORG",
            token_mint="MintIOK", created_ts=now - 18 * 3600, price_usd=0.05,
            liquidity_usd=120000.0, vol_h1=60000.0, buys_h1=220, sells_h1=120,
            buyers_h1=150, sellers_h1=100, chg_h1=8.0,
        )
        low_bs_ratio = Pool(
            address="pool_i_low", network="solana", name="LOW / SOL", symbol="LOW",
            token_mint="MintILOW", created_ts=now - 18 * 3600, price_usd=0.05,
            liquidity_usd=120000.0, vol_h1=60000.0, buys_h1=150, sells_h1=140,
            buyers_h1=110, sellers_h1=105, chg_h1=8.0,
        )

        ti = PaperTrader(cfg, self.db, book="I")
        run_cycle(
            _FakeGecko([valid, low_bs_ratio]),
            _FakeAuditor(ok=True), self.db, cfg, now=now, alert=False,
            cabal=_FakeCabal(kills=[]),
            dex_fetch=lambda *a, **kw: {}, trader_i=ti,
        )
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("I")], ["MintIOK"])

        cabal_pool = Pool(
            address="pool_i_cab", network="solana", name="CAB / SOL", symbol="CAB",
            token_mint="MintICAB", created_ts=now - 18 * 3600, price_usd=0.05,
            liquidity_usd=120000.0, vol_h1=60000.0, buys_h1=220, sells_h1=120,
            buyers_h1=150, sellers_h1=100, chg_h1=8.0,
        )
        run_cycle(
            _FakeGecko([cabal_pool]),
            _FakeAuditor(ok=True), self.db, cfg, now=now + 60, alert=False,
            cabal=_FakeCabal(kills=["largest_cluster(25%)"]),
            dex_fetch=lambda *a, **kw: {}, trader_i=ti,
        )
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("I")], ["MintIOK"])

    def test_book_j_midcap_sweetspot_fdv_and_filters(self):
        cfg = json.loads(json.dumps(CFG))
        cfg["coresight"]["enabled"] = False
        now = 1_700_000_000.0

        valid = Pool(
            address="pool_j_ok", network="solana", name="MID / SOL", symbol="MIDMEME",
            token_mint="MintJOK", created_ts=now - 48 * 3600, price_usd=0.05,
            liquidity_usd=200000.0, fdv_usd=4_000_000.0, vol_h1=40000.0,
            buys_h1=100, sells_h1=60, buyers_h1=70, sellers_h1=40, chg_h1=2.0,
        )
        micro = Pool(
            address="pool_j_mic", network="solana", name="MIC / SOL", symbol="MIC",
            token_mint="MintJMIC", created_ts=now - 48 * 3600, price_usd=0.05,
            liquidity_usd=120000.0, fdv_usd=300_000.0, vol_h1=40000.0,
            buys_h1=100, sells_h1=60, buyers_h1=70, sellers_h1=40, chg_h1=2.0,
        )
        large = Pool(
            address="pool_j_lrg", network="solana", name="LRG / SOL", symbol="LRG",
            token_mint="MintJLRG", created_ts=now - 48 * 3600, price_usd=0.05,
            liquidity_usd=500000.0, fdv_usd=60_000_000.0, vol_h1=100000.0,
            buys_h1=100, sells_h1=60, buyers_h1=70, sellers_h1=40, chg_h1=2.0,
        )
        stock = Pool(
            address="pool_j_stk", network="solana", name="MCDx / SOL", symbol="MCDx",
            token_mint="MintJSTK", created_ts=now - 48 * 3600, price_usd=250.0,
            liquidity_usd=300000.0, fdv_usd=5_000_000.0, vol_h1=40000.0,
            buys_h1=100, sells_h1=60, buyers_h1=70, sellers_h1=40, chg_h1=1.0,
        )

        tj = PaperTrader(cfg, self.db, book="J")
        run_cycle(
            _FakeGecko([valid, micro, large, stock]),
            _FakeAuditor(ok=True), self.db, cfg, now=now, alert=False,
            dex_fetch=lambda *a, **kw: {}, trader_j=tj,
        )
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("J")], ["MintJOK"])

        bad_audit = Pool(
            address="pool_j_bad", network="solana", name="BAD / SOL", symbol="BADJ",
            token_mint="MintJBAD", created_ts=now - 48 * 3600, price_usd=0.05,
            liquidity_usd=200000.0, fdv_usd=4_000_000.0, vol_h1=40000.0,
            buys_h1=100, sells_h1=60, buyers_h1=70, sellers_h1=40, chg_h1=2.0,
        )
        run_cycle(
            _FakeGecko([bad_audit]),
            _FakeAuditor(ok=False, kills=["mint_active"]), self.db, cfg, now=now + 60, alert=False,
            dex_fetch=lambda *a, **kw: {}, trader_j=tj,
        )
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("J")], ["MintJOK"])


if __name__ == "__main__":
    unittest.main()
