"""Synthetic checks for checkpoint and fit identities; no research estimates."""
import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "econ-project-workflow" / "scripts"
sys.path.insert(0, str(SCRIPTS))


class Exploration(unittest.TestCase):
    def setUp(self):
        self.assertTrue((SCRIPTS / "spec_grid.py").is_file(), "grid utility missing")
        import spec_grid
        self.g = spec_grid
        self.plan = dict(version="d1-code1-seed1", target=["stock"], sample=["base"],
                         model=["L", "M", "H"], inference=["a", "b", "c"],
                         exclude=[dict(when={"model": m, "inference": i}, why="unavailable")
                                  for m in ("M", "H") for i in ("b", "c")])
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.log = Path(tmp.name) / "runs.jsonl"

    @staticmethod
    def fit(row):
        return dict(estimate={"L": -1, "M": 0, "H": 1}[row["model"]], se=0.1,
                    n=30, keys="same actual keys", fit=row["model"])

    def test_asymmetric_inference_does_not_vote(self):
        s = self.g.run(self.plan, self.fit, self.log)
        self.assertEqual(s["counts"], {"excluded": 4, "ok": 5, "failed": 0, "pending": 0})
        a = s["targets"]["stock"]
        self.assertEqual((a["fits"], a["median"]), (3, 0))
        self.assertEqual(len(self.log.read_text().splitlines()), 9)

    def test_noncallable_rejected_before_opening_ledger(self):
        with self.assertRaisesRegex(TypeError, "callable"):
            self.g.run(self.plan, None, self.log)
        self.assertFalse(self.log.exists())
        self.log.write_text("torn ledger")
        with self.assertRaisesRegex(TypeError, "callable"):
            self.g.run(self.plan, None, self.log)
        self.assertEqual(self.log.read_text(), "torn ledger")

    def assert_rejected_before_open(self):
        for operation, args in ((self.g.inspect_log, (self.plan, self.log)),
                                (self.g.run, (self.plan, self.fail, self.log))):
            with self.subTest(operation=operation.__name__):
                with patch.object(Path, "open", side_effect=AssertionError("opened ledger")), \
                        patch("builtins.open", side_effect=AssertionError("opened ledger")):
                    with self.assertRaisesRegex(ValueError, "regular file|symlink"):
                        operation(*args)

    def test_directory_rejected_before_open(self):
        self.log.mkdir()
        self.assert_rejected_before_open()

    def test_fifo_rejected_before_open(self):
        self.log.touch()  # Simulate FIFO metadata; never open a real pipe.
        with patch.object(Path, "lstat") as info:
            info.return_value.st_mode = stat.S_IFIFO
            self.assert_rejected_before_open()

    @unittest.skipUnless(os.name == "posix", "requires symlink support")
    def test_dangling_and_live_symlinks_rejected_before_open(self):
        target = self.log.with_suffix(".target")
        self.log.symlink_to(target)
        self.assert_rejected_before_open()
        self.assertFalse(target.exists())
        target.touch()
        self.assert_rejected_before_open()

    def test_new_ledger_created_exclusively_with_private_mode(self):
        # Check creation itself, even if the inherited umask is restrictive.
        with patch("os.open", wraps=os.open) as opened:
            self.g.run(self.plan, self.fit, self.log)
        opened.assert_called_once()
        _, flags, mode = opened.call_args.args
        self.assertEqual(flags & (os.O_CREAT | os.O_EXCL), os.O_CREAT | os.O_EXCL)
        self.assertEqual(mode, 0o600)
        if os.name == "posix":
            self.assertEqual(self.log.stat().st_mode & 0o077, 0)

    @unittest.skipUnless(os.name == "posix", "requires POSIX permissions")
    def test_resume_preserves_existing_permissions(self):
        self.log.touch()
        self.log.chmod(0o640)
        self.g.run(self.plan, self.fit, self.log)
        self.assertEqual(stat.S_IMODE(self.log.stat().st_mode), 0o640)

    def test_recoverable_fit_error_is_recorded_and_grid_continues(self):
        def partial(r):
            if r["index"] == 1:
                raise self.g.RecoverableFitError("no support")
            return self.fit(r)
        s = self.g.run(self.plan, partial, self.log)
        first = json.loads(self.log.read_text().splitlines()[0])
        self.assertEqual(first["error"], "RecoverableFitError")
        self.assertEqual(s["counts"], {"excluded": 4, "ok": 4, "failed": 1, "pending": 0})

    def test_unexpected_errors_leave_offending_job_pending(self):
        for error in (TypeError, RuntimeError, OSError):
            with self.subTest(error=error.__name__):
                log = self.log.with_suffix("." + error.__name__)

                def broken(r):
                    if r["index"] == 2:
                        raise error("adapter fault")
                    return self.fit(r)

                with self.assertRaisesRegex(error, "adapter fault"):
                    self.g.run(self.plan, broken, log)
                self.assertEqual(self.g.inspect_log(self.plan, log)["counts"]["pending"], 8)
                called = []
                s = self.g.run(self.plan, lambda r: called.append(r["index"]) or self.fit(r), log)
                self.assertEqual(called, [2, 3, 4, 7])
                self.assertEqual(s["counts"]["ok"], 5)

    def test_resume_and_failures(self):
        def partial(r):
            if r["index"] == 2:
                raise ArithmeticError("no support")
            if r["index"] == 3:
                raise KeyboardInterrupt
            return self.fit(r)
        with self.assertRaises(KeyboardInterrupt):
            self.g.run(self.plan, partial, self.log)
        self.assertEqual(self.g.inspect_log(self.plan, self.log)["counts"]["pending"], 7)
        called = []
        s = self.g.run(self.plan, lambda r: called.append(r["index"]) or self.fit(r), self.log)
        self.assertEqual(called, [3, 4, 7])
        self.assertEqual(s["counts"]["failed"], 1)
        self.assertIn("ArithmeticError", self.log.read_text())
        with self.assertRaises(ValueError):
            self.g.run(dict(self.plan, version="next"), self.fit, self.log)

    def test_inference_change_altering_keys_is_not_same_fit(self):
        def missing(r):
            return dict(self.fit(r), keys=r["inference"])
        self.assertEqual(self.g.run(self.plan, missing, self.log)["targets"]["stock"]["fits"], 5)

    def test_reject_conflicting_estimates_and_failed_payloads(self):
        with self.assertRaisesRegex(ValueError, "fit identity"):
            self.g.run(self.plan, lambda r: dict(self.fit(r), estimate=r["index"]), self.log)
        with self.assertRaises(ValueError):
            self.g.run(self.plan, lambda r: dict(self.fit(r), se=-1), self.log.with_suffix(".bad"))

    def test_duplicates_limits_and_unmatched_exclusions(self):
        for p in [dict(self.plan, model=["M", "M"]), dict(self.plan, exclude=[{}])]:
            with self.assertRaises(ValueError):
                self.g.expand(p)
        with self.assertRaises(ValueError):
            self.g.expand(self.plan, limit=1)

    def test_stale_log_order_and_torn_lines(self):
        self.g.run(self.plan, self.fit, self.log)
        data = self.log.read_text()
        for bad in [data + data, data.rstrip(), data.replace('"stock"', '"other"'),
                    data.replace('"status":"ok"', '"status":"excluded"')]:
            self.log.write_text(bad)
            with self.assertRaises(ValueError):
                self.g.inspect_log(self.plan, self.log)

    def test_targets_and_equal_values(self):
        p = dict(self.plan, target=["A", "B"])
        out = self.g.run(p, lambda r: dict(self.fit(r), estimate=1), self.log)
        self.assertEqual([r["fits"] for r in out["targets"].values()], [3, 3])

    def test_first_job_interrupted_then_resume(self):
        def stop(_):
            raise KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            self.g.run(self.plan, stop, self.log)
        self.assertEqual(self.g.run(self.plan, self.fit, self.log)["counts"]["ok"], 5)

    def test_malformed_callback_not_a_failed_regression(self):
        with self.assertRaises(ValueError):
            self.g.run(self.plan, lambda r: None, self.log)

    def test_extreme_values(self):
        p = dict(self.plan, model=["L", "M"], exclude=[])
        a = self.g.run(p, lambda r: dict(self.fit(r), estimate=1e308), self.log)
        self.assertEqual(a["targets"]["stock"]["median"], 1e308)
