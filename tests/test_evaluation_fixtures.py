"""Check the public case inventory and routes, never score assistant responses."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVALUATIONS = ROOT / "evaluations"


class EvaluationFixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = EVALUATIONS / "learning-workflow-cases.json"
        cls.cases = json.loads(source.read_text(encoding="utf-8"))["cases"]

    def test_ids_rubrics_and_routes(self):
        self.assertIsInstance(self.cases, list)
        self.assertTrue(self.cases)
        seen = set()
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertRegex(case["id"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertNotIn(case["id"], seen)
                seen.add(case["id"])
                self.assertTrue(case["prompt"].strip())
                for key in ("expected", "failures", "routes"):
                    self.assertIsInstance(case[key], list)
                    self.assertTrue(case[key])
                    self.assertTrue(all(isinstance(s, str) and s.strip() for s in case[key]))
                for route in case["routes"]:
                    self.assertNotRegex(route, r"[:\\]", "use repository-relative slash paths")
                    path = Path(route)
                    self.assertFalse(path.is_absolute() or ".." in path.parts, route)
                    target = (ROOT / path).resolve()
                    self.assertIn(ROOT, target.parents, route)
                    self.assertTrue(target.is_file(), route)

    def test_documented_pairs_and_controlled_prompts(self):
        prompts = {case["id"]: case["prompt"] for case in self.cases}
        pairs = {key[:-2] for key in prompts if key.endswith(("-a", "-b"))}
        guide = (EVALUATIONS / "README.md").read_text(encoding="utf-8")
        table = guide.split("## Paired checks", 1)[1].split("\n## ", 1)[0]
        documented = {name for line in table.splitlines() if line.startswith("|")
                      for name in re.findall(r"`([a-z0-9-]+)`", line.split("|")[2])}
        self.assertTrue(pairs)
        self.assertEqual(pairs, documented)
        for pair in sorted(pairs):
            with self.subTest(pair=pair):
                self.assertIn(pair + "-a", prompts)
                self.assertIn(pair + "-b", prompts)
                a, b = (prompts[pair + suffix].split(" | ") for suffix in ("-a", "-b"))
                self.assertNotEqual(a, b)
                if len(a) > 1 or len(b) > 1:
                    self.assertEqual((len(a), len(b)), (3, 3))
                    self.assertTrue(all(part.strip() for part in a + b))
                    self.assertEqual((a[0], a[2]), (b[0], b[2]))
                    self.assertNotEqual(a[1], b[1])
