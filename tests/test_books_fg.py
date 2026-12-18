"""Tests for Book F (Velocity Breakout) and Book G (CoreSight Tier 1/5 clean)."""
from datetime import datetime, timezone
import json
import os
import sys
import tempfile
from types import SimpleNamespace
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from trenchlab.coresight import _book_g_reject_reason, sync_and_trade
from trenchlab.db import DB
from trenchlab.gecko import Pool
from trenchlab.paper import PaperTrader
from trenchlab.scanner import run_cycle

ROOT = os.path.join(os.path.dirname(__file__), "..")
with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
    CFG = json.load(f)


def _iso(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).isoformat().replace("+00:00", "Z")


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


class _FakePricer:
    def __init__(self, liq=25000.0):
        self.liq = liq

    def top_pool(self, mint):
        return Pool(
            address=f"pool_{mint}",
            network="solana",
            name="TEST / SOL",
            symbol="TEST",
            token_mint=mint,
            price_usd=0.01,
            liquidity_usd=self.liq,
        )


class BooksFGTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self._tmp.name, "fg.db")
        self.db = DB(self.db_path)

    def tearDown(self):
        self.db.conn.close()
        self._tmp.cleanup()

    def test_book_f_velocity_breakout_entry_and_reject(self):
        cfg = json.loads(json.dumps(CFG))
        cfg["coresight"]["enabled"] = False
        now = 1_700_000_000.0

        fast_pool = Pool(
            address="pool_fast",
            network="solana",
            name="FAST / SOL",
            symbol="FAST",
            token_mint="MintFast111",
            created_ts=now - 3600,
            price_usd=0.01,
            liquidity_usd=40000.0,
            vol_h1=95000.0,   # > 2.0x liq
            buys_h1=120,      # > 1.5x sells
            sells_h1=50,
            buyers_h1=80,     # >= 50
            chg_h1=15.0,
        )
        slow_pool = Pool(
            address="pool_slow",
            network="solana",
            name="SLOW / SOL",
            symbol="SLOW",
            token_mint="MintSlow222",
            created_ts=now - 3600,
            price_usd=0.01,
            liquidity_usd=40000.0,
            vol_h1=20000.0,   # < 2.0x liq -> rejected
            buys_h1=120,
            sells_h1=50,
            buyers_h1=80,
            chg_h1=5.0,
        )

        trader_f = PaperTrader(cfg, self.db, book="F")
        run_cycle(
            _FakeGecko([fast_pool, slow_pool]),
            _FakeAuditor(ok=True),
            self.db,
            cfg,
            now=now,
            alert=False,
            dex_fetch=lambda *a, **kw: {},
            trader_f=trader_f,
        )
        opens = self.db.open_positions("F")
        self.assertEqual([p["token_mint"] for p in opens], ["MintFast111"])

        # Failed audit must block Book F
        bad_audit_pool = Pool(
            address="pool_rug",
            network="solana",
            name="RUG / SOL",
            symbol="RUG",
            token_mint="MintRug333",
            created_ts=now - 3600,
            price_usd=0.01,
            liquidity_usd=50000.0,
            vol_h1=150000.0,
            buys_h1=200,
            sells_h1=40,
            buyers_h1=90,
            chg_h1=20.0,
        )
        run_cycle(
            _FakeGecko([bad_audit_pool]),
            _FakeAuditor(ok=False, kills=["mint_active"]),
            self.db,
            cfg,
            now=now + 60,
            alert=False,
            dex_fetch=lambda *a, **kw: {},
            trader_f=trader_f,
        )
        opens_after = self.db.open_positions("F")
        self.assertEqual([p["token_mint"] for p in opens_after], ["MintFast111"])

    def test_book_g_coresight_filters_and_backcompat_tuple(self):
        cfg = json.loads(json.dumps(CFG))
        now = 1_700_000_600.0
        cg = cfg["coresight_g"]

        pool_ok = SimpleNamespace(liquidity_usd=25000.0)
        pool_low = SimpleNamespace(liquidity_usd=8000.0)

        self.assertIsNone(_book_g_reject_reason({"tier": 5, "bundler_rate": 5, "rug_ratio": 0, "top10_rate": 20}, pool_ok, cg))
        self.assertEqual(_book_g_reject_reason({"tier": 2, "bundler_rate": 5, "rug_ratio": 0, "top10_rate": 20}, pool_ok, cg), "cs_g:tier_2_excluded")
        self.assertEqual(_book_g_reject_reason({"tier": 1, "bundler_rate": 25, "rug_ratio": 0, "top10_rate": 20}, pool_ok, cg), "cs_g:bundler_high")
        self.assertEqual(_book_g_reject_reason({"tier": 1, "bundler_rate": 5, "rug_ratio": 0, "top10_rate": 20}, pool_low, cg), "cs_g:liquidity_too_low")

        items = [
            {
                "mint": "MintT5Clean",
                "symbol": "T5OK",
                "called_at": _iso(now - 900),
                "visible_at": _iso(now - 60),
                "tier": 5,
                "liquidity_at_call": 25000.0,
                "bundler_rate": 4.0,
                "rug_ratio": 0.0,
                "top10_rate": 18.0,
                "alpha_score": 70,
            },
            {
                "mint": "MintT2Skip",
                "symbol": "T2NO",
                "called_at": _iso(now - 900),
                "visible_at": _iso(now - 60),
                "tier": 2,
                "liquidity_at_call": 25000.0,
                "bundler_rate": 4.0,
                "rug_ratio": 0.0,
                "top10_rate": 18.0,
                "alpha_score": 70,
            },
        ]

        def fake_fetch(url, key):
            return 200, {"data": items, "meta": {"delay_minutes": 15, "has_more": False}}

        trader_g = PaperTrader(cfg, self.db, book="G")
        res = sync_and_trade(
            self.db,
            cfg,
            now,
            pricer=_FakePricer(liq=25000.0),
            api_key="cs_test_dummy",
            fetch=fake_fetch,
            trader_g=trader_g,
        )
        # 3-tuple return must stay backwards-compatible
        self.assertEqual(len(res), 3)
        self.assertEqual(res[0], 2)
        self.assertEqual([p["token_mint"] for p in self.db.open_positions("G")], ["MintT5Clean"])
        skips = {r[0]: r[1] for r in self.db.paper_skip_counts("G")}
        self.assertEqual(skips.get("cs_g:tier_2_excluded"), 1)


if __name__ == "__main__":
    unittest.main()
