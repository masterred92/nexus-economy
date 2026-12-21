import unittest
from exchange import Board, Offer, Quest
from research import as_of, vintage, report, read


class ResearchTests(unittest.TestCase):
    def test_as_of(self):
        self.assertIsNone(as_of("2020-03-14"))
        self.assertEqual(as_of("2020-04-14")["observation"], "2020-01-01")
        self.assertEqual(as_of("2020-04-15")["orders"], "497428")

    def test_vintage(self):
        fixture = "observation_date,AMTMNO_20200701\n2020-04-01,384306\n"
        self.assertEqual(vintage(fixture)[2], 384306)
        with self.assertRaises(ValueError):
            vintage(fixture + "2020-08-01,7")

    def test_report(self):
        self.assertEqual(len(read("monthly.csv")), 132)
        self.assertEqual(report()["shipment_benchmark"]["months"], 72)


class BoardTests(unittest.TestCase):
    def setUp(self):
        self.b = Board()
        self.b.post("a", "root", Quest("a", "lab", 1, 10))
        self.b.post("a", "one", Quest("a", "cpu", 2, 5, "root"))
        self.b.offer("b", "o", Offer("b", "cpu", 3, "benchmark"))

    def test_cycle(self):
        with self.assertRaises(ValueError):
            self.b.post("a", "loop", Quest("a", "cpu", 1, 1, "loop"))
        with self.assertRaises(ValueError):
            self.b.post("a", "root", Quest("a", "cpu", 1, 1, "one"))

    def test_budget(self):
        with self.assertRaises(ValueError):
            self.b.post("a", "two", Quest("a", "cpu", 2, 6, "root"))

    def test_awards(self):
        with self.assertRaises(ValueError):
            self.b.award("b", "one", "o")
        self.b.award("a", "one", "o")
        with self.assertRaises(ValueError):
            self.b.award("a", "one", "o")
        self.b.post("a", "two", Quest("a", "cpu", 2, 5, "root"))
        with self.assertRaises(ValueError):
            self.b.award("a", "two", "o")
        self.assertEqual(self.b.awards, {"one": "o"})
        self.assertEqual(len(self.b.events), 5)


class DistributionTests(unittest.TestCase):
    def test_parity(self):
        from distribution import breakdown
        for row in breakdown(0):
            self.assertEqual(row[2], row[6])

    def test_trace(self):
        from nexus import run
        for policy in ("traditional", "nexus"):
            trace = {}
            result = run(mode=policy, trace=trace)
            self.assertEqual(result, run(mode=policy))
            self.assertEqual(sum(v[1] for v in trace.values()),
                             result["fulfilled"] * 2 + result["ending_inventory"])
