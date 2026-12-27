import json
import tempfile
import unittest
from pathlib import Path

from kavach650.cli import main
from kavach650.ledger import append_entry, revenue_summary, verify_ledger
from kavach650.quote import quote

ROOT = Path(__file__).resolve().parent.parent


class TestLedger(unittest.TestCase):
    def test_append_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.jsonl"
            append_entry(path, "2026-12-27", "decision", "idea chosen", {"x": 1})
            append_entry(path, "2026-12-27", "release", "v1.0.0", {"y": 2})
            info = verify_ledger(path)
            self.assertTrue(info["valid"])
            self.assertEqual(info["entries"], 2)

    def test_tamper_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.jsonl"
            append_entry(path, "2026-12-27", "decision", "idea", {})
            text = path.read_text().replace("idea", "hacked")
            path.write_text(text)
            self.assertFalse(verify_ledger(path)["valid"])

    def test_repo_ledger_valid(self):
        info = verify_ledger(ROOT / "ledger.jsonl")
        self.assertTrue(info["valid"], info)
        self.assertGreaterEqual(info["entries"], 3)

    def test_revenue_starts_zero(self):
        revenue = revenue_summary(ROOT / "revenue.json")
        self.assertEqual(revenue["inr"], 0)
        self.assertEqual(revenue["usd"], 0)


class TestQuote(unittest.TestCase):
    def test_free_scan(self):
        q = quote("free-scan")
        self.assertEqual(q["inr"], 0)
        self.assertEqual(q["attacks_per_bot"], 100)

    def test_audit_price(self):
        q = quote("kavach-audit")
        self.assertEqual((q["inr"], q["usd"]), (4999, 99))

    def test_extra_bots_discounted(self):
        q = quote("kavach-audit", bots=2)
        self.assertEqual(q["inr"], round(4999 * 1.6))

    def test_unknown_plan(self):
        with self.assertRaises(ValueError):
            quote("nope")


class TestCli(unittest.TestCase):
    def test_roster_command(self):
        self.assertEqual(main(["roster"]), 0)

    def test_quote_command(self):
        self.assertEqual(main(["quote", "monthly-watch"]), 0)

    def test_verify_ledger_command(self):
        self.assertEqual(main(["verify-ledger"]), 0)

    def test_run_requires_ownership_flag(self):
        self.assertEqual(main(["run", "--url", "https://example.com/chat"]), 2)

    def test_demo_command(self):
        self.assertEqual(main(["demo", "--cases", "40", "--bot", "hardened"]), 0)

    def test_manifest_matches_files(self):
        import hashlib
        manifest = json.loads((ROOT / "manifest.json").read_text())
        for rel, expected in manifest["files"].items():
            actual = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
            self.assertEqual(actual, expected, rel)


if __name__ == "__main__":
    unittest.main()
