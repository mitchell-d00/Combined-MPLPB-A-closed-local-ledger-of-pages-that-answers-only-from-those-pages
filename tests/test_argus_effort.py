"""Deeper effort changes discovery, never the Strict answer authority."""
import contextlib
import hashlib
import html
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mplpb_answers.advanced import advanced_query, investigation_budget
from mplpb_answers.__main__ import main
from mplpb_combined.ledger import write, withdraw
from mplpb_combined.reader import PROFILES
from tools.ledger_ui import App

QUESTION = 'How should an operator inspect harbor evidence safely?'


def chain(root, count=18, **kwargs):
    for n in range(1, count + 1):
        lines = [f'Document ID: HARBOR-{n:03}', f'Updated: 1931-03-{n:02} v1']
        if n < count:
            lines.append(f'Related: HARBOR-{n+1:03} v1')
        write(root, doc_id=f'SRC-{n:04}', title='Harbor archive', scope='harbor archive records',
              body_html='<pre>' + html.escape('\n'.join(lines)) + '</pre>', **kwargs)


class ArgusEffortTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'ledger'

    def test_deeper_chain_recovers_more_verified_dates_and_retains_strict_result(self):
        chain(self.root)
        before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in self.root.rglob('*') if p.is_file()}
        standard = advanced_query(self.root, QUESTION, follow_up='investigate')
        argus = advanced_query(self.root, QUESTION, follow_up='investigate', effort='argus')
        a, b = (x['inspection']['detail'] for x in (standard, argus))
        self.assertEqual(len(a['sources']), 4)
        self.assertEqual(len(b['sources']), 15)
        self.assertEqual(len(a['chronology']['dates']), 4)
        self.assertEqual(len(b['chronology']['dates']), 15)
        self.assertTrue({s['id'] for s in a['sources']} <= {s['id'] for s in b['sources']})
        self.assertEqual(argus['strict'], standard['strict'])
        self.assertFalse(argus['answer_supported'])
        self.assertEqual(b['observations'], b['verification']['verified'])
        self.assertFalse(b['truth_verified'])
        self.assertTrue(all(r['status'] == 'passed' for r in b['receipts']))
        self.assertEqual(before, {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in self.root.rglob('*') if p.is_file()})
        self.assertNotIn('credential', json.dumps(argus))

    def test_automatic_effort_and_explicit_no_inspection(self):
        chain(self.root, 3)
        standard = advanced_query(self.root, QUESTION)
        argus = advanced_query(self.root, QUESTION, effort='argus')
        self.assertEqual(standard['inspection']['path'], 'lookup')
        self.assertEqual(argus['inspection']['path'], 'investigate')
        self.assertEqual(standard['strict'], argus['strict'])
        with patch('mplpb_work.investigation.investigate') as inspection:
            self.assertIsNone(advanced_query(self.root, QUESTION, effort='argus', follow_up='none')['inspection'])
            inspection.assert_not_called()

    def test_complete_conflict_and_retired_sources_do_not_trigger_extra_work(self):
        write(self.root, doc_id='SRC-0001', title='Kettle', scope='kettle color', body='The kettle color is blue.')
        with patch('mplpb_work.investigation.investigate') as inspection:
            full = advanced_query(self.root, 'What is the kettle color?', effort='argus')
            self.assertTrue(full['answer_supported']); self.assertIsNone(full['inspection'])
            write(self.root, doc_id='SRC-0002', title='Kettle', scope='kettle color', body='The kettle color is green.')
            conflict = advanced_query(self.root, 'What is the kettle color?', effort='argus')
            self.assertEqual(conflict['status'], 'conflict'); self.assertIsNone(conflict['inspection'])
            withdraw(self.root, 'SRC-0001'); withdraw(self.root, 'SRC-0002')
            retired = advanced_query(self.root, 'What is the kettle color?', effort='argus')
            self.assertFalse(retired['answer_supported']); self.assertIsNone(retired['inspection'])
            inspection.assert_not_called()

    def test_external_exclusion_and_ambiguous_links_remain_visible_as_gaps(self):
        chain(self.root, 3)
        write(self.root, doc_id='PRIVATE-1', title='Private witness', scope='harbor archive records',
              body_html='<pre>Document ID: HIDDEN-001\nUpdated: 1931-03-20 v1</pre>', external='no')
        write(self.root, doc_id='DUP-1', title='Harbor archive', scope='harbor archive records',
              body_html='<pre>Document ID: HARBOR-002\nUpdated: 1931-03-21 v1</pre>')
        result = advanced_query(self.root, QUESTION, PROFILES['external'], effort='argus', follow_up='investigate')
        detail = result['inspection']['detail']
        self.assertEqual(detail['status'], 'evidence_report')
        self.assertNotIn('PRIVATE-1', json.dumps(detail))
        self.assertNotIn('HIDDEN-001', json.dumps(detail))
        self.assertTrue(any(r['status'] == 'ambiguous_target' for r in detail['relations']))
        self.assertFalse(result['answer_supported'])

    def test_source_change_discards_results_in_native_and_ui(self):
        chain(self.root, 2)
        def retire(*args, **kwargs):
            withdraw(self.root, 'SRC-0001')
            return {'status': 'evidence_report'}
        with patch('mplpb_work.investigation.investigate', side_effect=retire):
            result = advanced_query(self.root, QUESTION, effort='argus')
        self.assertEqual(result['status'], 'source_changed')
        self.assertIsNone(result['strict']); self.assertIsNone(result['inspection'])
        app = App(custom=self.root, topic_base=Path(self.temp.name) / 'topics')
        def retire_next(*args, **kwargs):
            withdraw(self.root, 'SRC-0002')
            return {'status': 'evidence_report'}
        with patch('mplpb_work.investigation.investigate', side_effect=retire_next):
            with self.assertRaisesRegex(ValueError, 'Sources changed'):
                app.query({'corpus': 'custom', 'question': QUESTION, 'effort': 'argus'})

    def test_budget_is_bounded_and_invalid_effort_never_silently_falls_back(self):
        for invalid in ('deepest', '', None, True, [], {}):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, 'standard or argus'):
                advanced_query(self.root, QUESTION, effort=invalid)
        copied = investigation_budget('argus'); copied['max_sources'] = 999
        self.assertEqual(investigation_budget('argus')['max_sources'], 24)
        # A wide graph checks the actual inspection cap, not only configuration.
        links = ', '.join(f'LEAF-{i:03}' for i in range(1, 31))
        write(self.root, doc_id='SRC-0000', title='Harbor archive', scope='harbor archive records',
              body_html='<pre>Document ID: HARBOR-000\nRelated: ' + links + '</pre>')
        for i in range(1, 31):
            write(self.root, doc_id=f'SRC-{i:04}', title='Harbor archive', scope='harbor archive records',
                  body_html=f'<pre>Document ID: LEAF-{i:03}</pre>')
        detail = advanced_query(self.root, QUESTION, effort='argus')['inspection']['detail']
        self.assertEqual(len(detail['sources']), 24)
        self.assertTrue(any(s['reason'] == 'source_or_character_budget' for s in detail['stops']))

    def test_cli_and_ui_share_the_setting_and_keep_existing_strict_response(self):
        chain(self.root, 3)
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            code = main(['advanced', str(self.root), QUESTION, '--effort', 'argus', '--json'])
        self.assertEqual(code, 3)  # CLI exit status still describes Strict abstention.
        self.assertEqual(json.loads(stream.getvalue())['effort']['setting'], 'argus')
        app = App(custom=self.root, topic_base=Path(self.temp.name) / 'topics')
        ordinary = app.query({'corpus': 'custom', 'question': QUESTION})
        explicit = app.query({'corpus': 'custom', 'question': QUESTION, 'effort': 'standard'})
        deeper = app.query({'corpus': 'custom', 'question': QUESTION, 'effort': 'argus'})
        self.assertEqual(ordinary, explicit)
        self.assertEqual(deeper['reader'], ordinary['reader'])
        self.assertEqual(deeper['advanced']['strict'], ordinary['reader']['answer_contract'])
        self.assertEqual(deeper['advanced']['inspection']['path'], 'investigate')
        for mode in ('assisted', 'candidates'):
            with self.assertRaisesRegex(ValueError, 'requires Strict'):
                app.query({'corpus': 'custom', 'question': QUESTION, 'effort': 'argus', 'mode': mode})


if __name__ == '__main__':
    unittest.main()
