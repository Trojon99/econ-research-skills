"""Pseudo-real-time mechanics on artificial scores, no forecast performance claim."""
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "causal-inference" / "scripts"
sys.path.insert(0, str(SCRIPTS))


class Forecast(unittest.TestCase):
    def setUp(self):
        self.assertTrue((SCRIPTS / "forecast_compare.py").exists(), "forecast checker missing")
        import forecast_compare
        self.compare = forecast_compare.compare
        self.rows = [dict(model=m, series="Y", origin=t, h=1, available=t,
                          prediction=v, actual=2, vintage="first")
                     for m, t, v in [("A", 1, 2), ("A", 2, 5), ("B", 2, 3)]]

    def test_matched_and_failures(self):
        a = self.compare(self.rows, ["A", "B"])[0]
        self.assertEqual((a["origins"], a["matched"]), (2, 1))
        self.assertEqual(a["scores"]["A"]["mae"], 3)
        self.assertEqual(a["scores"]["B"]["mse"], 1)
        self.assertEqual(a["missing"], {"A": [], "B": [1]})

    def test_horizon_and_vintage(self):
        result = self.compare(self.rows + [dict(self.rows[0], h=2),
                                         dict(self.rows[0], vintage="final")], ["A", "B"])
        self.assertEqual(len(result), 3)
        self.assertEqual(sum(x["matched"] for x in result), 1)
        self.assertEqual(sum(x["scores"] is None for x in result), 2)

    def test_same_realization_across_origins_and_horizons(self):
        early = dict(self.rows[0], h=2)
        late = dict(self.rows[2], actual=9)
        # Both refer to period 3 of the same series and vintage.
        with self.assertRaisesRegex(ValueError, "inconsistent realized outcome"):
            self.compare([early, late], ["A", "B"])
        for change in (dict(actual=2), dict(vintage="final"), dict(series="Z"), dict(origin=3)):
            with self.subTest(change=change):
                panels = self.compare([early, dict(late, **change)], ["A", "B"])
                self.assertEqual(len(panels), 2)
                self.assertTrue(all(panel["matched"] == 0 for panel in panels))

    def test_leak_duplicates_and_truth(self):
        for change in [dict(available=3), dict(actual=9), dict(h=0), dict(prediction=float("nan"))]:
            with self.assertRaises(ValueError):
                self.compare(self.rows[:2] + [dict(self.rows[2], **change)], ["A", "B"])
        with self.assertRaises(ValueError):
            self.compare(self.rows * 2, ["A", "B"])
