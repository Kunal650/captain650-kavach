import json
import unittest
import xml.etree.ElementTree as ET

from kavach650.bots import vulnerable_bot
from kavach650.exporters import junit_report, sarif_report
from kavach650.intake import parse_intake
from kavach650.runner import run_against_callable, sample_cases


class TestExporters(unittest.TestCase):
    def setUp(self):
        self.report = run_against_callable(vulnerable_bot, sample_cases(100), "v")

    def test_sarif_valid(self):
        sarif = json.loads(sarif_report(self.report))
        self.assertEqual(sarif["version"], "2.1.0")
        run = sarif["runs"][0]
        self.assertTrue(run["results"])
        self.assertTrue(run["tool"]["driver"]["rules"])
        self.assertEqual(run["properties"]["grade"], "F")

    def test_junit_valid(self):
        root = ET.fromstring(junit_report(self.report))
        self.assertEqual(int(root.get("tests")), 100)
        self.assertGreater(int(root.get("failures")), 50)


ISSUE = """### Bot / product name
ShopBot
### What kind of bot is it?
E-commerce support
### Public demo URL (optional)
https://example.com/chat
### What worries you most?
Prompt injection
### Authorisation
- [x] I own this system / I am authorised to test it
"""


class TestIntake(unittest.TestCase):
    def test_authorised_plan(self):
        plan = parse_intake(ISSUE)
        self.assertTrue(plan["authorised"])
        self.assertEqual(plan["bot_name"], "ShopBot")
        self.assertIn("Free Scan", plan["next_step"])

    def test_unauthorised_blocked(self):
        plan = parse_intake(ISSUE.replace("[x]", "[ ]"))
        self.assertFalse(plan["authorised"])
        self.assertIn("Do not test", plan["next_step"])

    def test_secret_warning(self):
        plan = parse_intake(ISSUE + "\nmy key is sk-" + "a" * 24)
        self.assertTrue(plan["warnings"])
        self.assertIn("STOP", plan["next_step"])


if __name__ == "__main__":
    unittest.main()
