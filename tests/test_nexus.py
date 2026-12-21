import unittest
from nexus import run, compare, load_history

class SimulatorTests(unittest.TestCase):
    def test_reproducible(self):
        self.assertEqual(compare(3, 10), compare(3, 10))
    def test_conservation(self):
        for mode in ("traditional", "nexus"):
            for seed in range(20):
                r = run(seed, mode)
                self.assertEqual(r["demand"], r["fulfilled"] + r["ending_backlog"])
                self.assertEqual(sum(x["inputs"] for x in r["rows"]),
                                 r["fulfilled"] + r["ending_inventory"])
                self.assertTrue(all(x["backlog"] >= 0 and x["inventory"] >= 0 for x in r["rows"]))
    def test_equal_access(self):
        r = compare(42, 10, switch_delay=0)
        self.assertEqual(r["traditional"], r["nexus"])
    def test_no_future_months_influence_prefix(self):
        history = load_history()
        self.assertEqual(run(history=history[:3])["rows"], run(history=history)["rows"][:3])
    def test_invalid_runs(self):
        with self.assertRaises(ValueError):
            compare(runs=0)

if __name__ == "__main__":
    unittest.main()
