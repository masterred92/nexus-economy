import unittest
from concentration import limits, simulate
from payment_delay import run


class ConcentrationTests(unittest.TestCase):
    def test_equal_budget(self):
        caps = [67, 83, 101, 129]
        for weight in (1, 3):
            self.assertEqual(sum(limits(caps, weight)), 50 * sum(caps))

    def test_baseline(self):
        for seed in range(42, 342):
            for delay in (1, 2):
                fill, hhi, *_ = simulate(seed, 9, 0, delay)
                old = run(seed, delay, 0, 0)
                self.assertAlmostEqual(fill, 100 * old[0])
                self.assertAlmostEqual(hhi, 10000 * old[1])
