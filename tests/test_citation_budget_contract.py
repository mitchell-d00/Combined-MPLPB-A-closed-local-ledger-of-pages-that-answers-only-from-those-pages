"""Citation budgets keep complete witnesses and preserve native source rechecks."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mplpb_answers import compound_fields
from mplpb_answers.__main__ import main
from mplpb_answers.body_text import body_text
from mplpb_answers.passage_admission import output_budget
from mplpb_answers.pipeline import answer_query
from mplpb_combined import ledger


class CitationBudgetContractTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.record = ledger.write(
            self.root, doc_id='HOUSE-1', title='Cedar Reading Room', scope='Cedar Reading Room',
            body_html='<p>Name: Cedar Reading Room</p><p>Opening time: 08:45</p><p>Location: west gallery</p>',
            origin='human', when='2026-01-02T12:00:00Z')
        self.question = 'For Cedar Reading Room, report its opening time and location.'

    def ask(self, slots, question=None):
        return answer_query(self.root, question or self.question, max_passages=slots, max_chars=8000).contract

    def test_named_fields_withhold_when_no_complete_pair_of_witnesses_fits(self):
        result = self.ask(1)
        self.assertEqual(result['kind'], 'abstain')
        self.assertEqual(result['diagnostic']['code'], 'compound_field_budget')
        self.assertEqual(result['missing'], ['opening time', 'location'])
        self.assertEqual([part['status'] for part in result['question_parts']], ['budget', 'budget'])
        self.assertEqual((result['text'], result['claims'], result['sources']), ('', [], []))
        self.assertFalse(result['answer_supported'])
        self.assertFalse(result['verification']['structural'])
        self.assertEqual(result['passage_budget']['max_passages'], 1)
        self.assertEqual(result['passage_budget']['distinct_citation_spans'], 0)

    def test_shared_name_witness_is_charged_once_across_complete_claims(self):
        for capacity, kind, count in ((2, 'partial_answer', 1), (3, 'supported_answer', 2)):
            with self.subTest(capacity=capacity):
                result = self.ask(capacity)
                self.assertEqual(result['kind'], kind)
                self.assertEqual(result['answer_supported'], capacity == 3)
                self.assertEqual(result['passage_budget']['max_passages'], capacity)
                self.assertEqual(result['passage_budget']['distinct_citation_spans'], capacity)
                self.assertEqual(result['diagnostic']['code'], 'supported' if count == 2 else 'compound_field_budget')
                self.assertEqual(len(result['claims']), count)
                expected = [('Opening time: 08:45', {'Name: Cedar Reading Room', 'Opening time: 08:45'}),
                            ('Location: west gallery', {'Name: Cedar Reading Room', 'Location: west gallery'})]
                for claim, (value, quotes) in zip(result['claims'], expected):
                    self.assertEqual(claim['text'], value)
                    self.assertEqual({c['quote'] for c in claim['citations']}, quotes)
                    for cite in claim['citations']:
                        self.assertEqual(cite['hash'], self.record.hash_actual)
                        self.assertEqual(cite['source_id'], self.record.id)
                        self.assertEqual(body_text(self.record.body_html)[cite['body_start']:cite['body_end']], cite['quote'])

    def test_explicit_record_fields_retain_existing_partial_contract(self):
        result = self.ask(1, 'Report opening time and location for record HOUSE-1.')
        self.assertEqual(result['kind'], 'partial_answer')
        self.assertEqual(result['question_parts'][1]['diagnostic']['code'], 'compound_field_budget')
        self.assertEqual(result['missing'], ['location'])
        self.assertEqual(result['passage_budget']['distinct_citation_spans'], 1)
        self.assertFalse(result['answer_supported'])

    def test_cli_renders_named_field_budget_with_the_existing_strict_exit(self):
        for slots, label, admitted in ((1, 'ABSTAIN', False), (2, 'PARTIAL ANSWER', True)):
            for extra in ([], ['--verbose']):
                with self.subTest(slots=slots, flags=extra), redirect_stdout(StringIO()) as output:
                    code = main(['ask', str(self.root), self.question, '--max-passages', str(slots), *extra])
                    rendered = output.getvalue()
                    self.assertEqual(code, 3)
                    self.assertEqual(rendered.splitlines()[0], label)
                    self.assertIn('location [budget]', rendered)
                    self.assertEqual(rendered.count('compound_field_budget'), 1)
                    self.assertEqual('Opening time: 08:45' in rendered, admitted)
                    self.assertNotIn('Location: west gallery', rendered)

    def test_source_withdrawal_during_budgeted_query_discards_the_partial(self):
        native = compound_fields.answer_named_fields

        def withdraw_after_check(*args, **kwargs):
            checked = native(*args, **kwargs)
            ledger.withdraw(self.root, self.record.id, when='2026-01-03T12:00:00Z')
            return checked

        with patch.object(compound_fields, 'answer_named_fields', side_effect=withdraw_after_check):
            result = self.ask(2)
        self.assertEqual((result['kind'], result['diagnostic']['code']), ('abstain', 'source_changed'))
        self.assertFalse(result['verification']['structural'])
        self.assertFalse(result['answer_supported'])
        self.assertEqual((result['text'], result['claims'], result['sources']), ('', [], []))

    def test_final_output_guard_preserves_atomicity_at_character_boundary(self):
        def cite(offset, quote):
            return {'source_id': 'P-1', 'path': 'p.html', 'hash': 'pin', 'start': offset,
                    'end': offset + len(quote), 'quote': quote}

        shared = cite(0, 'Name: Arn')
        opening = {'text': 'First', 'citations': [shared, cite(12, 'First')]}
        closing = {'text': 'Second', 'citations': [shared, cite(20, 'Second')]}
        for chars, expected, blocked in ((13, [], 2), (14, [opening], 1), (20, [opening, closing], 0)):
            with self.subTest(chars=chars):
                contract = {'claims': [opening, closing], 'missing': [], 'verification': {'structural': True}}
                self.assertEqual(output_budget(contract, 3, chars), bool(blocked))
                self.assertEqual(contract['claims'], expected)
                self.assertEqual(contract['passage_budget']['blocked_atomic_claims'], blocked)
                self.assertLessEqual(contract['passage_budget']['citation_characters'], chars)
                self.assertEqual(contract['verification']['structural'], bool(expected))
