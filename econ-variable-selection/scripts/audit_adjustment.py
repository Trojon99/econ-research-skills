"""Check Pearl's classic back-door criterion in one explicit, small DAG."""
import argparse
import itertools
import json
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('duplicate JSON field')
    return result


def parse_graph(g):
    fields = {'observed', 'latent', 'required', 'optional'}
    if not isinstance(g, dict) or set(g) != fields | {'treatment', 'outcome', 'edges'}:
        raise ValueError('expected exactly treatment, outcome, observed, latent, edges, required, optional')
    for field in sorted(fields):
        values = g[field]
        if not isinstance(values, list) or not all(
                isinstance(v, str) and v and v.strip() == v and v.isprintable() for v in values):
            raise ValueError(f'{field} must be an array of nonempty, trimmed node names')
        if len(values) != len(set(values)):
            raise ValueError(f'duplicate in {field}')
    d, y = g['treatment'], g['outcome']
    observed, latent = set(g['observed']), set(g['latent'])
    if observed & latent or d not in g['observed'] or y not in g['observed'] or d == y:
        raise ValueError('need disjoint node lists and distinct observed endpoints')
    required, optional = set(g['required']), set(g['optional'])
    if required & optional or not (required | optional) <= observed - {d, y}:
        raise ValueError('controls must be disjoint observed non-endpoints')
    nodes = observed | latent
    if len(nodes) > 40 or len(optional) > 10:
        raise ValueError('size limit: 40 nodes and 10 optional controls')
    parents = {v: set() for v in nodes}
    children = {v: set() for v in nodes}
    if not isinstance(g['edges'], list):
        raise ValueError('edges must be an array')
    for edge in g['edges']:
        if not isinstance(edge, list) or len(edge) != 2 or not all(
                isinstance(v, str) and v in nodes for v in edge):
            raise ValueError('each edge must be [cause, effect] with declared nodes')
        u, v = edge
        if u in parents[v]:
            raise ValueError('duplicate edge')
        parents[v].add(u)
        children[u].add(v)
    try:
        TopologicalSorter(parents).prepare()
    except CycleError as exc:
        raise ValueError('directed cycle; check timing') from exc
    return parents, children


def closure(nodes, links):
    seen = set(nodes)
    pending = list(nodes)
    while pending:
        new = links[pending.pop()] - seen
        seen.update(new)
        pending.extend(new)
    return seen


def witness(d, y, controls, parents, children, budget):
    """Find one open simple path starting with an arrow into d."""
    activated = closure(controls, parents)
    stack = [[d, u] for u in sorted(parents[d])]
    while stack:
        if next(budget, None) is None:
            raise ValueError('path search limit exceeded; no partial results returned')
        path = stack.pop()
        prev, cur = path[-2:]
        if cur == y:
            return path
        for nxt in sorted(parents[cur] | children[cur]):
            if nxt in path:
                continue
            collider = prev in parents[cur] and nxt in parents[cur]
            blocked = cur not in activated if collider else cur in controls
            if not blocked:
                stack.append(path + [nxt])
    return None


def audit(g):
    parents, children = parse_graph(g)
    d, y = g['treatment'], g['outcome']
    descendants = closure([d], children) - {d}
    required, pool = set(g['required']), sorted(g['optional'])
    # Share a hard work bound across all subsets; never report a truncated search.
    budget = iter(range(50_000))
    checks, minima = [], []
    for size in range(len(pool) + 1):
        for extra in itertools.combinations(pool, size):
            z = required.union(extra)
            bad = sorted(z & descendants)
            path = None if bad else witness(d, y, z, parents, children, budget)
            passed = not bad and path is None
            checks.append(dict(controls=sorted(z), passes_classic=passed,
                               descendants=bad, open_path=path))
            if passed and not any(m <= z for m in minima):
                minima.append(z)
    return dict(criterion='classic_backdoor_single_total',
                minimal_given_required=[sorted(m) for m in minima],
                all_subsets_pass=all(c['passes_classic'] for c in checks), checks=checks)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graph', help='JSON file or - for standard input')
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.graph == '-' else Path(args.graph).read_text(encoding='utf-8')
        report = audit(json.loads(raw, object_pairs_hook=unique_keys))
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))
    print(json.dumps(report))
