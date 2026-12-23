"""Exercise the bundled classic back-door check on synthetic DAGs only."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name('audit_adjustment.py')


def graph(observed, edges, optional=(), required=(), latent=()):
    return dict(treatment='D', outcome='Y', observed=['D', 'Y', *observed],
                latent=list(latent), edges=edges, required=list(required), optional=list(optional))


class AdjustmentAudit(unittest.TestCase):
    def run_case(self, data, valid=True):
        self.assertTrue(SCRIPT.is_file(), 'missing adjustment checker')
        raw = data if isinstance(data, str) else json.dumps(data)
        run = subprocess.run([sys.executable, '-B', str(SCRIPT), '-'], input=raw,
                             capture_output=True, text=True, timeout=10)
        if not valid:
            self.assertEqual(run.returncode, 2, run.stdout)
            self.assertFalse(run.stdout)
            self.assertNotIn('Traceback', run.stderr)
            return run.stderr
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_fork_and_descendant(self):
        data = graph('CM', [list(x) for x in ('CD', 'CY', 'DM', 'MY')], optional='MC')
        result = self.run_case(data)
        self.assertEqual(result['minimal_given_required'], [['C']])
        rows = {tuple(r['controls']): r for r in result['checks']}
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[()]['open_path'], ['D', 'C', 'Y'])
        self.assertTrue(rows['C',]['passes_classic'])
        self.assertFalse(rows['C', 'M']['passes_classic'])
        self.assertEqual(rows['C', 'M']['descendants'], ['M'])
        self.assertFalse(result['all_subsets_pass'])

    def test_joint_activation(self):
        edges = [list(x) for x in ('UD', 'UA', 'VA', 'VB', 'WB', 'WY')]
        data = graph('AB', edges, optional='AB', latent='UVW')
        result = self.run_case(data)
        self.assertEqual(result['minimal_given_required'], [[]])
        self.assertEqual([r['passes_classic'] for r in result['checks']],
                         [True, True, True, False])
        self.assertEqual(result['checks'][-1]['open_path'], list('DUAVBWY'))

    def test_latent_fork_no_measured_set(self):
        data = graph('P', [['U', 'D'], ['U', 'Y'], ['U', 'P']], optional='P', latent='U')
        self.assertEqual(self.run_case(data)['minimal_given_required'], [])

    def test_collider_child_and_another_blocker(self):
        edges = [list(x) for x in ('UD', 'UK', 'VK', 'VY', 'KX')]
        data = graph('UX', edges, optional='U', required='X', latent='KV')
        self.assertEqual(self.run_case(data)['minimal_given_required'], [['U', 'X']])

    def test_inclusion_minimal_not_minimum_size(self):
        edges = [list(x) for x in ('AD', 'AB', 'AC', 'BY', 'CY')]
        data = graph('ABC', edges, optional='ABC')
        self.assertEqual(self.run_case(data)['minimal_given_required'], [['A'], ['B', 'C']])

    def test_no_parents_all_subsets_pass(self):
        data = graph('P', [['D', 'Y'], ['P', 'Y']], optional='P')
        self.assertTrue(self.run_case(data)['all_subsets_pass'])

    def test_malformed_or_unsupported_input_is_not_a_verdict(self):
        base = graph('A', [['A', 'D']], optional='A', latent='U')
        bad = [dict(base, **change) for change in (
            {'edges': [['A', 'D'], ['D', 'A']]}, {'edges': [['Y', 'Y']]},
            {'edges': [['Q', 'Y']]}, {'edges': ['AD']}, {'edges': [['D', 'Y']] * 2},
            {'required': ['Y']}, {'required': ['A']}, {'optional': ['U']},
            {'latent': ['A']}, {'optional': ['A', 'A']}, {'outcome': 'D'},
            {'observed': ['D', 'A']}, {'treatment': ['D']}, {'optional': 'A'},
            {'required': [' ']}, {'selected': ['S']}, {'edges': None})]
        bad.extend([None, {}, 'not json', '{"edges": [], ' + json.dumps(base)[1:]])
        for i, case in enumerate(bad):
            with self.subTest(index=i):
                self.assertIn('error:', self.run_case(case, valid=False))

    def test_limit_never_returns_a_partial_search(self):
        many = [f'x{i}' for i in range(11)]
        self.assertIn('limit', self.run_case(graph(many, [], optional=many), valid=False))
        self.assertIn('limit', self.run_case(graph([f'x{i}' for i in range(40)], []), valid=False))
        # Dense ancestry and disconnected outcome: many simple paths to rule out.
        nodes = many + ['D']
        edges = [[u, v] for i, v in enumerate(nodes) for u in nodes[:i]]
        self.assertIn('limit', self.run_case(graph(many, edges), valid=False))


if __name__ == '__main__':
    unittest.main()
