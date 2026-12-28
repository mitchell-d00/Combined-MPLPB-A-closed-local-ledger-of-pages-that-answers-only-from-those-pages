"""Real Git histories model the stale-base failure and its integrating repair."""
import contextlib
import io
import json
from unittest.mock import patch
import subprocess
import tempfile
import unittest
from pathlib import Path
from tools.check_candidate_ancestry import assess, main


class CandidateAncestry(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.commit('start', 'initial')
        self.initial = self.git('rev-parse', 'HEAD')
        self.git('checkout', '-qb', 'feature')
        self.commit('feature', 'candidate')
        self.old = self.git('rev-parse', 'HEAD')
        self.git('checkout', '-qb', 'mainline', self.initial)
        self.commit('mainline', 'new main')
        self.base = self.git('rev-parse', 'HEAD')
        self.git('checkout', '-q', 'feature')

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.root, text=True,
                                       stderr=subprocess.DEVNULL).strip()

    def commit(self, name, value):
        (self.root/name).write_text(value)
        self.git('add', name); self.git('commit', '-qm', value)

    def compare(self, head):
        behind = int(self.git('rev-list', '--count', head+'..'+self.base))
        merge_base = self.git('merge-base', self.base, head)
        return {'status': 'ahead' if behind == 0 else 'diverged', 'behind_by': behind,
                'merge_base_commit': {'sha': merge_base}}

    def test_recording_new_main_does_not_make_old_candidate_its_descendant(self):
        result = assess(self.base, self.old, self.compare(self.old))
        self.assertFalse(result['ancestry_verified'])
        self.assertEqual(result['merge_base'], self.initial)
        with patch('sys.argv', ['check', '--repo', 'fixture/example', '--head', self.old, '--base', self.base]), patch('tools.check_candidate_ancestry.api', return_value=self.compare(self.old)), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(), 1)
        self.assertFalse(json.loads(out.getvalue())['ancestry_verified'])

    def test_integrating_main_preserves_candidate_and_satisfies_ancestry(self):
        self.git('merge', '-q', '--no-ff', 'mainline', '-m', 'integrate')
        head = self.git('rev-parse', 'HEAD')
        self.assertTrue((self.root/'feature').exists())
        self.assertTrue((self.root/'mainline').exists())
        self.assertTrue(assess(self.base, head, self.compare(head))['ancestry_verified'])
        with patch('sys.argv', ['check', '--repo', 'fixture/example', '--head', head, '--base', self.base]), patch('tools.check_candidate_ancestry.api', return_value=self.compare(head)), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main(), 0)

    def test_partial_comparison_or_wrong_merge_base_never_certifies_a_candidate(self):
        self.assertFalse(assess(self.base, self.old, {})['ancestry_verified'])
        self.assertFalse(assess(self.base, self.old, {'merge_base_commit': None})['ancestry_verified'])
        self.assertFalse(assess(self.base, self.old, {'status': 'ahead', 'behind_by': 0,
                                                    'merge_base_commit': {'sha': self.initial}})['ancestry_verified'])
