"""Flag exact linear disclosure without collecting values. Never clears a release."""
import argparse
import json
from fractions import Fraction
from pathlib import Path


def unique_pairs(items):
    data = dict(items)
    if len(data) != len(items):
        raise ValueError("duplicate JSON key")
    return data


def screen(hidden, equations):
    if (not isinstance(hidden, list) or not 1 <= len(hidden) <= 80
            or not all(isinstance(k, str) and k.strip() == k and k for k in hidden)
            or len(set(hidden)) != len(hidden)
            or not isinstance(equations, list) or not 1 <= len(equations) <= 160):
        raise ValueError("supply 1-80 distinct hidden IDs and 1-160 equations")
    matrix = []
    for eq in equations:
        if (not isinstance(eq, dict) or not eq or not set(eq) <= set(hidden)
                or not all(type(v) is int and 0 < abs(v) <= 10000 for v in eq.values())):
            raise ValueError("use only known IDs and bounded nonzero integer coefficients")
        matrix.append([Fraction(eq.get(k, 0)) for k in hidden])
    # A hidden coordinate is identified iff its unit vector is in the row space.
    pivot = 0
    for j in range(len(hidden)):
        i = next((i for i in range(pivot, len(matrix)) if matrix[i][j]), None)
        if i is None:
            continue
        matrix[pivot], matrix[i] = matrix[i], matrix[pivot]
        row = matrix[pivot]
        basis = [x / row[j] for x in row]
        matrix[pivot] = basis
        for i, row in enumerate(matrix):
            if i != pivot and row[j]:
                matrix[i] = [x - row[j] * y for x, y in zip(row, basis)]
        pivot += 1
    flagged = [k for j, k in enumerate(hidden)
               if any(row[j] and sum(map(bool, row)) == 1 for row in matrix)]
    return dict(flagged=flagged, clearance=False,
                scope="Exact equalities only. Review bounds, rounding, linkage and provider rules.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.map.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
        if not isinstance(data, dict) or set(data) != {"hidden", "equations"}:
            raise ValueError("expected hidden and equations only")
        result = screen(**data)
        print(json.dumps(result, indent=2))
        if result["flagged"]:
            raise SystemExit(1)
    except (OSError, ValueError) as error:
        parser.error(str(error))
