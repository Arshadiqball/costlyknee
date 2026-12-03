import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontierplot

class FrontierPlotTests(unittest.TestCase):
    def test_picks_cheapest_near_the_best(self):
        chosen = frontierplot.knee([
            {"model": "huge", "cost": 9, "accept_rate": 0.90},
            {"model": "mid", "cost": 3, "accept_rate": 0.88},
            {"model": "tiny", "cost": 1, "accept_rate": 0.40},
        ])
        self.assertEqual(chosen["model"], "mid")

    def test_exact_best_when_nothing_is_close(self):
        chosen = frontierplot.knee([
            {"model": "huge", "cost": 9, "accept_rate": 0.90},
            {"model": "tiny", "cost": 1, "accept_rate": 0.50},
        ])
        self.assertEqual(chosen["model"], "huge")

    def test_bad_rate_rejected(self):
        with self.assertRaises(ValueError):
            frontierplot.knee([{"model": "a", "cost": 1, "accept_rate": 1.2}])

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            frontierplot.knee([])

if __name__ == "__main__":
    unittest.main()
