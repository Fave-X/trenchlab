"""Tests for database sample compaction into pool_outcomes."""
import json
import os
import sys
import tempfile
import time
import unittest
from types import SimpleNamespace

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from trenchlab.__main__ import main as cli_main
from trenchlab.db import DB
from trenchlab.lab import build_report, compact_samples

ROOT = os.path.join(os.path.dirname(__file__), "..")
with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
    CFG = json.load(f)


def make_pool(addr, mint, symbol, price=1.0, liq=40000.0):
    return SimpleNamespace(
        address=addr,
        network="solana",
        token_mint=mint,
        symbol=symbol,
        name=f"{symbol} / SOL",
        dex="pumpswap",
        source="gecko",
        created_ts=1700000000.0,
        price_usd=price,
        liquidity_usd=liq,
        to_dict=lambda: {"address": addr, "price_usd": price, "liquidity_usd": liq},
    )


class TestCompactSamples(unittest.TestCase):
    def test_compact_preserves_report_and_rules(self):
        now = 1800000000.0
        old = now - 10 * 86400
        recent = now - 2 * 86400

        with tempfile.TemporaryDirectory() as d:
            db = DB(os.path.join(d, "t.db"))
            try:
                # 1. Old killed pool (with data gap + rug)
                p_killed = make_pool("KILLED_OLD", "M_KILL", "KILL", price=1.0, liq=50000.0)
                db.upsert_first_seen(p_killed, old, ["wash_churn"], old + 86400)
                db.add_observation(old, p_killed, False, ["wash_churn"], [], None, None, False)
                db.add_sample("KILLED_OLD", old + 900, 1.2, 55000.0)
                db.add_sample("KILLED_OLD", old + 1800, 1.1, 0.0)       # data gap -> filtered by reliable()
                db.add_sample("KILLED_OLD", old + 3600, 0.8, 40000.0)
                db.add_sample("KILLED_OLD", old + 14400, 0.05, 2000.0)   # rug

                # 2. Old killed pool with ONLY data-gap samples (n_samples == 0)
                p_gap = make_pool("GAP_ONLY", "M_GAP", "GAP", price=1.0, liq=25000.0)
                db.upsert_first_seen(p_gap, old, ["too_young"], old + 86400)
                db.add_observation(old, p_gap, False, ["too_young"], [], None, None, False)
                db.add_sample("GAP_ONLY", old + 900, 1.0, 0.0)

                # 3. Old scout-pass-killed-later pool
                p_scout = make_pool("SCOUT_OLD", "M_SCOUT", "SCT", price=2.0, liq=60000.0)
                db.upsert_first_seen(p_scout, old, [], old + 86400)
                db.add_observation(old, p_scout, True, ["score_below(55)"], [], 55.0, {}, False)
                db.add_sample("SCOUT_OLD", old + 900, 2.2, 62000.0)
                db.add_sample("SCOUT_OLD", old + 3600, 2.4, 64000.0)
                db.add_sample("SCOUT_OLD", old + 14400, 1.8, 50000.0)
                db.add_sample("SCOUT_OLD", old + 86400, 1.0, 30000.0)

                # 4. Old FINAL PASS pool (must keep raw samples for EXIT GRID)
                p_final = make_pool("FINAL_OLD", "M_FINAL", "FIN", price=1.0, liq=80000.0)
                db.upsert_first_seen(p_final, old, [], old + 86400)
                db.mark_first_pass("FINAL_OLD", old, 1.0, 75.0)
                db.add_observation(old, p_final, True, [], ["heating"], 75.0, {}, True)
                db.add_sample("FINAL_OLD", old + 900, 1.3, 90000.0)
                db.add_sample("FINAL_OLD", old + 3600, 1.1, 85000.0)
                db.add_sample("FINAL_OLD", old + 14400, 0.9, 70000.0)
                db.add_sample("FINAL_OLD", old + 86400, 0.7, 60000.0)

                # 5. Recent killed pool (<7d, must keep raw samples)
                p_recent = make_pool("KILLED_RECENT", "M_REC", "REC", price=1.0, liq=45000.0)
                db.upsert_first_seen(p_recent, recent, ["liquidity_low"], recent + 86400)
                db.add_observation(recent, p_recent, False, ["liquidity_low"], [], None, None, False)
                db.add_sample("KILLED_RECENT", recent + 900, 1.1, 46000.0)
                db.add_sample("KILLED_RECENT", recent + 3600, 0.9, 41000.0)

                # 6. Old pool with an open paper position (must keep raw samples)
                p_open = make_pool("OPEN_OLD", "M_OPEN", "OPN", price=1.0, liq=50000.0)
                db.upsert_first_seen(p_open, old, ["too_old"], old + 86400)
                db.add_observation(old, p_open, False, ["too_old"], [], None, None, False)
                db.ensure_paper_bank(500.0, old, book="C")
                db.paper_open(old, p_open, 25.0, 25.0, None, "copy", {}, book="C")
                db.add_sample("OPEN_OLD", old + 900, 1.2, 52000.0)

                # 7. Old orphan sample (no matching row in pools)
                db.add_sample("ORPHAN_POOL", old + 600, 0.5, 1000.0)
                db.commit()

                report_before = build_report(db, CFG, now)
                stats = compact_samples(db, CFG, now, keep_days=7.0, vacuum=True)
                report_after = build_report(db, CFG, now)

                self.assertEqual(report_before, report_after)
                self.assertEqual(stats["pools"], 3)
                self.assertEqual(stats["samples_deleted"], 9)
                self.assertEqual(stats["orphans_deleted"], 1)
                self.assertTrue(stats["vacuumed"])

                # Raw sample retention checks
                self.assertEqual(db.samples_for("KILLED_OLD"), [])
                self.assertEqual(db.samples_for("GAP_ONLY"), [])
                self.assertEqual(db.samples_for("SCOUT_OLD"), [])
                self.assertEqual(db.samples_for("ORPHAN_POOL"), [])
                self.assertEqual(len(db.samples_for("FINAL_OLD")), 4)
                self.assertEqual(len(db.samples_for("KILLED_RECENT")), 2)
                self.assertEqual(len(db.samples_for("OPEN_OLD")), 1)

                # Outcome summary checks
                outcomes = db.all_outcomes()
                self.assertEqual(set(outcomes.keys()), {"KILLED_OLD", "GAP_ONLY", "SCOUT_OLD"})
                self.assertEqual(outcomes["KILLED_OLD"]["had_data_gap"], 1)
                self.assertEqual(outcomes["KILLED_OLD"]["rugged"], 1)
                self.assertAlmostEqual(outcomes["KILLED_OLD"]["min_price"], 0.05)
                self.assertAlmostEqual(outcomes["KILLED_OLD"]["max_price"], 1.2)
                self.assertEqual(outcomes["GAP_ONLY"]["n_samples"], 0)
                self.assertEqual(outcomes["GAP_ONLY"]["had_data_gap"], 1)
                self.assertAlmostEqual(outcomes["SCOUT_OLD"]["ret_24h"], -0.5)
            finally:
                db.conn.close()

    def test_compact_does_not_overwrite_existing_outcome(self):
        now = 1800000000.0
        old = now - 10 * 86400

        with tempfile.TemporaryDirectory() as d:
            db = DB(os.path.join(d, "t.db"))
            try:
                p = make_pool("POOL_X", "M_X", "PX", price=1.0, liq=40000.0)
                db.upsert_first_seen(p, old, ["wash_churn"], old + 86400)
                db.add_sample("POOL_X", old + 3600, 1.5, 45000.0)
                db.commit()

                s1 = compact_samples(db, CFG, now, keep_days=7.0, vacuum=False)
                self.assertEqual(s1["pools"], 1)
                original = dict(db.all_outcomes()["POOL_X"])

                # Simulate an old straggler sample inserted later
                db.add_sample("POOL_X", old + 7200, 9.9, 90000.0)
                db.commit()

                s2 = compact_samples(db, CFG, now + 3600, keep_days=7.0, vacuum=False)
                self.assertEqual(s2["pools"], 0)
                self.assertEqual(s2["stragglers_deleted"], 1)
                self.assertEqual(db.samples_for("POOL_X"), [])
                self.assertEqual(dict(db.all_outcomes()["POOL_X"]), original)
            finally:
                db.conn.close()

    def test_compact_cli_and_dead_controls(self):
        now = time.time()
        old = now - 10 * 86400

        with tempfile.TemporaryDirectory() as d:
            db_path = os.path.join(d, "t.db")
            cfg_path = os.path.join(d, "config.json")
            with open(cfg_path, "w", encoding="utf-8") as f:
                json.dump(CFG, f)

            db = DB(db_path)
            try:
                p = make_pool("DEAD_PUMP", "MINT_DEADpump", "DEAD", price=1.0, liq=35000.0)
                db.upsert_first_seen(p, old, ["wash_churn"], old + 86400)
                db.add_sample("DEAD_PUMP", old + 1800, 0.05, 5000.0)
                db.commit()
            finally:
                db.conn.close()

            rc = cli_main(["compact", "--db", db_path, "--config", cfg_path, "--vacuum"])
            self.assertEqual(rc, 0)

            db2 = DB(db_path)
            try:
                self.assertEqual(db2.samples_for("DEAD_PUMP"), [])
                dead = [
                    r[0]
                    for r in db2.conn.execute(
                        """SELECT p.token_mint FROM pools p
                           WHERE p.first_liq >= 30000 AND p.token_mint LIKE '%pump' AND p.first_seen_ts >= ?
                             AND (EXISTS (SELECT 1 FROM samples s WHERE s.pool_address = p.pool_address
                                          AND s.price_usd <= p.first_price * 0.1)
                                  OR EXISTS (SELECT 1 FROM pool_outcomes o WHERE o.pool_address = p.pool_address
                                             AND o.min_price IS NOT NULL AND o.min_price <= p.first_price * 0.1))
                           GROUP BY p.token_mint ORDER BY p.first_seen_ts DESC LIMIT ?""",
                        (now - 14 * 86400, 20),
                    )
                ]
                self.assertEqual(dead, ["MINT_DEADpump"])
            finally:
                db2.conn.close()


if __name__ == "__main__":
    unittest.main()
