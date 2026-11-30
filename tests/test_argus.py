"""Argus checks Git bytes and reported scope without changing either revision."""

import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from test_tools import argus, gremlin


class ArgusRelationshipTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Argus test')
        self.git('config', 'user.email', 'argus-test@example.invalid')
        self.write('docs/link.md', 'Gremlin explains the recorded relationship.\n')
        self.write('docs/chronos/guide.md', 'Chronos records dated work.\n')
        self.write(argus.OWNERSHIP, json.dumps({'exact_overrides': {}, 'root_components': {'docs': 'delivery-operations'}}))
        self.snapshot = {
            'schema': 'gremlin-map-v1',
            'nodes': [{'id': 'chronos', 'paths': ['docs/chronos']}, {'id': 'gremlin', 'paths': ['docs/gremlin']}],
            'relations': [{
                'from': 'chronos', 'kind': 'depends_on', 'to': 'gremlin', 'basis': 'documentation',
                'evidence': [{'path': 'docs/link.md', 'sha256': self.digest('docs/link.md')}],
            }],
        }
        self.save_map()
        self.base = self.commit('Frozen relationship')

    def git(self, *args):
        return argus.git(self.root, *args)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def digest(self, name):
        return gremlin.fingerprint(self.root / name)

    def save_map(self):
        self.write(argus.MAP, json.dumps(self.snapshot))

    def commit(self, message):
        self.git('add', '.')
        self.git('commit', '-qm', message)
        return argus.commit(self.root, 'HEAD')

    def relationship(self, head):
        report = argus.inspect(self.root, self.base, head, ('gremlin',))
        self.assertEqual(report['head'], head)
        self.assertEqual(report['chunks'][0]['component'], 'chronos')
        return report['chunks'][0]['relationships'][0]

    def test_unchanged_pinned_pair_and_workspace_edits(self):
        self.write('docs/link.md', 'Unsaved changes.\n')
        first = argus.inspect(self.root, self.base, self.base)
        self.assertEqual(first, argus.inspect(self.root, self.base, self.base))
        self.assertEqual(first['totals'], {'unchanged': 1})
        self.assertEqual(first['checked_evidence_paths'], 1)
        self.assertIn(b'docs/link.md', self.git('status', '--porcelain'))

    def test_stale_evidence_then_a_fresh_digest_still_needs_review(self):
        self.write('docs/link.md', 'Changed evidence.\n')
        stale = self.relationship(self.commit('Change referenced bytes'))
        self.assertEqual(stale['status'], 'stale')
        self.assertEqual(stale['evidence'][0]['head_sha256'], self.digest('docs/link.md'))
        self.snapshot['relations'][0]['evidence'][0]['sha256'] = self.digest('docs/link.md')
        self.save_map()
        refreshed = self.relationship(self.commit('Refresh the evidence digest'))
        self.assertEqual(refreshed['status'], 'review')
        self.assertEqual(refreshed['evidence'][0]['status'], 'matches')

    def test_endpoint_changes_needing_review_and_missing_witness(self):
        self.write('docs/chronos/guide.md', 'Chronos content changed.\n')
        endpoint = self.relationship(self.commit('Change an endpoint'))
        self.assertEqual(endpoint['status'], 'review')
        self.assertEqual(endpoint['changed_paths'], ['docs/chronos/guide.md'])
        (self.root / 'docs/link.md').unlink()
        missing = self.relationship(self.commit('Remove a witness'))
        self.assertEqual(missing['status'], 'unavailable')
        self.assertIsNone(missing['evidence'][0]['head_sha256'])

    def test_removed_relationship_and_unknown_components(self):
        self.snapshot['relations'].clear()
        self.save_map()
        head = self.commit('Remove the relationship')
        self.assertEqual(self.relationship(head)['status'], 'removed')
        with self.assertRaisesRegex(ValueError, 'Unknown Gremlin component'):
            argus.inspect(self.root, self.base, head, ('unknown',))

    def test_parallel_map_links_keep_both_sets_of_witnesses(self):
        self.snapshot['relations'].append({
            **self.snapshot['relations'][0],
            'evidence': [{'path': 'docs/chronos/guide.md', 'sha256': self.digest('docs/chronos/guide.md')}],
        })
        self.save_map()
        self.write('docs/link.md', 'Only one of the two witnesses changed.\n')
        edge = self.relationship(self.commit('Retain parallel Gremlin links'))
        self.assertEqual(edge['status'], 'stale')
        self.assertEqual([row['status'] for row in edge['evidence']], ['stale', 'matches'])


if __name__ == '__main__':
    unittest.main()
