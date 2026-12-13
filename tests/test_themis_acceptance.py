import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools.themis_acceptance import accept, evaluate_all
from tools.themis_capture import capture


ROOT = Path(__file__).resolve().parents[1]
AUDITS = ROOT / 'docs/clio/audits'
FROZEN = AUDITS / 'themis-acceptance-01'
COVERAGE = AUDITS / 'themis-inventory-coverage-01'


class ThemisAcceptanceTests(unittest.TestCase):
    def test_coverage_fixture_inventory_and_contracts(self):
        result = accept(COVERAGE)
        self.assertEqual(result['total'], 13)
        self.assertEqual(result['passed'], result['total'])

    def test_frozen_v1_cases_cannot_establish_currentness_without_coverage(self):
        original = accept(FROZEN)
        self.assertEqual(original['total'], 33)
        self.assertEqual(original['passed'], 30)
        failed = [v for v, g in zip(original['verdicts'], original['grades']) if not g['passed']]
        self.assertEqual([v['id'] for v in failed], ['snapshot-1', 'snapshot-2', 'snapshot-3'])
        self.assertTrue(all(v['disposition'] == 'unknown' for v in failed))
        self.assertTrue(all(v['missing'] == 'declared inventory repository and interval' for v in failed))

    def test_snapshot_cli_exits_and_preserves_original_on_drift(self):
        items = json.loads((COVERAGE / 'fixtures.json').read_text())
        expected = json.loads((COVERAGE / 'expected.json').read_text())
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for item, wanted in zip(items, expected):
                with self.subTest(case=item['id']):
                    source, output = root / item['id'], root / (item['id'] + '-out')
                    source.write_text(json.dumps([item]))
                    run = subprocess.run([sys.executable, '-B', '-m', 'tools.themis_acceptance',
                                          'evaluate', str(source), str(output)], cwd=ROOT)
                    self.assertEqual(run.returncode, int(wanted['disposition'] != 'stable_snapshot'))
                    row, = json.loads(output.read_text())
                    self.assertEqual({k: v for k, v in row.items() if k != 'reason'}, wanted)

    def test_duplicate_serialized_identity_cannot_be_silently_discarded(self):
        item = next(x for x in json.loads((COVERAGE / 'fixtures.json').read_text())
                    if x['id'] == 'valid-standalone')
        raw = json.dumps([item])
        field = '"7": "' + 'b' * 40 + '"'
        self.assertIn(field, raw)
        with TemporaryDirectory() as directory:
            source, output = Path(directory) / 'duplicate.json', Path(directory) / 'output.json'
            source.write_text(raw.replace(field, field + ', ' + field, 1))
            run = subprocess.run([sys.executable, '-B', '-m', 'tools.themis_acceptance',
                                  'evaluate', str(source), str(output)], cwd=ROOT, capture_output=True)
            self.assertEqual(run.returncode, 1)
            self.assertIn(b'Duplicate JSON key: 7', run.stderr)
            self.assertFalse(output.exists())

    def test_duplicate_inventory_does_not_issue_a_verdict(self):
        row = json.loads((FROZEN / 'fixtures.json').read_text())[0]
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            evaluate_all([row, row])

    @patch('tools.themis_capture.main_ref', return_value='a' * 40)
    @patch('tools.themis_capture.api')
    def test_capture_proves_issue_gap_and_preserves_open_synthetic_merge(self, api, main_ref):
        def pull(number, state, merged_at):
            ref = {'sha': 'a' * 40, 'ref': 'main'}
            return {'number': number, 'html_url': 'https://github.com/example/repository/pull/' + str(number),
                    'title': 'Review request', 'state': state, 'draft': False,
                    'created_at': '2026-05-05T09:00:00Z', 'updated_at': None,
                    'closed_at': None, 'merged_at': merged_at, 'head': ref, 'base': ref,
                    'merge_commit_sha': 'b' * 40, 'body': 'Pinned publication note'}

        api.side_effect = [[pull(1, 'open', None), pull(3, 'closed', '2026-05-05T09:00:00Z')],
                           {'number': 2, 'id': 221, 'html_url': 'https://github.com/example/repository/issues/2'}]
        result = capture('example/repository')
        self.assertEqual(result['inventory'], {'repository': 'example/repository', 'start': 1, 'boundary': 3})
        self.assertEqual(result['snapshot']['issues']['2']['provider_id'], 221)
        self.assertEqual([x['disposition'] for x in result['verdicts']], ['open', 'merged'])
        self.assertEqual(len(result['records'][0]['body_sha256']), 64)
        self.assertNotIn('body', result['records'][0])
        self.assertEqual(main_ref.call_count, 2)
        item = {'id': 'capture', 'scope': 'Provider inventory', 'kind': 'snapshot',
                'facts': {'inventory': result['inventory'], 'before': result['snapshot'], 'after': result['snapshot']},
                'pins': {'before': 'https://example.org/before', 'after': 'https://example.org/after'}}
        self.assertEqual(evaluate_all([item])[0]['disposition'], 'stable_snapshot')

    @patch('tools.themis_capture.main_ref', return_value='a' * 40)
    @patch('tools.themis_capture.api')
    def test_capture_rejects_an_unlisted_pull_request_as_gap(self, api, main_ref):
        ref = {'sha': 'a' * 40, 'ref': 'main'}
        record = {'number': 2, 'html_url': 'https://github.com/example/repository/pull/2',
                  'title': 'Review request', 'state': 'open', 'draft': True,
                  'created_at': None, 'updated_at': None, 'closed_at': None, 'merged_at': None,
                  'head': ref, 'base': ref, 'merge_commit_sha': None}
        api.side_effect = [[record], {'number': 1, 'pull_request': {}}]
        with self.assertRaisesRegex(ValueError, 'Unresolved issue-number gap 1'):
            capture('example/repository')
