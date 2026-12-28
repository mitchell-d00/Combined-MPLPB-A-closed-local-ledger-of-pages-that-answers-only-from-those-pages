"""Post-freeze contrasts: source changes, scope, language and evidence budgets."""
import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from mplpb_combined.ledger import write, withdraw
from mplpb_combined.reader import PROFILES
from mplpb_answers.pipeline import answer_query
from mplpb_answers import comprehension, comprehension_verify
from mplpb_answers.body_text import body_text
from mplpb_combined.record import read_page


class ReadingComprehension(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def source(self, text, ident='A', **kwargs):
        return write(self.root, doc_id=ident, title='Constructed evidence', scope='source evidence',
                     origin='machine', external='yes', body_html=text if text.startswith('<') else '<p>'+text+'</p>', **kwargs)

    def answer(self, question='Where has Shore Walker been seen?', **kwargs):
        return answer_query(self.root, question, PROFILES['internal'], **kwargs).contract

    def test_dates_attribution_count_and_coordinates_survive(self):
        self.source('Iris Bell reported seeing Shore Walker near Élan Marsh on 2026-02-03 twice.')
        a = self.answer()
        self.assertTrue(a['answer_supported'])
        row = a['reading_comprehension']['assertions'][0]
        self.assertEqual((row['location'], row['spatial_relation'], row['date'], row['reporter'], row['declared_count']),
                         ('Élan Marsh', 'near', '2026-02-03', 'Iris Bell', 2))
        for c in row['citations']:
            record = read_page(self.root, self.root/c['path'])
            self.assertEqual(body_text(record.body_html)[c['body_start']:c['body_end']], c['quote'])

    def test_wording_count_does_not_become_event_count(self):
        self.source('Shore Walker was seen at Reed Lake. Shore Walker was observed at Reed Lake.')
        self.source('Shore Walker was seen at Reed Lake.', 'B')
        a = self.answer()['reading_comprehension']
        self.assertEqual(a['distinct_statements'], 2)
        self.assertEqual(a['source_documents'], 2)
        self.assertIsNone(a['independent_event_count'])
        self.assertTrue(all(r['declared_count'] is None for r in a['assertions']))

    def test_possible_habitat_noun_and_changed_subject(self):
        self.source('The possible habitat of Azure Tern is Reed Lake.')
        a = self.answer('What is the habitat of Azure Tern?')
        self.assertTrue(a['answer_supported'])
        self.assertEqual(a['reading_comprehension']['assertions'][0]['modality'], 'possible')
        self.assertFalse(self.answer('What is the habitat of Azure Ternling?')['answer_supported'])

    def test_person_residence_and_possessive_question(self):
        self.source("The residence of Mira Quill is Cedar House.")
        a = self.answer("Where does Mira Quill reside?")
        self.assertTrue(a['answer_supported'])
        self.assertEqual(a['reading_comprehension']['assertions'][0]['spatial_relation'], 'residence')

    def test_negative_and_positive_reports_are_not_a_census(self):
        self.source('Shore Walker was not seen at Cedar Pool. Shore Walker was seen at Reed Lake.')
        a = self.answer()
        self.assertTrue(a['answer_supported'])
        rows = a['reading_comprehension']['assertions']
        self.assertEqual({(r['location'], r['polarity']) for r in rows},
                         {('Cedar Pool', 'negative'), ('Reed Lake', 'positive')})

    def test_alleged_qualification_is_retained(self):
        self.source('Shore Walker was allegedly spotted at Reed Lake.')
        a = self.answer()
        self.assertTrue(a['answer_supported'])
        self.assertIn('allegedly', a['text'])
        self.assertFalse(a['verification']['truth_verified'])

    def test_alias_binding_is_cited_and_not_global(self):
        self.source('Shore Walker is also known as Reed Guest. Reed Guest was seen at Cedar Pool.')
        a = self.answer()
        self.assertTrue(a['answer_supported'])
        self.assertEqual(len(a['claims'][0]['citations']), 2)
        self.source('Reed Guest was seen at Willow Field.', 'B')
        self.assertNotIn('Willow Field', self.answer()['text'])

    def test_ambiguous_alias_does_not_merge_subjects(self):
        self.source('Shore Walker is called Reed Guest. Other Visitor is called Reed Guest. Reed Guest was seen at Cedar Pool.')
        self.assertFalse(self.answer()['answer_supported'])

    def test_intervening_subject_prevents_reference_transfer(self):
        self.source('Shore Walker was seen at Cedar Pool. Other Visitor was observed at Reed Lake. It was seen at Willow Field.')
        a = self.answer()
        self.assertTrue(a['answer_supported'])
        self.assertNotIn('Willow Field', a['text'])

    def test_reference_and_alias_witnesses_fit_same_budget(self):
        self.source('Shore Walker is called Reed Guest. Reed Guest was seen at Cedar Pool.')
        a = self.answer(max_passages=1)
        self.assertFalse(a['answer_supported'])
        self.assertEqual(a['claims'], [])
        self.assertNotIn('assertions', a.get('reading_comprehension', {}))

    def test_profile_and_full_question_policy_still_apply(self):
        self.source('Shore Walker was seen at Cedar Pool.', not_for='locations')
        self.assertFalse(self.answer('Which locations have reported sightings of Shore Walker?')['answer_supported'])

    def test_withdrawal_removes_report(self):
        self.source('Shore Walker was seen at Cedar Pool.')
        self.assertTrue(self.answer()['answer_supported'])
        withdraw(self.root, 'A')
        self.assertFalse(self.answer()['answer_supported'])

    def test_state_change_discards_assertions_and_aggregates(self):
        self.source('Shore Walker was seen at Cedar Pool.')
        original = comprehension_verify.clause
        def change(text):
            result = original(text)
            withdraw(self.root, 'A')
            return result
        with patch.object(comprehension_verify, 'clause', side_effect=change):
            a = self.answer()
        self.assertEqual(a['diagnostic']['code'], 'source_changed')
        self.assertFalse(a['answer_supported'])
        self.assertFalse(a['claims'])
        self.assertNotIn('reading_comprehension', a)

    def test_forged_question_plan_does_not_award_support(self):
        from mplpb_combined.provenance_gate import gather
        self.source('Shore Walker was seen at Cedar Pool.')
        gate = gather(self.root, 'Where has Shore Walker been seen?', PROFILES['internal'], all_eligible=True)
        plan = comprehension.request(gate.question)
        plan['relation'] = 'habitation'
        code, rows, _ = comprehension_verify.check(self.root, gate, plan, 12, 8000, PROFILES['internal'])
        self.assertEqual(rows, [])

    def test_unparsed_relevant_clause_prevents_completion(self):
        self.source('Shore Walker was seen at Cedar Pool. Shore Walker was seen somewhere before the flood.')
        a = self.answer()
        self.assertEqual(a['kind'], 'partial_answer')
        self.assertFalse(a['answer_supported'])
        self.assertTrue(a['reading_comprehension']['unresolved_units'])

    def test_past_residence_is_not_promoted_to_current(self):
        self.source('Shore Walker lived in Cedar Pool.')
        self.assertFalse(self.answer('Where does Shore Walker live?')['answer_supported'])

    def test_condition_and_quotation_do_not_become_source_assertions(self):
        for i, markup in enumerate(['<p>If the gate opens.</p><p>Shore Walker was seen at Cedar Pool.</p>',
                       '<blockquote>Shore Walker was seen at Cedar Pool.</blockquote>']):
            with self.subTest(markup=markup):
                self.source(markup, ident="CONTROL"+str(i))
                self.assertFalse(self.answer()['answer_supported'])

    def test_partial_legacy_presentation_keeps_uncertainty(self):
        self.source('Shore Walker was seen at Cedar Pool. Shore Walker was seen somewhere before the flood.')
        a = answer_query(self.root, 'Where has Shore Walker been seen?', PROFILES['internal'])
        self.assertFalse(a.legacy()['answer_supported'])
        self.assertIn('Cedar Pool', a.legacy()['text'])

    def test_frozen_matrix_and_original_seals_remain_intact(self):
        from tools.reading_comprehension_replay import run
        directory = Path(__file__).resolve().parents[1]/'evaluation/reading-comprehension-01'
        freeze = json.loads((directory/'FREEZE.json').read_text())
        for name, expected in freeze['files'].items():
            self.assertEqual(hashlib.sha256((directory/name).read_bytes()).hexdigest(), expected)
        self.assertEqual(run(directory/'CASES.json')['failed'], 0)

    def test_unparsed_uncertainty_is_not_part_of_a_location(self):
        self.source('Shore Walker was seen at Cedar Pool perhaps.')
        self.assertFalse(self.answer()['answer_supported'])

    def test_scan_budget_stops_without_a_partial_census(self):
        self.source('Shore Walker was seen at Cedar Pool.')
        with patch.object(comprehension_verify, 'MAX_RECORDS', 0):
            a = self.answer()
        self.assertEqual(a['diagnostic']['code'], 'comprehension_scan_budget')
        self.assertFalse(a['claims'])

    def test_possible_negative_preserves_uncertainty_in_text(self):
        self.source('Shore Walker may not live in Cedar Pool.')
        a = self.answer('Where does Shore Walker live?')
        self.assertFalse(a['answer_supported'])
        self.assertIn('possible', a['text'])
        self.assertIn('negative', a['text'])
        self.assertNotIn('denied', a['text'])

    def test_reported_habitation_is_not_relabeled_presumed(self):
        self.source('Shore Walker is reported to live in Cedar Pool.')
        a = self.answer('Where does Shore Walker live?')
        self.assertTrue(a['answer_supported'])
        self.assertEqual(a['reading_comprehension']['assertions'][0]['modality'], 'reported')
        self.assertNotIn('presumed', a['text'])
        self.source('Shore Walker is REPORTED to live in Cedar Pool.', ident='B')
        self.assertTrue(all(r['modality'] == 'reported' for r in self.answer('Where does Shore Walker live?')['reading_comprehension']['assertions']))

    def test_repeated_counts_are_not_absorbed_into_location_names(self):
        self.source('Shore Walker was seen at Cedar Pool twice once.')
        a = self.answer()
        self.assertFalse(a['answer_supported'])
        self.assertFalse(a['claims'])

    def test_unresolved_diagnostics_share_the_character_budget(self):
        self.source('Shore Walker was seen somewhere '+('beyond the uncharted boundary '*50)+'.')
        a = self.answer(max_chars=1000)
        self.assertEqual(a['diagnostic']['code'], 'reader_budget_exceeded')
        self.assertFalse(a['claims'])
        self.assertNotIn('reading_comprehension', a)


    def test_round_two_matrix_seals_and_projection_contract(self):
        from tools.reading_comprehension_replay import run
        directory = Path(__file__).resolve().parents[1]/'evaluation/reading-comprehension-02'
        freeze = json.loads((directory/'FREEZE.json').read_text())
        for name, expected in freeze['files'].items():
            self.assertEqual(hashlib.sha256((directory/name).read_bytes()).hexdigest(), expected)
        self.assertEqual(run(directory/'CASES.json')['failed'], 0)

    def test_reporter_of_an_event_is_not_automatically_its_observer(self):
        self.source('Tessa Quill reported a sighting of Shore Walker at Cedar Pool.')
        self.assertTrue(self.answer('Who reported seeing Shore Walker?')['answer_supported'])
        self.assertFalse(self.answer('Who saw Shore Walker?')['answer_supported'])

    def test_unknown_actor_pronoun_does_not_resolve_a_who_question(self):
        self.source('She saw Shore Walker at Cedar Pool.')
        self.assertFalse(self.answer('Who saw Shore Walker?')['answer_supported'])

    def test_active_auxiliary_is_not_part_of_an_actor_name(self):
        self.source('Tessa Quill did saw Shore Walker at Cedar Pool.')
        self.assertFalse(self.answer('Who saw Shore Walker?')['answer_supported'])

    def test_count_partial_text_does_not_call_individual_counts_a_total(self):
        self.source('Shore Walker was seen at Cedar Pool twice.')
        self.source('Shore Walker was seen at Willow Field three times.', ident='B')
        a = self.answer('How many times has Shore Walker been seen?')
        self.assertFalse(a['answer_supported'])
        self.assertNotIn('count_total:', a['text'])
        self.assertIn('total is not established', a['text'])

    def test_two_places_share_one_statement_and_one_proof_span(self):
        self.source('Shore Walker was seen at Cedar Pool and near Willow Field.')
        a = self.answer(max_passages=1)
        self.assertTrue(a['answer_supported'])
        self.assertEqual(a['reading_comprehension']['distinct_statements'], 1)
        self.assertEqual(len(a['reading_comprehension']['assertions']), 2)
        self.assertEqual({r['spatial_relation'] for r in a['reading_comprehension']['assertions']}, {'at', 'near'})

    def test_actor_and_observed_subject_make_next_reference_ambiguous(self):
        self.source('Tessa Quill saw Shore Walker at Cedar Pool. It was seen near Willow Field.')
        a = self.answer()
        self.assertFalse(a['answer_supported'])
        self.assertNotIn('Willow Field', {r['location'] for r in a['reading_comprehension']['assertions']})

    def test_projection_witness_budget_and_complete_policy_question(self):
        self.source('Shore Walker is called Reed Guest. Tessa Quill saw Reed Guest at Cedar Pool.')
        self.assertTrue(self.answer('Who saw Shore Walker?')['answer_supported'])
        self.assertFalse(self.answer('Who saw Shore Walker?', max_passages=1)['answer_supported'])
        self.assertFalse(self.answer('Who saw Shore Walker before 1800?')['answer_supported'])

    def test_inner_and_outer_report_negation_never_supplies_a_positive_observer(self):
        for i, body in enumerate(['Tessa Quill did not report that Mira Cove saw Shore Walker at Cedar Pool.',
                                  'Tessa Quill reported that Mira Cove did not see Shore Walker at Cedar Pool.']):
            self.source(body, ident='NEG'+str(i))
        self.assertFalse(self.answer('Who saw Shore Walker?')['answer_supported'])
        self.assertFalse(self.answer()['answer_supported'])

    def test_projection_source_change_discards_roles_and_values(self):
        self.source('Tessa Quill saw Shore Walker at Cedar Pool.')
        original = comprehension_verify.clause
        def change(text):
            result = original(text)
            withdraw(self.root, 'A')
            return result
        with patch.object(comprehension_verify, 'clause', side_effect=change):
            a = self.answer('Who saw Shore Walker?')
        self.assertEqual(a['diagnostic']['code'], 'source_changed')
        self.assertFalse(a['claims'])
        self.assertNotIn('reading_comprehension', a)

    def test_projection_is_bound_to_the_complete_native_question(self):
        from mplpb_combined.provenance_gate import gather
        self.source('Tessa Quill saw Shore Walker at Cedar Pool.')
        gate = gather(self.root, 'Who saw Shore Walker?', PROFILES['internal'], all_eligible=True)
        plan = comprehension.request(gate.question)
        plan['projection'] = 'reporters'
        self.assertEqual(comprehension_verify.check(self.root, gate, plan, 12, 8000, PROFILES['internal'])[1], [])

    def test_missing_projection_field_is_partial_not_a_successful_empty_answer(self):
        self.source('Tessa Quill saw Shore Walker at Cedar Pool. Shore Walker was seen at Willow Field.')
        a = self.answer('Who saw Shore Walker?')
        self.assertFalse(a['answer_supported'])
        self.assertIn('Tessa Quill', a['text'])
        self.assertTrue(a['missing'])



    def test_unparsed_alias_clause_is_not_silently_dropped(self):
        self.source('Shore Walker is called Reed Guest. Reed Guest was seen at Cedar Pool. Reed Guest was seen somewhere before the flood.')
        a = self.answer()
        self.assertFalse(a['answer_supported'])
        self.assertTrue(a['reading_comprehension']['unresolved_units'])

    def test_unparsed_adjacent_reference_keeps_the_inventory_partial(self):
        self.source('Shore Walker was seen at Cedar Pool. It was seen somewhere before the flood.')
        a = self.answer()
        self.assertFalse(a['answer_supported'])
        self.assertTrue(a['reading_comprehension']['unresolved_units'])



    def test_projection_text_preserves_alleged_source_qualification(self):
        self.source('Shore Walker was allegedly seen near Reed Lake by Mira Cove.')
        a = self.answer('Who saw Shore Walker?')
        self.assertTrue(a['answer_supported'])
        self.assertIn('allegedly', a['text'])
        self.assertIn('Mira Cove', a['text'])



    def test_approximate_count_operators_cannot_hide_in_location_names(self):
        for i, qualifier in enumerate(['around', 'roughly', 'nearly', 'just under']):
            with self.subTest(qualifier=qualifier):
                self.source('Shore Walker was seen near Reed Lake '+qualifier+' three times.', ident='APPROX'+str(i))
                self.assertFalse(self.answer('How many times has Shore Walker been seen?')['answer_supported'])


if __name__ == '__main__':
    unittest.main()
