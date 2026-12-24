"""Bounded exploratory grids. Only an explicitly supplied Python adapter can fit."""
import argparse
import hashlib
import itertools
import json
import math
import os
import stat
import statistics
from fractions import Fraction
from pathlib import Path

AXES = ("target", "sample", "model", "inference")


class RecoverableFitError(Exception):
    """An expected failure confined to a single specification."""


def text(x):
    return isinstance(x, str) and bool(x.strip()) and x == x.strip()


def encode(x):
    return json.dumps(x, allow_nan=False, sort_keys=True, separators=(",", ":"))


def expand(plan, limit=10000):
    if not isinstance(plan, dict) or set(plan) != set(AXES) | {"version", "exclude"} or not text(plan["version"]):
        raise ValueError("specify version, four axes and exclude")
    for axis in AXES:
        values = plan[axis]
        if (not isinstance(values, list) or not values or not all(map(text, values))
                or len(set(values)) != len(values)):
            raise ValueError("invalid or duplicate labels: " + axis)
    if math.prod(len(plan[a]) for a in AXES) > limit:
        raise ValueError("review the grid size before increasing limit")
    if not isinstance(plan["exclude"], list):
        raise ValueError("exclude must be a list")
    for rule in plan["exclude"]:
        if (not isinstance(rule, dict) or set(rule) != {"when", "why"}
                or not isinstance(rule["when"], dict) or not rule["when"]
                or not text(rule["why"]) or any(k not in AXES or v not in plan[k]
                                              for k, v in rule["when"].items())):
            raise ValueError("unmatched or unexplained exclusion")
    stamp = hashlib.sha256(encode(plan).encode()).hexdigest()
    specs = []
    for i, values in enumerate(itertools.product(*(plan[a] for a in AXES)), 1):
        spec = dict(zip(AXES, values))
        reasons = [r["why"] for r in plan["exclude"]
                   if all(spec[k] == v for k, v in r["when"].items())]
        specs.append(dict(spec, version=plan["version"], plan=stamp, index=i, excluded=reasons))
    return specs


def summarize(specs, rows):
    counts = dict(pending=len(specs) - len(rows), excluded=0, ok=0, failed=0)
    fits = {s["target"]: {} for s in specs}
    for row in rows:
        counts[row["status"]] += 1
        if row["status"] == "ok":
            r = row["result"]
            fits[row["spec"]["target"]][r["fit"], r["keys"]] = r["estimate"]
    groups = {}
    for target, values in fits.items():
        xs = list(values.values())
        groups[target] = dict(fits=len(xs), median=float(statistics.median(map(Fraction, xs))) if xs else None,
                              low=min(xs, default=None), high=max(xs, default=None))
    return dict(counts=counts, targets=groups)


def unique_pairs(items):
    data = dict(items)
    if len(data) != len(items):
        raise ValueError("duplicate JSON key")
    return data


def check_row(row, expected, seen):
    if not isinstance(row, dict) or row.get("spec") != expected:
        raise ValueError("plan, sequence or version mismatch; keep a separate ledger")
    status = row.get("status")
    fields = {"spec", "status"}
    if expected["excluded"]:
        if status != "excluded":
            raise ValueError("excluded job was run")
    elif status == "ok":
        fields.add("result")
        r = row.get("result")
        if not isinstance(r, dict) or set(r) != {"estimate", "se", "n", "fit", "keys"}:
            raise ValueError("wrong result schema")
        if not (text(r["fit"]) and text(r["keys"]) and type(r["n"]) is int and r["n"] > 0
                and all(type(r[k]) in (int, float) and math.isfinite(r[k])
                        for k in ("estimate", "se")) and r["se"] >= 0):
            raise ValueError("invalid fit, keys, n, estimate or se")
        key = (expected["target"], r["fit"], r["keys"])
        value = (r["n"], r["estimate"])
        if seen.setdefault(key, value) != value:
            raise ValueError("inconsistent fit identity: check rows, weights, model and seeds")
    elif status == "failed" and text(row.get("error")):
        fields.add("error")
    else:
        raise ValueError("invalid status")
    if set(row) != fields:
        raise ValueError("unexpected ledger fields")


def load_log(path, specs):
    seen, rows = {}, []
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return rows, seen
    if stat.S_ISLNK(mode):
        raise ValueError("ledger must not be a symlink")
    if not stat.S_ISREG(mode):
        raise ValueError("ledger must be a regular file")
    with path.open(encoding="utf-8") as source:
        for i, line in enumerate(source):
            if not line.endswith("\n") or i >= len(specs):
                raise ValueError("truncated or extra row; preserve log and inspect")
            row = json.loads(line, object_pairs_hook=unique_pairs)
            check_row(row, specs[i], seen)
            rows.append(row)
    return rows, seen


def inspect_log(plan, ledger, limit=10000):
    specs = expand(plan, limit)
    rows, _ = load_log(Path(ledger), specs)
    return summarize(specs, rows)


def _ledger_opener(name, flags):
    if flags & os.O_EXCL:
        return os.open(name, flags, 0o600)
    return os.open(name, flags & ~os.O_CREAT)  # Never create on append.


def run(plan, fit, ledger, limit=10000):
    """Resume a validated prefix; do not retry failed fits silently.

    Requires a private directory, one writer and no concurrent modification.
    """
    if not callable(fit):
        raise TypeError("fit must be callable")
    specs = expand(plan, limit)
    path = Path(ledger)
    rows, seen = load_log(path, specs)
    with open(path, "a" if path.exists() else "x", encoding="utf-8", opener=_ledger_opener) as output:
        for spec in specs[len(rows):]:
            row = dict(spec=spec, status="excluded")
            if not spec["excluded"]:
                try:
                    result = fit(dict(spec, excluded=[]))
                except (RecoverableFitError, ArithmeticError) as error:
                    row.update(status="failed", error=type(error).__name__)
                else:
                    if not isinstance(result, dict):
                        raise ValueError("adapter must return a result object")
                    row.update(status="ok", result=dict(result))
            check_row(row, spec, seen)
            output.write(encode(row) + "\n")
            output.flush()
            rows.append(row)
    return summarize(specs, rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--inspect", type=Path, help="read a completed or partial checkpoint")
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
        if args.inspect is None:
            output = expand(plan)
        else:
            if not args.inspect.is_file():
                raise ValueError("no checkpoint")
            output = inspect_log(plan, args.inspect)
        print(encode(output))
    except (OSError, TypeError, ValueError, OverflowError) as error:
        parser.error(str(error))
