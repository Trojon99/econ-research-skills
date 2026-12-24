"""The arithmetic is synthetic; missing and incomparable cells are outcomes too."""
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "econ-replication-audit" / "scripts"
sys.path.insert(0, str(SCRIPTS))


class Bridge(unittest.TestCase):
    def setUp(self):
        self.assertTrue((SCRIPTS / "bridge.py").exists(), "bridge missing")
        import bridge
        self.compare = bridge.compare
        self.cells = {k: dict(value=v, target="P12", unit="pp", status="rerun", source=k)
                      for k, v in zip(("D0S0", "D1S0", "D0S1", "D1S1"), (1, 3, 4, 9))}

    def test_both_orders(self):
        r = self.compare(self.cells)
        self.assertTrue(r["complete"])
        self.assertEqual([r[k] for k in ("data_at_S0", "data_at_S1", "spec_at_D0",
                                         "spec_at_D1", "interaction", "total")], [2, 5, 3, 6, 3, 8])

    def test_total_with_missing_intermediate(self):
        del self.cells["D1S0"]
        self.cells["D1S1"]["status"] = "repaired"
        r = self.compare(self.cells)
        self.assertEqual(r.get("total"), 8)
        self.assertEqual(r["spec_at_D0"], 3)
        self.assertIsNone(r["data_at_S0"])
        self.assertFalse(r["complete"])
        self.assertIsNone(r["interaction"])

    def test_zero_total_with_only_endpoints(self):
        self.cells["D1S1"]["value"] = 1
        r = self.compare({k: self.cells[k] for k in ("D0S0", "D1S1")})
        self.assertEqual(r.get("total"), 0)
        self.assertFalse(r["complete"])
        self.assertIsNone(r["interaction"])

    def test_nonfinite_partial_total_rejected(self):
        del self.cells["D0S1"]
        self.cells["D0S0"]["value"] = -1e308
        self.cells["D1S1"]["value"] = 1e308
        with self.assertRaisesRegex(ValueError, "nonfinite contrast"):
            self.compare(self.cells)

    def test_quote_not_replication(self):
        self.cells["D0S0"]["status"] = "quoted"
        r = self.compare(self.cells)
        self.assertFalse(r["complete"])
        self.assertIsNone(r["interaction"])
        self.assertEqual(r["spec_at_D1"], 6)
        self.assertNotIn("total", r)

    def test_one_new_target_is_extension(self):
        self.cells["D1S1"]["target"] = "conditional return"
        r = self.compare(self.cells)
        self.assertIsNone(r["spec_at_D1"])
        self.assertNotIn("total", r)

    def test_no_silent_infinite_or_wrong_axis(self):
        for bad in (float("inf"), float("nan"), True, "5"):
            self.cells["D1S1"]["value"] = bad
            with self.assertRaises(ValueError):
                self.compare(self.cells)
        with self.assertRaises(ValueError):
            self.compare({"D9": {}})
