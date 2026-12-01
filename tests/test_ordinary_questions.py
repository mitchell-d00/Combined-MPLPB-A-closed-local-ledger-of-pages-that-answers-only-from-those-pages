"""Native regressions: full question obligations and source scope survive aliases."""
import tempfile,unittest
from pathlib import Path
from mplpb_combined.ledger import write
from mplpb_combined.reader import PROFILES
from mplpb_answers.pipeline import answer_query
from mplpb_answers.support import supported_answer

class OrdinaryQuestionTests(unittest.TestCase):
    def setUp(self):self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
    def tearDown(self):self.temp.cleanup()
    def source(self,body,ident='PAGE-1',**kw):
        return write(self.root,doc_id=ident,title='Source',scope='documentary evidence',origin='machine',external='yes',body_html=body,**kw)
    def answer(self,q):return answer_query(self.root,q,PROFILES['internal']).contract
    def test_owner_syntax_preserves_the_entity(self):
        self.source('<p>Cloud Finch Workshop is owned by Lira Snow.</p>')
        a=self.answer('Who does Cloud Finch Workshop belong to?');self.assertTrue(a['answer_supported']);self.assertEqual(a['claims'][0]['citations'][0]['quote'],'Cloud Finch Workshop is owned by Lira Snow.')
        self.assertFalse(self.answer('Who does Other Workshop belong to?')['answer_supported'])
    def test_description_confirmation_keeps_requested_value(self):
        self.source('<p>Elm Reach is a public garden.</p>')
        self.assertTrue(self.answer('Is Elm Reach a public garden?')['answer_supported'])
        self.assertFalse(self.answer('Is Elm Reach a railway station?')['answer_supported'])
    def test_standalone_only_if_is_not_erased(self):
        self.source('<p>Only if the permit is approved.</p><p>Lira Snow owns Cloud Finch Workshop.</p>')
        a=self.answer('Who does Cloud Finch Workshop belong to?');self.assertFalse(a['answer_supported']);self.assertEqual(a['claims'],[])
    def test_long_restriction_heads_remain_scoped(self):
        for number,head in enumerate(['Only if','Provided that','Subject to']):
            entity='Cloud Finch Workshop '+str(number)
            condition=head+' the permit is valid'+(' and the gate is clear'*50)+'.'
            self.source('<p>'+condition+'</p><p>Lira Snow owns '+entity+'.</p>',ident='GUARD-'+str(number))
            self.assertFalse(self.answer('Who does '+entity+' belong to?')['answer_supported'])
    def test_quoted_condition_does_not_govern_outer_fact(self):
        self.source('<blockquote><p>Only if the permit is valid.</p></blockquote><p>Lira Snow owns Cloud Finch Workshop.</p>')
        self.assertTrue(self.answer('Who does Cloud Finch Workshop belong to?')['answer_supported'])
    def test_fictional_display_title_preserves_literal_conflict(self):
        write(self.root,doc_id='ONE',title='Public fictional collection',scope='documentary evidence',body='Lira Snow owns Cloud Finch Workshop.')
        self.assertTrue(self.answer('Who does Cloud Finch Workshop belong to?')['answer_supported'])
        write(self.root,doc_id='TWO',title='Public fictional collection',scope='documentary evidence',body='Lira Snow does not own Cloud Finch Workshop.')
        self.assertEqual(self.answer('Who does Cloud Finch Workshop belong to?')['kind'],'conflict')
    def test_display_title_exception_keeps_hypothetical_and_body_scope(self):
        write(self.root,doc_id='ONE',title='Hypothetical fictional collection',scope='documentary evidence',body='Lira Snow owns Cloud Finch Workshop.')
        self.assertFalse(self.answer('Who does Cloud Finch Workshop belong to?')['answer_supported'])
    def test_missing_title_metadata_cannot_exempt_a_fictional_body_heading(self):
        from types import SimpleNamespace
        from mplpb_answers.support import statement_support
        record=SimpleNamespace(body_html='<h1>Fictional claims</h1><p>Elm Reach is a public garden.</p>')
        self.assertEqual(statement_support('What is Elm Reach?',record)['status'],'unsupported')
    def test_quotation_is_not_an_unqualified_owner(self):
        self.source('<blockquote><p>Lira Snow owns Cloud Finch Workshop.</p></blockquote>')
        self.assertFalse(self.answer('Who owns Cloud Finch Workshop?')['answer_supported'])
    def test_policy_sees_the_entire_original_question(self):
        self.source('<p>Lira Snow owns Cloud Finch Workshop.</p>',not_for='belong')
        q='Who does Cloud Finch Workshop belong to?'
        self.assertNotEqual(supported_answer(self.root,q,PROFILES['internal']).kind,'return')
        self.assertEqual(self.answer(q)['claims'],[])
    def test_instruction_keeps_recipient_and_execution_separate(self):
        self.source('<p>Lira Snow instructed the field team to inspect the eastern bridge.</p>')
        self.assertTrue(self.answer('What did Lira Snow instruct the field team to do concerning the eastern bridge?')['answer_supported'])
        self.assertFalse(self.answer('What did Lira Snow instruct the inland team to do concerning the eastern bridge?')['answer_supported'])
        self.assertFalse(self.answer('Did the field team inspect the eastern bridge?')['answer_supported'])
    def test_reporting_denial_is_not_a_falsity_claim(self):
        self.source('<p>Lira Snow did not say that Arlo Penn wrote the ridge register.</p>')
        a=self.answer('What did Lira Snow not say about Arlo Penn writing the ridge register?');self.assertTrue(a['answer_supported']);p=a['claims'][0]['proposition'];self.assertTrue(p['outer_negative']);self.assertIsNone(p['inner_negative']);self.assertFalse(p['actual_authorship_established'])
        self.assertFalse(self.answer('Did Lira Snow say something false about Arlo Penn writing the ridge register?')['answer_supported'])
    def test_opening_time_requires_named_body_fields_and_keeps_conflicts(self):
        self.source('<p>Name: Elm Reach Office</p><p>Opening time: 08:45</p>')
        a=self.answer('When does Elm Reach Office open?');self.assertTrue(a['answer_supported']);self.assertEqual(len(a['claims'][0]['citations']),2)
        self.source('<p>Name: Elm Reach Office</p><p>Opening time: 09:10</p>',ident='PAGE-2')
        a=self.answer('When does Elm Reach Office open?');self.assertFalse(a['answer_supported']);self.assertEqual(a['kind'],'conflict')
    def test_opening_time_phrasings_prove_exact_plain_text_fields(self):
        write(self.root, title='Office hours', scope='opening hours',
              body='Name: Elm Reach Office\n\nOpening time: 08:45.')
        for question in (
            'What time does Elm Reach Office open?',
            'What is the opening time of Elm Reach Office?',
            "What's the opening time for Elm Reach Office?",
            'Could you tell me when Elm Reach Office opens?',
        ):
            with self.subTest(question=question):
                result = self.answer(question)
                self.assertTrue(result['answer_supported'], result['diagnostic'])
                self.assertEqual(result['question'], question)
                self.assertEqual(
                    [(cite['source_id'], cite['quote']) for cite in result['claims'][0]['citations']],
                    [('DOC-0001', 'Name: Elm Reach Office'), ('DOC-0001', 'Opening time: 08:45.')],
                )
        for question in (
            'What is the opening time for Hazel Office?',
            'What is the opening time for Elm Reach Office on Sundays?',
            'What is the opening time for Elm Reach Office if the permit is approved?',
            'What are the opening hours for Elm Reach Office?',
        ):
            with self.subTest(question=question):
                self.assertFalse(self.answer(question)['answer_supported'])
    def test_opening_time_title_does_not_bind_an_unnamed_body(self):
        write(self.root, title='Elm Reach Office', scope='Elm Reach Office hours',
              body='Opening time: 08:45.')
        result = self.answer('What is the opening time for Elm Reach Office?')
        self.assertFalse(result['answer_supported'])
        self.assertEqual(result['claims'], [])
    def test_opening_time_preserves_explicit_nominal_witness(self):
        self.source('<p>The opening time for Elm Reach Office is 08:45.</p>')
        result = self.answer('What is the opening time for Elm Reach Office?')
        self.assertTrue(result['answer_supported'], result['diagnostic'])
        self.assertEqual(result['claims'][0]['citations'][0]['quote'],
                         'The opening time for Elm Reach Office is 08:45.')
    def test_ticketed_admission_uses_the_named_source_and_exact_window(self):
        self.source('<p>Name: Juniper Gallery</p>'
                    '<p>Ticketed visitors are admitted from 11:30 to 17:00.</p>')
        for question in ('When can I enter Juniper Gallery?',
                         'From what time can visitors enter Juniper Gallery?'):
            with self.subTest(question=question):
                result = self.answer(question)
                self.assertEqual(result['question'], question)
                self.assertTrue(result['answer_supported'], result['diagnostic'])
                self.assertEqual([cite['quote'] for cite in result['claims'][0]['citations']],
                                 ['Name: Juniper Gallery',
                                  'Ticketed visitors are admitted from 11:30 to 17:00.'])
        qualified = self.answer('From what time can visitors enter Juniper Gallery on Thursdays?')
        self.assertEqual(qualified['diagnostic']['code'], 'interpretation_unsupported')
        self.assertEqual(qualified['claims'], [])
        other = self.answer('When can I enter Linden Studio?')
        self.assertEqual(other['diagnostic']['code'], 'evidence_not_established')
        self.assertEqual(other['claims'], [])

    def test_ticketed_admission_withholds_unresolved_source_scope(self):
        question = 'When can I enter Juniper Gallery?'
        name = '<p>Name: Juniper Gallery</p>'
        hours = '<p>Ticketed visitors are admitted from 11:30 to 17:00.</p>'
        for statement in (
            '<blockquote>' + hours + '</blockquote>',
            '<p>Only if the hall is clear.</p>' + hours,
            '<p>Suppose this rule is in force.</p>' + hours,
            '<p>Ticketed visitors are admitted from 17:00 to 11:30.</p>',
            '<p>Ticketed visitors are not admitted from 11:30 to 17:00.</p>',
            hours + '<p>Name: Linden Studio</p>',
        ):
            with self.subTest(statement=statement), tempfile.TemporaryDirectory() as work:
                write(Path(work), title='Source', scope='visitor admission', body_html=name + statement)
                result = answer_query(Path(work), question, PROFILES['internal']).contract
                self.assertFalse(result['answer_supported'])
                self.assertEqual(result['claims'], [])

    def test_extra_obligations_and_time_scope_do_not_disappear(self):
        self.source('<p>Lira Snow owns Cloud Finch Workshop.</p>')
        for q in ['Who does Cloud Finch Workshop belong to and who operates it?','Who does Cloud Finch Workshop belong to before June 8?']:
            with self.subTest(q=q):self.assertFalse(self.answer(q)['answer_supported'])
if __name__=='__main__':unittest.main()
