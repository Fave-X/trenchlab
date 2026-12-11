"""Tests for CoreSight read-only API probe."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from trenchlab.__main__ import main as cli_main
from trenchlab.coresight import probe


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


if __name__ == "__main__":
    unittest.main()
