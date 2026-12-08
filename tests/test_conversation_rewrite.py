"""Boundary and preservation controls for finite source-field interpretation."""
import copy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from mplpb_answers.pipeline import answer_query, _answer_original
from mplpb_answers import conversation_rewrite as N
from mplpb_combined import ledger as L, reader as R
from tools.ledger_ui import App
from tools.response_validation import validate_response


class ConversationRewriteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / 'pages'
        self.record = self.page('Crescent Museum', 'Opening time: 08:15.\n\nClosing time: 18:45.\n\nDirector: Mira Stone.')

    def page(self, name, fields, **kwargs):
        return L.write(self.root, title=name, scope=name,
                       body='Name: ' + name + '\n\n' + fields, origin='human', **kwargs)

    def ask(self, q, **kwargs):
        return answer_query(self.root, q, **kwargs)

    def test_existing_supported_contract_is_unchanged(self):
        q = 'What time does Crescent Museum open?'
        old = _answer_original(self.root, q).contract
        self.assertTrue(old['answer_supported'])
        self.assertEqual(self.ask(q).contract, old)

    def test_closing_time_keeps_original_and_rewrite_and_exact_quote(self):
        q = 'Hey, when does the museum close?'
        result = self.ask(q)
        self.assertTrue(result.contract['answer_supported'])
        self.assertEqual(result.contract['question'], q)
        self.assertEqual(result.strict.question, q)
        meta = result.contract['question_normalization']
        self.assertFalse(meta['normalization_is_evidence'])
        self.assertIn(self.record.id, meta['canonical_question'])
        self.assertEqual(result.contract['claims'][0]['citations'][0]['quote'], 'Closing time: 18:45.')

    def test_explicit_selector_is_not_reinterpreted(self):
        q = 'When does Crescent Museum close?'
        kwargs = {'record_id': self.record.id, 'field': 'Closing time'}
        self.assertEqual(self.ask(q, **kwargs).contract, _answer_original(self.root, q, **kwargs).contract)

    def test_second_entity_disables_suffix_alias(self):
        self.page('Granite Museum', 'Opening time: 10:00.\n\nClosing time: 16:00.')
        self.assertFalse(self.ask('When does the museum close?').contract['answer_supported'])
        self.assertEqual(self.ask('When does Granite Museum close?').contract['text'], 'Closing time: 16:00.')

    def test_retired_conflict_does_not_create_ambiguity(self):
        second = self.page('Crescent Museum', 'Closing time: 20:00.')
        L.withdraw(self.root, second.id)
        result = self.ask('When does Crescent Museum close?')
        self.assertTrue(result.contract['answer_supported'])
        self.assertEqual(result.contract['text'], 'Closing time: 18:45.')

    def test_seal_failed_conflict_does_not_create_ambiguity(self):
        second = self.page('Crescent Museum', 'Closing time: 20:00.')
        p = self.root / second.path
        p.write_text(p.read_text().replace('20:00.', '21:00.'))
        self.assertEqual(self.ask('When does Crescent Museum close?').contract['text'], 'Closing time: 18:45.')

    def test_real_contradiction_keeps_native_conflict(self):
        self.page('Crescent Museum', 'Closing time: 20:00.')
        result = self.ask('When does Crescent Museum close?')
        self.assertEqual(result.contract['kind'], 'conflict')
        self.assertFalse(result.contract['answer_supported'])

    def test_identical_duplicate_values_use_native_judgment(self):
        self.page('Crescent Museum', 'Closing time: 18:45.')
        result = self.ask('When does Crescent Museum close?')
        self.assertTrue(result.contract['answer_supported'])
        self.assertEqual(len(result.contract['sources']), 2)

    def test_extra_scope_negation_and_comparison_are_not_dropped(self):
        for q in ('When does Crescent Museum not close?', 'When does Crescent Museum close tomorrow?',
                  'When does Crescent Museum close on Fridays?', 'When does Crescent Museum close before the library?',
                  'Is Crescent Museum open at 08:15?'):
            with self.subTest(q=q):
                self.assertFalse(self.ask(q).contract['answer_supported'])

    def test_original_question_not_for_is_not_lost_in_id_rewrite(self):
        root = self.base / 'restricted'
        L.write(root, title='Aspen Hall', scope='Local hours', not_for='aspen', origin='human',
                body='Name: Aspen Hall\n\nClosing time: 20:00.')
        self.assertFalse(answer_query(root, 'When does Aspen Hall close?').contract['answer_supported'])

    def test_resolved_alias_typo_and_field_wording_recheck_native_not_for(self):
        for i, (forbidden, q) in enumerate([
            ('museum', 'When does Crescent Musem close?'),
            ('crescent', 'When does the museum close?'),
            ('close', 'When does Crescent Museum clsoe?')]):
            with self.subTest(q=q):
                root = self.base / ('policy%d' % i)
                L.write(root, title='Crescent Museum', scope='Local hours', not_for=forbidden,
                        origin='human', body='Name: Crescent Museum\n\nClosing time: 18:45.')
                result = answer_query(root, q).contract
                self.assertFalse(result['answer_supported'])
                self.assertEqual(result['claims'], [])
                self.assertEqual(result['sources'], [])
                self.assertEqual(result['question_normalization']['status'], 'policy_withheld')

    def test_title_alone_is_not_entity_evidence(self):
        root = self.base / 'unnamed'
        L.write(root, title='Finch Hall', scope='Finch Hall', origin='human', body='Closing time: 19:00.')
        self.assertFalse(answer_query(root, 'When does Finch Hall close?').contract['answer_supported'])

    def test_filler_can_be_a_real_name_so_ambiguous_stripping_withholds(self):
        self.page('Museum', 'Closing time: 16:00.')
        self.page('Hello Museum', 'Closing time: 17:00.')
        result = self.ask('Hello museum closing time?')
        self.assertFalse(result.contract['answer_supported'])

    def test_competing_roles_and_admission_fields_block_loose_phrasing(self):
        self.page('Field Office', 'Director: Ada Reed.\n\nOperator: Town Council.')
        self.assertFalse(self.ask('Who runs Field Office?').contract['answer_supported'])
        self.page('Briar Pool', 'Opening time: 08:00.\n\nAdmission hours: 09:00 to 17:00.')
        self.assertFalse(self.ask('What time can I get into Briar Pool?').contract['answer_supported'])

    def test_changed_binding_recheck_discards_all_proposed_evidence(self):
        with patch.object(N, 'unchanged', return_value=False):
            result = self.ask('When does Crescent Museum close?')
        self.assertEqual(result.contract['diagnostic']['code'], 'source_changed')
        self.assertFalse(result.contract['answer_supported'])
        self.assertEqual(result.contract['claims'], [])
        self.assertEqual(result.contract['sources'], [])

    def test_budget_is_explicit_and_cannot_promote_candidates(self):
        self.page('Finch Hall', 'Closing time: 19:00.')
        with patch.object(N, 'MAX_SOURCES', 1):
            result = self.ask('When does Crescent Museum close?')
        self.assertFalse(result.contract['answer_supported'])
        self.assertEqual(result.contract['question_normalization']['status'], 'budget')

    def test_chat_routes_director_through_fresh_native_proof(self):
        app = App(topic_base=self.base / 'topics')
        app.corpora['custom'] = ('Qualification', self.root)
        response = app.chat({'corpus': 'custom', 'message': 'Who is the director of Crescent Museum?'})['response']
        self.assertEqual(response['kind'], 'return')
        self.assertEqual(response['message'], 'Director: Mira Stone.')
        self.assertEqual(response['response_validation']['status'], 'checked')
        self.assertFalse(response['reader']['answer_contract']['question_normalization']['normalization_is_evidence'])
        forged = copy.deepcopy(response)
        forged['message'] = 'Director: someone else.'
        checked = validate_response(app, forged, 'internal', 'custom', response['message'])
        self.assertEqual(checked['response_validation']['status'], 'blocked')

    def test_zero_loaded_default_chat_does_not_gain_implicit_source_scope(self):
        app = App(topic_base=self.base / 'topics')
        app.corpora['custom'] = ('Qualification', self.root)
        response = app.chat({'corpus': 'custom', 'message': 'Who is the director of Crescent Museum?',
                             'default_chat': True})['response']
        self.assertNotIn('strict_question_proof', response)

    def test_explicit_chat_commands_are_not_consumed_as_field_fragments(self):
        from tools import factual_chat
        app = App(topic_base=self.base / 'topics')
        with patch.object(app, 'query', side_effect=AssertionError('command must stay in its existing route')):
            self.assertIsNone(factual_chat.handle(app, {}, {}, 'topic Crescent Museum closing time', 'custom', 'internal'))

    def test_shared_chat_caller_accepts_field_proof_without_inventing_topic_memory(self):
        from tools import chat_logic
        app = App(topic_base=self.base / 'topics')
        app.corpora['custom'] = ('Qualification', self.root)
        response = chat_logic.turn(app, 'custom', self.root, 'internal', 'When does Crescent Museum close?', None)
        self.assertEqual(response['kind'], 'return')
        self.assertEqual(response['message'], 'Closing time: 18:45.')
        self.assertIsNone(response['context'])
        checked = validate_response(app, response, 'internal', 'custom', response['message'])
        self.assertEqual(checked['response_validation']['status'], 'checked')

    def test_library_field_fragment_is_not_an_explicit_library_command(self):
        app = App(topic_base=self.base / 'topics')
        app.corpora['custom'] = ('Qualification', self.root)
        self.page('Crescent Library', 'Closing time: 20:00.')
        response = app.chat({'corpus': 'custom', 'message': 'library closing time'})['response']
        self.assertEqual(response['kind'], 'return')
        self.assertEqual(response['message'], 'Closing time: 20:00.')

    def test_external_delivery_restrictions_still_apply(self):
        root = self.base / 'unknown'
        L.write(root, title='Pine Hall', scope='Pine Hall', origin='machine', owner='unknown',
                source_authorship='unknown', external='no',
                body='Name: Pine Hall\n\nClosing time: 18:00.')
        self.assertFalse(answer_query(root, 'When does Pine Hall close?', R.PROFILES['external']).contract['answer_supported'])
