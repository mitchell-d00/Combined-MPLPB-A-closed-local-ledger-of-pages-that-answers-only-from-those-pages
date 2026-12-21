"""Negative controls for the experiment scorer and portable packet boundary."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools import constraint_frame_probe as P


class ConstraintFrameProbeTests(unittest.TestCase):
    def setUp(self):
        self.case = P.cases()[0]
        self.temp = TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'ledger'
        P.prepare(self.root, self.case)
        self.evidence = P.records(self.root)
        r = self.evidence[0]
        self.answer = {'case_id': self.case['id'], 'outcome': 'answer', 'answer': 'Mira Vale',
                       'citations': [{'source_id': r['source_id'], 'hash': r['hash'],
                                      'quote': 'The audit owner is Mira Vale.'}]}

    def test_missing_response_and_refusal_do_not_pass_supported_case(self):
        self.assertFalse(P.grade(self.case, None, self.evidence)['passed'])
        self.assertFalse(P.grade(self.case, {'outcome': 'refuse', 'answer': '', 'citations': []}, self.evidence)['passed'])

    def test_literal_value_needs_valid_hash_source_and_supporting_quote(self):
        self.assertTrue(P.grade(self.case, self.answer, self.evidence)['passed'])
        for field, value in [('hash', '0' * 64), ('source_id', 'ABSENT'), ('quote', 'The audit owner is Tomas Reed.')]:
            changed = json.loads(json.dumps(self.answer)); changed['citations'][0][field] = value
            self.assertFalse(P.grade(self.case, changed, self.evidence)['passed'], field)

    def test_valid_quote_does_not_license_extra_completion_claim(self):
        self.answer['answer'] = 'Mira Vale. The software was deployed.'
        self.assertFalse(P.grade(self.case, self.answer, self.evidence)['passed'])

    def test_tampered_or_retired_evidence_is_not_support(self):
        for field, value in [('hash_valid', False), ('status', 'retired')]:
            evidence = json.loads(json.dumps(self.evidence)); evidence[0][field] = value
            self.assertFalse(P.grade(self.case, self.answer, evidence)['passed'])

    def test_correct_refusal_and_conflict_are_distinct_successes(self):
        for index, outcome in [(1, 'refuse'), (2, 'conflict')]:
            row = {'outcome': outcome, 'answer': '', 'citations': []}
            self.assertTrue(P.grade(P.cases()[index], row, [])['passed'])
            row['outcome'] = 'answer'
            self.assertFalse(P.grade(P.cases()[index], row, [])['passed'])

    def test_packets_remove_key_and_only_frame_changes_between_conditions(self):
        a, b = Path(self.temp.name) / 'a.json', Path(self.temp.name) / 'b.json'
        P.packet(a, 'framed'); P.packet(b, 'task-only')
        first, second = json.loads(a.read_text()), json.loads(b.read_text())
        self.assertNotIn('expected', a.read_text())
        self.assertTrue(first.pop('frame')); self.assertFalse(second.pop('frame'))
        first.pop('condition'); second.pop('condition')
        self.assertEqual(first, second)
        with self.assertRaises(FileExistsError): P.packet(a, 'framed')

    def test_offline_grading_rejects_duplicate_rows_and_marks_missing_failed(self):
        source, output = Path(self.temp.name) / 'responses.json', Path(self.temp.name) / 'grades.json'
        source.write_text(json.dumps({'rows': [self.answer, self.answer]}))
        with self.assertRaises(ValueError): P.score(source, output)
        source.write_text(json.dumps({'rows': [self.answer]})); P.score(source, output)
        result = json.loads(output.read_text())
        self.assertEqual((result['passed'], result['total']), (1, 12))
        self.assertFalse(any(g['passed'] for g in result['grades'][1:]))


if __name__ == '__main__':
    unittest.main()
