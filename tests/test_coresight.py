"""Tests for CoreSight API probe, archiver, and Books D/E."""
from datetime import datetime, timezone
import json
import os
import sys
import tempfile
from types import SimpleNamespace
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from trenchlab.__main__ import main as cli_main
from trenchlab.coresight import coresight_report, probe, sync_and_trade
from trenchlab.db import DB
from trenchlab.lab import build_report
from trenchlab.paper import PaperTrader

ROOT = os.path.join(os.path.dirname(__file__), "..")
with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
    CFG = json.load(f)


def _iso(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).isoformat().replace("+00:00", "Z")


def _cs_item(mint, symbol, called_at, visible_at, tier=1, liq=20000.0, bundler=5.0,
             rug=0.0, top10=15.0, smart=2, peak_mult=None):
    out = {"status": "measured" if peak_mult is not None else "measuring", "peak_multiple": peak_mult,
           "peak_market_cap": 100000.0 if peak_mult is not None else None,
           "peak_at": _iso(visible_at + 600) if peak_mult is not None else None}
    return {
        "mint": mint,
        "symbol": symbol,
        "name": symbol,
        "called_at": _iso(called_at),
        "visible_at": _iso(visible_at),
        "tier": tier,
        "market_cap_at_call": 50000.0,
        "liquidity_at_call": liq,
        "holders_at_call": 150,
        "alpha_score": 50,
        "rug_ratio": rug,
        "bundler_rate": bundler,
        "top10_rate": top10,
        "smart_money_count": smart,
        "outcome": out,
    }


class _FakePricer:
    def __init__(self, pools):
        self.pools = pools

    def top_pool(self, mint):
        return self.pools.get(mint)


def _make_pool(addr, mint, symbol, price=0.01, liq=20000.0):
    return SimpleNamespace(
        address=addr,
        network="solana",
        token_mint=mint,
        symbol=symbol,
        name=f"{symbol} / SOL",
        dex="pumpswap",
        source="coresight",
        created_ts=1700000000.0,
        price_usd=price,
        liquidity_usd=liq,
        gecko_url=lambda: f"https://www.geckoterminal.com/solana/pools/{addr}",
        to_dict=lambda: {"address": addr, "price_usd": price, "liquidity_usd": liq},
    )


class _FakeAuditor:
    def __init__(self, ok=True, kills=None):
        self.ok = ok
        self.kills = kills or []
        self.known_accounts = {}

    def audit(self, mint):
        return self.ok, self.kills, []


class TestCoreSightProbe(unittest.TestCase):
    def test_probe_pro_and_starter_shapes(self):
        responses = {
            "/calls?limit=5": (200, {
                "data": [{"id": "call_1", "mint": "MINT1", "symbol": "TEST"}],
                "meta": {"delay_minutes": 0, "has_more": True},
            }),
            "/rejects?limit=5": (403, {
                "error": {"code": "plan_required", "message": "Rejects are available on Pro only."},
            }),
            "/smart-wallets?limit=10": (403, {
                "error": {"code": "plan_required", "message": "Coming soon."},
            }),
            "/stats": (200, {"win_rate": 0.42, "total_calls": 100}),
        }
        logs = []
        with tempfile.TemporaryDirectory() as d:
            res = probe(
                "cs_live_dummy_key",
                out_dir=d,
                fetch=lambda path, key: responses[path],
                log=logs.append,
            )
            self.assertEqual(res["calls"]["status"], 200)
            self.assertEqual(res["rejects"]["status"], 403)
            self.assertEqual(res["smart_wallets"]["status"], 403)
            self.assertEqual(res["stats"]["status"], 200)
            for name in ("calls", "rejects", "smart_wallets", "stats"):
                path = os.path.join(d, f"coresight_{name}.json")
                self.assertTrue(os.path.exists(path), path)
                with open(path, encoding="utf-8") as f:
                    saved = json.load(f)
                self.assertEqual(saved["status"], res[name]["status"])
                self.assertEqual(saved["body"], res[name]["body"])
            self.assertIn("delay=0m", logs[0])

    def test_probe_redacts_secret(self):
        secret = "cs_live_SUPERSECRET123"
        logs = []

        def fake_fetch(path, key):
            return 401, {"error": {"code": "invalid_key", "message": f"Bad key {secret}"}}

        with tempfile.TemporaryDirectory() as d:
            probe(secret, out_dir=d, fetch=fake_fetch, log=logs.append)
            for fn in os.listdir(d):
                with open(os.path.join(d, fn), encoding="utf-8") as f:
                    content = f.read()
                self.assertNotIn(secret, content)
                self.assertIn("[REDACTED]", content)
            for line in logs:
                self.assertNotIn(secret, line)

    def test_cli_missing_key_returns_1(self):
        old = os.environ.pop("CORESIGHT_API_KEY", None)
        try:
            rc = cli_main(["coresight-probe"])
            self.assertEqual(rc, 1)
        finally:
            if old is not None:
                os.environ["CORESIGHT_API_KEY"] = old


class TestCoreSightSyncAndBooks(unittest.TestCase):
    def test_backfill_archives_without_trading_old_calls(self):
        now = 1800000000.0
        old = now - 5 * 86400
        pages = {
            "/calls?limit=50": (200, {
                "data": [
                    _cs_item("M1", "T1", old - 900, old, tier=1, peak_mult=None),
                    _cs_item("M2", "T2", old - 1800, old - 900, tier=2, peak_mult=2.5),
                ],
                "meta": {"has_more": True, "cursor": "C2", "delay_minutes": 15},
            }),
            "/calls?limit=50&cursor=C2": (200, {
                "data": [_cs_item("M3", "T3", old - 3600, old - 2700, tier=1, peak_mult=1.4)],
                "meta": {"has_more": False, "cursor": None, "delay_minutes": 15},
            }),
        }
        with tempfile.TemporaryDirectory() as d:
            db = DB(os.path.join(d, "t.db"))
            try:
                td = PaperTrader(CFG, db, book="D")
                te = PaperTrader(CFG, db, book="E")
                na, nd, ne = sync_and_trade(
                    db, CFG, now, trader_d=td, trader_e=te,
                    api_key="cs_live_test", fetch=lambda p, k: pages[p],
                )
                self.assertEqual((na, nd, ne), (3, 0, 0))
                self.assertEqual(db.coresight_count(), 3)
                self.assertEqual(len(db.open_positions("D")), 0)
                self.assertEqual(len(db.open_positions("E")), 0)

                first_ts_before = db.conn.execute(
                    "SELECT first_ingested_ts FROM coresight_calls WHERE mint='M1'"
                ).fetchone()[0]

                # Subsequent sync: only 1 page requested, updates peak_multiple, keeps first_ingested_ts
                seen_paths = []
                def fetch_next(p, k):
                    seen_paths.append(p)
                    return 200, {
                        "data": [_cs_item("M1", "T1", old - 900, old, tier=1, peak_mult=3.2)],
                        "meta": {"has_more": True, "cursor": "C2", "delay_minutes": 15},
                    }
                na2, nd2, ne2 = sync_and_trade(
                    db, CFG, now + 600, trader_d=td, trader_e=te,
                    api_key="cs_live_test", fetch=fetch_next,
                )
                self.assertEqual(seen_paths, ["/calls?limit=50"])
                self.assertEqual((na2, nd2, ne2), (0, 0, 0))
                row = db.conn.execute(
                    "SELECT peak_multiple, first_ingested_ts FROM coresight_calls WHERE mint='M1'"
                ).fetchone()
                self.assertAlmostEqual(row["peak_multiple"], 3.2)
                self.assertAlmostEqual(row["first_ingested_ts"], first_ts_before)
            finally:
                db.conn.close()

    def test_live_call_book_d_vs_book_e_filtering(self):
        now = 1800000000.0
        with tempfile.TemporaryDirectory() as d:
            db = DB(os.path.join(d, "t.db"))
            try:
                # Seed an archived row so sync runs in steady 1-page mode
                db.upsert_coresight_call((
                    "SEED", "SEED", "SEED", now - 86400, now - 86000, 1, 10000.0, 10000.0,
                    100, 45.0, 0.0, 0.0, 10.0, 1, "measured", 1.5, 15000.0, now - 80000, now - 86000, "{}"
                ))
                db.commit()

                def fetch_live(p, k):
                    return 200, {
                        "data": [
                            _cs_item("M_BUND", "BUND", now - 1000, now - 100, tier=2, liq=15000.0, bundler=59.5),
                            _cs_item("M_CLEAN", "CLN", now - 1100, now - 200, tier=1, liq=20000.0, bundler=5.0),
                        ],
                        "meta": {"has_more": False, "cursor": None, "delay_minutes": 15},
                    }

                pricer = _FakePricer({
                    "M_BUND": _make_pool("P_BUND", "M_BUND", "BUND", price=0.01, liq=15000.0),
                    "M_CLEAN": _make_pool("P_CLEAN", "M_CLEAN", "CLN", price=0.02, liq=20000.0),
                })
                td = PaperTrader(CFG, db, book="D")
                te = PaperTrader(CFG, db, book="E")
                na, nd, ne = sync_and_trade(
                    db, CFG, now, trader_d=td, trader_e=te,
                    auditor=_FakeAuditor(ok=True), pricer=pricer,
                    api_key="cs_live_test", fetch=fetch_live, log=lambda *a: None,
                )
                self.assertEqual((na, nd, ne), (2, 2, 1))
                self.assertEqual({p["token_mint"] for p in db.open_positions("D")}, {"M_BUND", "M_CLEAN"})
                self.assertEqual({p["token_mint"] for p in db.open_positions("E")}, {"M_CLEAN"})
                skips_e = [r[0] for r in db.paper_skip_counts("E")]
                self.assertIn("cs_e:bundler_high", skips_e)
            finally:
                db.conn.close()

    def test_coresight_report_in_build_report(self):
        now = 1800000000.0
        with tempfile.TemporaryDirectory() as d:
            db = DB(os.path.join(d, "t.db"))
            try:
                db.upsert_coresight_call((
                    "M1", "T1", "T1", now - 7200, now - 6300, 1, 20000.0, 15000.0,
                    120, 45.0, 0.0, 0.0, 15.0, 5, "measured", 3.5, 70000.0, now - 3600, now - 6000, "{}"
                ))
                db.upsert_coresight_call((
                    "M2", "T2", "T2", now - 7200, now - 6300, 2, 20000.0, 15000.0,
                    120, 45.0, 0.0, 35.0, 15.0, 0, "measured", 1.2, 24000.0, now - 3600, now - 6000, "{}"
                ))
                db.commit()
                cs_rep = coresight_report(db)
                self.assertIn("CORESIGHT ARCHIVE (2 calls archived, 2 measured)", cs_rep)
                self.assertIn("tier 1", cs_rep)
                self.assertIn("bundler >20%", cs_rep)
                self.assertIn("smart money 5+", cs_rep)
                full_rep = build_report(db, CFG, now)
                self.assertIn("CORESIGHT ARCHIVE", full_rep)
            finally:
                db.conn.close()


if __name__ == "__main__":
    unittest.main()
