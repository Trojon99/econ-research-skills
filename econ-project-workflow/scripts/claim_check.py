"""Check pinned result rows and unique, explicitly marked plain-text uses."""
import argparse
import hashlib
import json
import re
import stat
from decimal import Decimal, ROUND_HALF_UP, localcontext
from pathlib import Path, PureWindowsPath


def unique_pairs(items):
    data = dict(items)
    if len(data) != len(items):
        raise ValueError("duplicate JSON key")
    return data


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)


def digest(obj):
    raw = json.dumps(obj, sort_keys=True, allow_nan=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def label(s):
    return isinstance(s, str) and bool(s.strip())


def source_rows(path):
    rows = read(path)
    if not isinstance(rows, dict) or not rows:
        raise ValueError("supply a nonempty result object")
    for k, row in rows.items():
        if not label(k) or not isinstance(row, dict) or not all(
                label(row.get(f)) for f in ("version", "sample", "target", "unit", "inference")):
            raise ValueError("each row needs version, actual sample, target, unit and inference")
        values = row.get("values")
        if not isinstance(values, dict) or not values or not all(
                label(f) and isinstance(v, str) and re.fullmatch(r"-?[0-9]{1,50}(?:\.[0-9]{1,50})?", v)
                for f, v in values.items()):
            raise ValueError("use fixed-point decimal strings for values")
    return rows


def displayed(value, digits):
    with localcontext() as ctx:
        ctx.prec = 110
        d = Decimal(value).quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP)
        return format(abs(d) if d == 0 else d, "f")


def file_identity(target):
    try:
        info = target.stat()
    except OSError:
        # Preserve path checks and let the read report an unavailable document.
        return target
    if not stat.S_ISREG(info.st_mode):
        raise ValueError("only regular text files under the results directory")
    return (info.st_dev, info.st_ino) if info.st_ino else target


def examine(path, rows, uses, pins):
    if not isinstance(uses, dict) or not uses:
        raise ValueError("supply one or more named uses")
    root = path.resolve().parent
    findings = {}
    locations = {}
    for name, u in uses.items():
        fields = {"file", "row", "field", "prefix", "suffix", "digits"}
        if (not label(name) or not isinstance(u, dict) or set(u) != fields
                or not all(label(u[k]) for k in fields - {"digits"})
                or type(u["digits"]) is not int or not 0 <= u["digits"] <= 15):
            raise ValueError("invalid use; require exact nonempty prefix and suffix")
        rel = Path(u["file"])
        windows = PureWindowsPath(u["file"])
        # An anchor includes drive-relative and rooted paths, not just absolute ones.
        if rel.anchor or windows.anchor or ".." in rel.parts or ".." in windows.parts:
            raise ValueError("use paths relative to the results directory without '..'")
        target = (root / rel).resolve()
        if (root not in target.parents
                or target.suffix.lower() not in {".txt", ".md", ".tex", ".csv"}
                or any(part.startswith(".") for part in rel.parts + target.relative_to(root).parts)):
            raise ValueError("only non-hidden local text under the results directory")
        location = (file_identity(target), u["prefix"])
        if location in locations:
            raise ValueError(f"duplicate claim location: {locations[location]!r} and {name!r}")
        locations[location] = name
        row = rows.get(u["row"])
        issues = []
        if not row or u["field"] not in row["values"]:
            findings[name] = ["missing source or field"]
            continue
        if pins.get(name) != digest([row, u]):
            issues.append("source")
        number = displayed(row["values"][u["field"]], u["digits"])
        expected = u["prefix"] + number + u["suffix"]
        try:
            doc = target.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            issues.append("unreadable document")
        else:
            # Overlapping markers count too; str.count skips them.
            prefix = u["prefix"]
            start = doc.find(prefix)
            if start < 0 or doc.rfind(prefix) != start or not doc.startswith(expected, start):
                issues.append("missing, ambiguous or incorrect display")
        if issues:
            findings[name] = issues
    return findings


def freeze(path, uses):
    rows = source_rows(path)
    if not isinstance(uses, dict) or not all(isinstance(u, dict) and isinstance(u.get("row"), str)
                                             for u in uses.values()):
        raise ValueError("invalid use map")
    pins = {name: digest([rows.get(u["row"]), u]) for name, u in uses.items()}
    issues = examine(path, rows, uses, pins)
    if issues:
        raise ValueError("refuse baseline: " + json.dumps(issues))
    return dict(uses=uses, pins=pins)


def check(path, book):
    if (not isinstance(book, dict) or set(book) != {"uses", "pins"}
            or not all(isinstance(x, dict) for x in book.values())
            or set(book["uses"]) != set(book["pins"])):
        raise ValueError("incomplete baseline")
    if not all(isinstance(pin, str) and re.fullmatch(r"[0-9a-f]{64}", pin)
               for pin in book["pins"].values()):
        raise ValueError("each baseline pin must be a lowercase SHA-256 hex digest")
    return examine(path, source_rows(path), book["uses"], book["pins"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["freeze", "check"])
    parser.add_argument("rows", type=Path)
    parser.add_argument("uses_or_book", type=Path)
    args = parser.parse_args()
    try:
        func = freeze if args.operation == "freeze" else check
        result = func(args.rows, read(args.uses_or_book))
        print(json.dumps(result, indent=2))
        if args.operation == "check" and result:
            raise SystemExit(1)
    except (ValueError, OSError, RuntimeError) as error:
        parser.error(str(error))
