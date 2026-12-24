"""Check locations in synthetic plain text, not just repeated number strings."""
import errno
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "econ-project-workflow" / "scripts"
sys.path.insert(0, str(SCRIPTS))


class ClaimCheck(unittest.TestCase):
    def setUp(self):
        self.assertTrue((SCRIPTS / "claim_check.py").exists(), "claim checker missing")
        import claim_check
        self.c = claim_check
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        self.file = self.root / "rows.json"
        self.src = {"return": dict(sample="keys-A", target="annual return", unit="pp",
                                   inference="district", version="v1", values={"b": "-2.315", "lo": "-3.8"})}
        self.use = dict(file="paper.md", row="return", field="b", digits=2,
                        prefix="Main: ", suffix=" pp.")
        self.uses = {"abstract": self.use, "talk": dict(self.use, file="slides.tex")}
        self.save()
        for use in self.uses.values():
            (self.root / use["file"]).write_text("Main: -2.32 pp. Other: -2.32 pp.")

    def save(self):
        self.file.write_text(json.dumps(self.src))

    def freeze(self):
        return self.c.freeze(self.file, self.uses)

    def test_sign_and_wrong_location(self):
        book = self.freeze()
        self.assertEqual(self.c.check(self.file, book), {})
        (self.root / "paper.md").write_text("Main: 2.32 pp. Other: -2.32 pp.")
        self.assertEqual(set(self.c.check(self.file, book)), {"abstract"})

    def assert_duplicate_location(self, use):
        book = self.freeze()
        # Combine independently valid entries so even the duplicate's pin matches.
        extra = self.c.freeze(self.file, {"copy": use})
        combined = {k: {**book[k], **extra[k]} for k in ("uses", "pins")}
        with self.subTest(operation="freeze"), self.assertRaisesRegex(ValueError, "duplicate"):
            self.c.freeze(self.file, combined["uses"])
        with self.subTest(operation="check"), self.assertRaisesRegex(ValueError, "duplicate"):
            self.c.check(self.file, combined)

    def make_link(self, create, *args):
        try:
            create(*args)
        except NotImplementedError as exc:
            self.skipTest(str(exc))
        except OSError as exc:
            unsupported = {"EPERM", "EACCES", "ENOSYS", "ENOTSUP", "EOPNOTSUPP"}
            if (errno.errorcode.get(exc.errno) in unsupported
                    or getattr(exc, "winerror", None) in {1, 50, 1314}):
                self.skipTest(str(exc))
            raise

    def test_duplicate_location_across_ids(self):
        self.assert_duplicate_location(self.use)

    def test_duplicate_location_via_symlink(self):
        self.make_link((self.root / "alias.md").symlink_to, "paper.md")
        self.assert_duplicate_location(dict(self.use, file="alias.md", suffix=" pp"))

    def test_location_via_hard_link(self):
        self.make_link(os.link, self.root / "paper.md", self.root / "link.md")
        self.assert_duplicate_location(dict(self.use, file="link.md"))
        self.uses["other"] = dict(self.use, file="link.md", prefix="Other: ")
        self.assertEqual(self.c.check(self.file, self.freeze()), {})

    def test_case_alias_or_distinct_file(self):
        upper = self.root / "PAPER.md"
        use = dict(self.use, file=upper.name)
        if upper.exists():
            self.assert_duplicate_location(use)
        else:
            upper.write_text((self.root / "paper.md").read_text())
            self.uses["other"] = use
            self.assertEqual(self.c.check(self.file, self.freeze()), {})

    def test_distinct_prefixes_in_one_file(self):
        self.uses["other"] = dict(self.use, prefix="Other: ")
        self.assertEqual(self.c.check(self.file, self.freeze()), {})

    def test_overlapping_prefixes_are_ambiguous(self):
        paper = self.root / "paper.md"
        self.uses["abstract"] = dict(self.use, prefix="--")
        paper.write_text("---2.32 pp.")  # The marker occurs at offsets 0 and 1.
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.freeze()

    def test_overlapping_prefix_added_after_freeze(self):
        paper = self.root / "paper.md"
        self.uses["abstract"] = dict(self.use, prefix="aba")
        paper.write_text("aba-2.32 pp.")
        book = self.freeze()
        self.assertEqual(self.c.check(self.file, book), {})
        paper.write_text("ababa-2.32 pp.")
        self.assertEqual(set(self.c.check(self.file, book)), {"abstract"})

    def test_changed_sample_same_number(self):
        book = self.freeze()
        self.src["return"]["sample"] = "keys-B"
        self.save()
        failures = self.c.check(self.file, book)
        self.assertEqual(set(failures), set(self.uses))
        self.assertIn("source", failures["talk"])

    def test_changed_interval_or_version_even_if_b_unchanged(self):
        book = self.freeze()
        self.src["return"]["values"]["lo"] = "-3.9"
        self.save()
        self.assertEqual(len(self.c.check(self.file, book)), 2)

    def test_malformed_pin_is_an_input_error(self):
        book = self.freeze()
        for pin in (None, False, 0, [], {}, "", "a" * 63, "a" * 65, "A" * 64,
                    "g" * 64, "\u0660" * 64, "0" * 64 + "\n"):
            book["pins"]["talk"] = pin
            with self.subTest(pin=pin), self.assertRaisesRegex(ValueError, "pin"):
                self.c.check(self.file, book)

    def test_changed_valid_pin_is_a_source_finding(self):
        book = self.freeze()
        self.assertEqual(self.c.check(self.file, book), {})
        pin = book["pins"]["talk"]
        book["pins"]["talk"] = ("0" if pin[0] != "0" else "a") + pin[1:]
        self.assertEqual(self.c.check(self.file, book), {"talk": ["source"]})

    def test_missing_and_ambiguous(self):
        book = self.freeze()
        (self.root / "paper.md").write_text("Main: -2.32 pp.\nMain: -2.32 pp.")
        (self.root / "slides.tex").unlink()
        self.assertEqual(len(self.c.check(self.file, book)), 2)
        with self.assertRaises(ValueError):
            self.freeze()

    def assert_rejected_path(self, filename):
        use = dict(self.use, file=filename)
        uses = {"entry": use}
        book = dict(uses=uses, pins={"entry": self.c.digest([self.src["return"], use])})
        for operation, data in ((self.c.freeze, uses), (self.c.check, book)):
            with self.subTest(file=filename, operation=operation.__name__):
                with self.assertRaisesRegex(ValueError, "results directory"):
                    operation(self.file, data)

    def test_reject_nonlocal_paths_before_resolving_target(self):
        rows = self.file.resolve()

        def guard(path, *args, **kwargs):
            self.assertEqual(path, self.file, "only the trusted rows path may be resolved")
            return rows

        with patch.object(Path, "resolve", guard):
            for filename in (str(self.root / "paper.md"), r"\rooted.md", r"C:\paper.md",
                             r"C:paper.md", r"\\synthetic\share\paper.md", "../outside.md",
                             "sub/../paper.md", r"sub\..\paper.md"):
                self.assert_rejected_path(filename)

    def test_require_visible_regular_text_file(self):
        (self.root / "folder.md").mkdir()
        for filename in (".hidden.md", "paper.bin", "folder.md"):
            self.assert_rejected_path(filename)

    def test_resolved_target_must_stay_visible_and_under_root(self):
        with tempfile.TemporaryDirectory() as outside:
            for alias, target in (("outside.md", Path(outside) / "paper.md"),
                                  ("inside.md", self.root / ".hidden.md")):
                target.write_text("Main: -2.32 pp.")
                self.make_link((self.root / alias).symlink_to, target)
                self.assert_rejected_path(alias)

    def test_empty_bad_or_escaping_use(self):
        for changes in [dict(file="../outside"), dict(digits=True), dict(digits=-1),
                        dict(row="missing"), dict(prefix=""), dict(field="wrong")]:
            with self.assertRaises(ValueError):
                self.c.freeze(self.file, {"entry": dict(self.use, **changes)})
        with self.assertRaises(ValueError):
            self.c.freeze(self.file, {})
