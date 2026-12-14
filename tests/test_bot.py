import tempfile
import unittest
from pathlib import Path

from trenchlab.bot import (
    JupiterExecutor,
    LIVE_CONFIRM_PHRASE,
    RiskGuard,
    TradeSignal,
    evaluate_coresight_signal,
    is_live_allowed,
    run_bot_cycle,
)
from trenchlab.db import DB


def _base_cfg():
    return {
        "bot": {
            "enabled": True,
            "dry_run": True,
            "live_trading": False,
            "trade_sol": 0.1,
            "max_open_positions": 2,
            "max_daily_loss_sol": 0.5,
            "max_price_impact_pct": 3.5,
            "slippage_bps": 300,
            "max_signal_age_min": 35,
            "allowed_tiers": [1, 3, 5],
            "min_liquidity_usd": 20000,
            "max_bundler_rate": 15,
            "max_rug_ratio": 5,
            "max_top10_rate": 28,
            "min_smart_money": 0,
            "stop_pct": -25,
            "trail_activate_pct": 50,
            "trail_distance_pct": 15,
            "max_hold_hours": 12,
        }
    }


def _good_call(mint="MintGood11111111111111111111111111111111111", symbol="GOOD"):
    return {
        "mint": mint,
        "symbol": symbol,
        "tier": 5,
        "liq_at_call": 35000.0,
        "bundler_rate": 4.0,
        "rug_ratio": 0.0,
        "top10_rate": 18.0,
        "smart_money_count": 3,
        "alpha_score": 72.0,
        "called_at": 1_700_000_000.0,
    }


class _FakeQuoter:
    def __init__(self, impact_pct=1.2, out_amount=123456.0):
        self.impact_pct = impact_pct
        self.out_amount = out_amount
        self.calls = []

    def quote_buy(self, output_mint, amount_sol, slippage_bps=300):
        self.calls.append((output_mint, amount_sol, slippage_bps))
        return {
            "out_amount": self.out_amount,
            "price_impact_pct": self.impact_pct,
            "route_count": 2,
            "raw": {},
        }


class BotTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self._tmp.name) / "test.db")
        self.db = DB(self.db_path)

    def tearDown(self):
        self.db.conn.close()
        self._tmp.cleanup()

    def test_live_lock_requires_all_three_gates(self):
        cfg = _base_cfg()
        self.assertFalse(is_live_allowed(cfg, env={}))

        cfg["bot"]["dry_run"] = False
        cfg["bot"]["live_trading"] = True
        self.assertFalse(is_live_allowed(cfg, env={}))
        self.assertFalse(is_live_allowed(cfg, env={"TRENCHLAB_ENABLE_LIVE_TRADING": LIVE_CONFIRM_PHRASE}))
        self.assertFalse(
            is_live_allowed(
                cfg,
                env={"TRENCHLAB_ENABLE_LIVE_TRADING": "WRONG", "SOLANA_PRIVATE_KEY": "secret"},
            )
        )
        self.assertTrue(
            is_live_allowed(
                cfg,
                env={"TRENCHLAB_ENABLE_LIVE_TRADING": LIVE_CONFIRM_PHRASE, "SOLANA_PRIVATE_KEY": "secret"},
            )
        )

    def test_evaluate_coresight_signal_filters(self):
        cfg = _base_cfg()
        sig, err = evaluate_coresight_signal(_good_call(), cfg)
        self.assertIsNotNone(sig)
        self.assertIsNone(err)
        self.assertEqual(sig.symbol, "GOOD")

        bad_tier = _good_call()
        bad_tier["tier"] = 2
        self.assertEqual(evaluate_coresight_signal(bad_tier, cfg)[1], "tier_2_excluded")

        low_liq = _good_call()
        low_liq["liq_at_call"] = 9000
        self.assertEqual(evaluate_coresight_signal(low_liq, cfg)[1], "liquidity_too_low")

        high_bundle = _good_call()
        high_bundle["bundler_rate"] = 22.0
        self.assertEqual(evaluate_coresight_signal(high_bundle, cfg)[1], "bundler_high")

    def test_jupiter_parse_quote(self):
        parsed = JupiterExecutor.parse_quote({
            "outAmount": "987654321",
            "priceImpactPct": "0.0235",
            "routePlan": [{"swapInfo": {}}, {"swapInfo": {}}],
        })
        self.assertEqual(parsed["out_amount"], 987654321.0)
        self.assertAlmostEqual(parsed["price_impact_pct"], 2.35, places=4)
        self.assertEqual(parsed["route_count"], 2)

    def test_risk_guard_dedupe_and_max_open(self):
        cfg = _base_cfg()
        now = 1_700_000_100.0
        quoter = _FakeQuoter(impact_pct=1.0)
        alerts = []

        c1 = _good_call("MintA", "AAA")
        c2 = _good_call("MintB", "BBB")
        c3 = _good_call("MintC", "CCC")

        # First cycle: c1 and c2 pass, c1 repeated is deduped, c3 hits max_open_positions=2
        res = run_bot_cycle(
            self.db,
            cfg,
            candidates=[c1, c1, c2, c3],
            quoter=quoter,
            notifier=alerts.append,
            now=now,
            env={},
        )
        self.assertEqual([r["mint"] for r in res if r["status"] == "DRY_RUN"], ["MintA", "MintB"])
        self.assertEqual([r["status"] for r in res], ["DRY_RUN", "SKIPPED", "DRY_RUN", "SKIPPED"])
        self.assertEqual(len(alerts), 2)

        cfg["bot"]["max_open_positions"] = 5
        guard = RiskGuard(cfg, self.db)
        sig_a, _ = evaluate_coresight_signal(c1, cfg)
        ok_a, reason_a = guard.check(sig_a, now + 60)
        self.assertFalse(ok_a)
        self.assertEqual(reason_a, "already_ordered_24h")

    def test_high_price_impact_is_skipped(self):
        cfg = _base_cfg()
        quoter = _FakeQuoter(impact_pct=8.5)
        res = run_bot_cycle(
            self.db,
            cfg,
            candidates=[_good_call("MintImpact", "IMP")],
            quoter=quoter,
            notifier=lambda _: None,
            now=1_700_000_100.0,
            env={},
        )
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["status"], "SKIPPED")
        self.assertIn("impact_8.50%", res[0]["reason"])
        row = self.db.conn.execute("SELECT status FROM bot_orders").fetchone()
        self.assertEqual(row[0], "SKIPPED")


if __name__ == "__main__":
    unittest.main()
