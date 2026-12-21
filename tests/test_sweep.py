import unittest
from concentration import simulate
from sweep import paired


class LoadTests(unittest.TestCase):
    def test_invalid(self):
        for x in (0, 201):
            with self.assertRaises(ValueError):
                simulate(42, 4, 3, 1, load_pct=x)
        with self.assertRaises(ValueError):
            simulate(42, 4, 3, 1, True, load_pct=90)

    def test_limits(self):
        for load in (30, 93, 94, 130):
            for weight in (0, 1, 3):
                for delay in (1, 2):
                    fill, hhi, gini, share = simulate(42, 4, weight, delay, load_pct=load)
                    self.assertTrue(0 < fill <= 100 and 0 <= share <= 100)
                    self.assertTrue(2500 <= hhi <= 10000 and 0 <= gini <= 1)
                self.assertEqual(paired(42, weight, load), paired(42, weight, load))
