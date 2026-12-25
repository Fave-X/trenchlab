"""Tests for Hyperliquid Perpetual Futures Paper Trading (Books M & N)."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from trenchlab.db import DB
from trenchlab import hyperliquid as hl
from trenchlab.lab import build_report

ROOT = os.path.join(os.path.dirname(__file__), "..")
with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
    CFG = json.load(f)


def _mock_univ(marks=None, funding=None):
    coins = [f"C{i}" for i in range(10)]
    univ = {}
    for i, c in enumerate(coins):
        univ[c] = {
            "mark_px": (marks or {}).get(c, 100.0),
            "funding": (funding or {}).get(c, (i - 4.5) * 0.0002),
            "day_vol": 10_000_000.0 - i * 100_000.0,
            "oi_usd": 5_000_000.0,
        }
    return univ


def _make_bars(closes, start_ms=0):
    return [(start_ms + i * 3600_000, c, c * 1.01, c * 0.99, c) for i, c in enumerate(closes)]


class HyperliquidTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self._tmp.name, "hl.db")
        self.db = DB(self.db_path)

    def tearDown(self):
        self.db.conn.close()
        self._tmp.cleanup()

    def test_book_m_funding_carry_balance_accrual_rebalance_and_reconcile(self):
        cfg = json.loads(json.dumps(CFG))
        cfg["hyperliquid"]["book_m"]["k_top"] = 2
        now = 1_700_000_000.0

        # C0, C1 lowest funding (longs); C8, C9 highest funding (shorts)
        univ = _mock_univ()
        def fake_post(payload):
            if payload["type"] == "fundingHistory":
                c = payload["coin"]
                return [{"time": int(now * 1000), "fundingRate": str(univ[c]["funding"])}]
            return []

        opened = hl.run_book_m_funding_carry(self.db, univ, cfg, now, post=fake_post, sleep_s=0)
        self.assertEqual(opened, 4)
        opens = self.db.hl_open_positions("M")
        longs = {p["coin"] for p in opens if p["side"] == 1}
        shorts = {p["coin"] for p in opens if p["side"] == -1}
        self.assertEqual(longs, {"C0", "C1"})
        self.assertEqual(shorts, {"C8", "C9"})
        # 50% long + 50% short = $250 + $250
        self.assertAlmostEqual(sum(p["notional_usd"] for p in opens if p["side"] == 1), 250.0, places=2)
        self.assertAlmostEqual(sum(p["notional_usd"] for p in opens if p["side"] == -1), 250.0, places=2)

        # Advance 1 hour -> funding accrues positively on both lowest-funding longs and highest-funding shorts
        hl.run_book_m_funding_carry(self.db, univ, cfg, now + 3600, post=fake_post, sleep_s=0)
        opens_1h = self.db.hl_open_positions("M")
        self.assertTrue(all(p["cum_funding_usd"] > 0 for p in opens_1h))

        # Flip funding after 48h -> closes old 4, opens new 4, ledger reconciles
        univ2 = _mock_univ(funding={f"C{i}": (4.5 - i) * 0.0002 for i in range(10)})
        def fake_post2(payload):
            if payload["type"] == "fundingHistory":
                c = payload["coin"]
                return [{"time": int((now + 48 * 3600) * 1000), "fundingRate": str(univ2[c]["funding"])}]
            return []
        opened2 = hl.run_book_m_funding_carry(self.db, univ2, cfg, now + 48 * 3600, post=fake_post2, sleep_s=0)
        self.assertEqual(opened2, 4)
        self.assertEqual(len(self.db.hl_closed_positions("M")), 4)
        st = hl._book_summary(self.db, "M")
        self.assertTrue(st["reconciles"])

        # Report includes Book M
        rep = build_report(self.db, cfg, now + 48 * 3600)
        self.assertIn("HYPERLIQUID PERPS BOOK M", rep)

    def test_book_n_zscore_regime_and_exits(self):
        cfg = json.loads(json.dumps(CFG))
        now = 1_700_000_000.0
        univ = {
            "BTC": {"mark_px": 50000.0, "funding": 0.0, "day_vol": 5e8, "oi_usd": 5e8},
            "SPIKE": {"mark_px": 120.0, "funding": 0.0002, "day_vol": 1e7, "oi_usd": 5e6},
            "DUMP": {"mark_px": 80.0, "funding": -0.0002, "day_vol": 1e7, "oi_usd": 5e6},
        }
        # Oscillating base around 100 so std > 0, then final bar jumps to 120 (z >> +2.5) or drops to 80 (z << -2.8)
        base = [100.0 + (1.0 if i % 2 == 0 else -1.0) for i in range(72)]
        btc_bear = [60000.0 - i * 50.0 for i in range(200)]  # BTC < EMA168
        btc_bull = [40000.0 + i * 50.0 for i in range(200)]  # BTC > EMA168

        def post_bear(payload):
            c = payload["req"]["coin"]
            if c == "BTC":
                return [{"t": i * 3600_000, "o": v, "h": v, "l": v, "c": v} for i, v in enumerate(btc_bear)]
            if c == "SPIKE":
                arr = base + [120.0, 120.0]
                return [{"t": i * 3600_000, "o": v, "h": v, "l": v, "c": v} for i, v in enumerate(arr)]
            if c == "DUMP":
                arr = base + [80.0, 80.0]
                return [{"t": i * 3600_000, "o": v, "h": v, "l": v, "c": v} for i, v in enumerate(arr)]
            return []

        # Bear regime: shorts SPIKE, blocks DUMP long
        opened = hl.run_book_n_zscore_regime(self.db, univ, cfg, now, post=post_bear, sleep_s=0)
        self.assertEqual(opened, 1)
        opens = self.db.hl_open_positions("N")
        self.assertEqual((opens[0]["coin"], opens[0]["side"]), ("SPIKE", -1))

        # Price drops 15% on SPIKE short -> hits +12% TP!
        univ_tp = dict(univ)
        univ_tp["SPIKE"] = {**univ["SPIKE"], "mark_px": 100.0}
        hl.run_book_n_zscore_regime(self.db, univ_tp, cfg, now + 600, post=post_bear, sleep_s=0)
        closed = self.db.hl_closed_positions("N")
        self.assertEqual(len(closed), 1)
        self.assertEqual(closed[0]["exit_reason"], "tp")
        self.assertTrue(hl._book_summary(self.db, "N")["reconciles"])

        # Next hour, Bull regime: DUMP long is ALLOWED
        def post_bull(payload):
            if payload["req"]["coin"] == "BTC":
                return [{"t": i * 3600_000, "o": v, "h": v, "l": v, "c": v} for i, v in enumerate(btc_bull)]
            return post_bear(payload)

        opened_bull = hl.run_book_n_zscore_regime(self.db, univ, cfg, now + 3600, post=post_bull, sleep_s=0)
        self.assertEqual(opened_bull, 1)
        self.assertEqual([(p["coin"], p["side"]) for p in self.db.hl_open_positions("N")], [("DUMP", 1)])

        # Test stop-loss (-10%): DUMP drops from 80 to 70 (-12.5%)
        univ_stop = dict(univ)
        univ_stop["DUMP"] = {**univ["DUMP"], "mark_px": 70.0}
        hl.run_book_n_zscore_regime(self.db, univ_stop, cfg, now + 4200, post=post_bull, sleep_s=0)
        closed2 = {p["coin"]: p["exit_reason"] for p in self.db.hl_closed_positions("N")}
        self.assertEqual(closed2["DUMP"], "stop")


if __name__ == "__main__":
    unittest.main()
