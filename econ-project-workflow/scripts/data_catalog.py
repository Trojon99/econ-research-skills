"""Profile a local UTF-8 CSV as strings. Counts are for internal use only."""
import argparse
import csv
import json
from pathlib import Path


def profile(path, keys, codes):
    if not keys or len(set(keys)) != len(keys) or not isinstance(codes, dict):
        raise ValueError("supply distinct key fields and a per-field code map")
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        fields = next(reader, [])
        if (not fields or len(set(fields)) != len(fields)
                or any(not x.strip() or x.strip() != x for x in fields)
                or not (set(keys) | set(codes)) <= set(fields)):
            raise ValueError("bad header, key or code-map column")
        for mapping in codes.values():
            if (not isinstance(mapping, dict) or any(not isinstance(k, str) or not k.strip()
                    or not isinstance(v, str) or not v.strip() for k, v in mapping.items())):
                raise ValueError("use nonblank strings for codes and labels")
        columns = {x: dict(blank=0, coded={}, observed=0) for x in fields}
        seen = set()
        rows = missing = extra = 0
        for row in reader:
            if len(row) != len(fields):
                raise ValueError("ragged record at line " + str(reader.line_num))
            rows += 1
            valid = {}
            for field, value in zip(fields, row):
                c = columns[field]
                if not value.strip():
                    c["blank"] += 1
                elif value in codes.get(field, {}):
                    label = codes[field][value]
                    c["coded"][label] = c["coded"].get(label, 0) + 1
                else:
                    c["observed"] += 1
                    valid[field] = value
            if not all(k in valid for k in keys):
                missing += 1
                continue
            key = tuple(valid[k] for k in keys)
            extra += int(key in seen)
            seen.add(key)
    if not rows:
        raise ValueError("no observations")
    return dict(rows=rows, keys=keys, missing_keys=missing, extra_key_rows=extra,
                key_ok=not (missing or extra), columns=columns)


def pairs(entries):
    obj = dict(entries)
    if len(entries) != len(obj):
        raise ValueError("duplicate code or field")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--keys", nargs="+", required=True)
    parser.add_argument("--codes", type=Path)
    args = parser.parse_args()
    try:
        codes = (json.loads(args.codes.read_text(encoding="utf-8"), object_pairs_hook=pairs)
                 if args.codes else {})
        result = profile(args.data, args.keys, codes)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        if not result["key_ok"]:
            raise SystemExit(1)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
