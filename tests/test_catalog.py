"""Tiny illustrative CSV: no private inputs or outputs."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "econ-project-workflow" / "scripts"
sys.path.insert(0, str(SCRIPTS))


class Catalog(unittest.TestCase):
    def setUp(self):
        self.assertTrue((SCRIPTS / "data_catalog.py").exists(), "catalog missing")
        import data_catalog
        self.profile = data_catalog.profile
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.file = Path(d.name) / "fixture.csv"

    def test_leading_zeros_skip_and_missing(self):
        self.file.write_text("id,t,a\n003,1,-1\n3,1,-1\n003,2,private-text\n", encoding="utf-8")
        p = self.profile(self.file, ["id", "t"], {"a": {"-1": "skip"}})
        self.assertEqual(p["columns"]["a"]["coded"], {"skip": 2})
        self.assertEqual(p["columns"]["a"]["observed"], 1)
        self.assertTrue(p["key_ok"])
        self.assertNotIn("private-text", json.dumps(p))

    def test_duplicate_and_missing_keys(self):
        self.file.write_text("a,b\nx,1\nx,1\nNA,1\n,2\n")
        p = self.profile(self.file, ["a", "b"], {"a": {"NA": "unknown"}})
        self.assertFalse(p["key_ok"])
        self.assertEqual((p["missing_keys"], p["extra_key_rows"]), (2, 1))

    def test_bad_layout(self):
        for csv in ["a,a\n1,2\n", "a,b\n1\n", "a,b\n", "a,b\n1,2,3\n"]:
            self.file.write_text(csv)
            with self.assertRaises(ValueError):
                self.profile(self.file, ["a"], {})
