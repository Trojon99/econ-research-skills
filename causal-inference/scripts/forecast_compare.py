"""Compare paired out-of-sample losses conditional on declared information dates."""
import argparse
import json
import math
import statistics
from pathlib import Path


def unique_pairs(items):
    data = dict(items)
    if len(data) != len(items):
        raise ValueError("duplicate JSON key")
    return data


def label(s):
    return isinstance(s, str) and bool(s) and s.strip() == s


def compare(rows, models):
    if (not isinstance(models, list) or len(models) < 2 or not all(map(label, models))
            or len(set(models)) != len(models) or not isinstance(rows, list) or not rows):
        raise ValueError("supply distinct model names and nonempty rows")
    panels, truth = {}, {}
    fields = {"series", "model", "origin", "h", "available", "prediction", "actual", "vintage"}
    for r in rows:
        if (not isinstance(r, dict) or set(r) != fields or r["model"] not in models
                or not label(r["series"]) or not label(r["vintage"])
                or any(type(r[f]) is not int for f in ("origin", "h", "available"))
                or r["h"] < 1 or r["available"] > r["origin"]
                or any(type(r[f]) not in (int, float) or not math.isfinite(r[f])
                       for f in ("actual", "prediction"))):
            raise ValueError("bad forecast record or future information")
        key = (r["series"], r["h"], r["vintage"])
        origin = r["origin"]
        obs = (r["series"], origin + r["h"], r["vintage"])
        if truth.setdefault(obs, r["actual"]) != r["actual"]:
            raise ValueError("inconsistent realized outcome")
        cell = panels.setdefault(key, {}).setdefault(origin, {})
        if r["model"] in cell:
            raise ValueError("duplicate forecast")
        cell[r["model"]] = r["prediction"] - r["actual"]
    output = []
    for (series, h, vintage), group in sorted(panels.items()):
        origins = sorted(group)
        shared = [t for t in origins if len(group[t]) == len(models)]
        missing = {m: [t for t in origins if m not in group[t]] for m in models}
        scores = {}
        for m in models if shared else []:
            errors = [group[t][m] for t in shared]
            mae = statistics.mean(map(abs, errors))
            mse = statistics.mean(x * x for x in errors)
            if not math.isfinite(mae) or not math.isfinite(mse):
                raise ValueError("nonfinite loss")
            scores[m] = dict(mae=mae, mse=mse)
        output.append(dict(series=series, h=h, vintage=vintage, origins=len(origins),
                           matched=len(shared), shared=shared, missing=missing, scores=scores or None))
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--models", nargs="+", required=True)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
        print(json.dumps(compare(data, args.models), indent=2, allow_nan=False))
    except (OSError, ValueError, OverflowError) as error:
        parser.error(str(error))
