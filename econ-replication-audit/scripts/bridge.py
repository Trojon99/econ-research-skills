"""Compare data and specification changes. Descriptive contrasts, not effects."""
import argparse
import json
import math
from pathlib import Path


def unique_pairs(items):
    data = dict(items)
    if len(data) != len(items):
        raise ValueError("duplicate JSON key")
    return data


def compare(cells):
    ids = ("D0S0", "D1S0", "D0S1", "D1S1")
    if not isinstance(cells, dict) or not set(cells) <= set(ids):
        raise ValueError("expected a subset of D0S0, D1S0, D0S1 and D1S1")
    states = {k: "missing" for k in ids}
    for k, c in cells.items():
        if not isinstance(c, dict) or set(c) != {"value", "target", "unit", "status", "source"}:
            raise ValueError("invalid cell " + k)
        if not all(isinstance(c[f], str) and c[f].strip() and c[f] == c[f].strip()
                   for f in ("target", "unit", "source", "status")):
            raise ValueError("empty or padded field in " + k)
        state = c["status"]
        if state not in ("rerun", "repaired", "quoted", "blocked", "failed"):
            raise ValueError("unrecognized status")
        v = c["value"]
        if state in ("blocked", "failed"):
            if v is not None:
                raise ValueError("blocked/failed cell must have a null value")
        elif type(v) not in (int, float) or not math.isfinite(v):
            raise ValueError("expected a finite estimate")
        states[k] = state

    def difference(a, b):
        if not all(states[k] in ("rerun", "repaired") for k in (a, b)):
            return None
        if any(cells[a][f] != cells[b][f] for f in ("unit", "target")):
            return None
        return cells[b]["value"] - cells[a]["value"]

    a, b, c, d = ids
    out = dict(data_at_S0=difference(a, b), data_at_S1=difference(c, d),
               spec_at_D0=difference(a, c), spec_at_D1=difference(b, d))
    complete = None not in out.values()
    total = difference(a, d)
    if total is not None:
        out["total"] = total
    if complete:
        out["interaction"] = out["spec_at_D1"] - out["spec_at_D0"]
    if not all(math.isfinite(v) for v in out.values() if v is not None):
        raise ValueError("nonfinite contrast")
    out.setdefault("interaction", None)
    return dict(out, complete=complete, states=states, cells=cells,
                note="Arithmetic only. Null means missing, unverified or unlike targets/units.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cells", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.cells.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
        print(json.dumps(compare(data), indent=2, allow_nan=False))
    except (ValueError, OSError, OverflowError) as error:
        parser.error(str(error))
