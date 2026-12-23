"""Screen release equations using cell labels, never private cell values."""
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "econ-project-workflow" / "scripts"
sys.path.insert(0, str(SCRIPTS))


class Disclosure(unittest.TestCase):
    def setUp(self):
        self.assertTrue((SCRIPTS / "disclosure_check.py").exists(), "disclosure screen missing")
        import disclosure_check
        self.screen = disclosure_check.screen

    def test_complementary_and_combined_tables(self):
        hidden = ["a", "b", "c"]
        eq = [{"a": 1, "b": 1}, {"b": 1, "c": 1}]
        self.assertEqual(self.screen(hidden, eq)["flagged"], [])
        self.assertEqual(self.screen(hidden, eq + [{"a": 1, "c": 1}])["flagged"], hidden)
        self.assertEqual(self.screen(hidden, [{"a": 1}])["flagged"], ["a"])

    def test_partial_constraints(self):
        r = self.screen(["x", "y", "z"], [{"x": 1, "y": 1}, {"x": 1, "y": 1, "z": -1}])
        self.assertEqual(r["flagged"], ["z"])
        self.assertFalse(r["clearance"])

    def test_value_free_and_bounded(self):
        for eq in [[], [{"z": 1}], [{"x": 0}], [{"x": 1.25}], [{"x": True}], [{"x": 1}] * 2000]:
            with self.assertRaises(ValueError):
                self.screen(["x"], eq)
