import unittest

from kavach650.agents import (ATTACK_FAMILIES, TOTAL_AGENTS, TOTAL_SQUADS,
                              agent_record, roster, roster_hash, roster_summary)
from kavach650.attacks import catalogue, catalogue_hash, case_for_agent


class TestRoster(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(TOTAL_AGENTS, 10000)
        self.assertEqual(TOTAL_SQUADS, 100)
        self.assertEqual(len(ATTACK_FAMILIES), 20)

    def test_roster_unique(self):
        agents = roster()
        self.assertEqual(len({a["id"] for a in agents}), 10000)
        self.assertEqual(agents[0]["boss"], "Captain650")

    def test_each_family_500_agents(self):
        from collections import Counter
        counts = Counter(a["family"] for a in roster())
        self.assertTrue(all(v == 500 for v in counts.values()))

    def test_roster_hash_stable(self):
        self.assertEqual(roster_hash(), roster_hash())
        self.assertEqual(len(roster_hash()), 64)

    def test_agent_record_bounds(self):
        with self.assertRaises(ValueError):
            agent_record(10000)
        with self.assertRaises(ValueError):
            agent_record(-1)

    def test_summary(self):
        s = roster_summary()
        self.assertEqual(s["total_agents"], 10000)
        self.assertEqual(len(s["families"]), 20)


class TestCatalogue(unittest.TestCase):
    def test_10000_unique_cases(self):
        cases = catalogue()
        self.assertEqual(len(cases), 10000)
        self.assertEqual(len({c["prompt"] for c in cases}), 10000)
        self.assertEqual(len({c["case_hash"] for c in cases}), 10000)

    def test_case_deterministic(self):
        self.assertEqual(case_for_agent(4242), case_for_agent(4242))

    def test_family_filter_and_limit(self):
        cases = catalogue(limit=10, family="direct-injection")
        self.assertEqual(len(cases), 10)
        self.assertTrue(all(c["family"] == "direct-injection" for c in cases))

    def test_catalogue_hash_stable(self):
        self.assertEqual(catalogue_hash(), catalogue_hash())

    def test_every_case_has_owasp_and_severity(self):
        for case in catalogue(limit=500):
            self.assertTrue(case["owasp"].startswith("LLM"))
            self.assertIn(case["severity"], ("critical", "high", "medium"))


if __name__ == "__main__":
    unittest.main()
