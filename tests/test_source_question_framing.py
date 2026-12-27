"""Whole-query source framing: regression plus source-state/obligation contrasts."""
from pathlib import Path
import tempfile,unittest
from mplpb_combined.ledger import write,withdraw
from mplpb_combined.reader import PROFILES
from mplpb_answers.pipeline import answer_query
PREFIXES=('Using only the supplied record, ','According to this source, ','Based only on the provided sources, ')
class SourceFramingTests(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
 def tearDown(self):self.tmp.cleanup()
 def source(self,body,**kw):return write(self.root,doc_id=kw.pop('doc_id','PAGE-1'),title='Source',scope='documentary evidence',origin='machine',external='yes',body_html=body,**kw)
 def ask(self,q,**kw):return answer_query(self.root,q,PROFILES['internal'],**kw).contract
 def test_same_source_proposition_across_prefixes(self):
  samples=[('<p>Una Pell owns Red Alder Workshop.</p>','Who owns Red Alder Workshop?'),('<p>Reed Hollow is a public garden.</p>','What kind of place is Reed Hollow?'),('<p>Name: Ash Hall</p><p>Opening time: 07:20</p>','When does Ash Hall open?'),('<p>The delta notebook was written on June 11, 1872.</p>','When was the delta notebook written?'),('<p>Una Pell said that Ivo Cedar wrote the delta notebook.</p>','What does Una Pell report about whether Ivo Cedar wrote the delta notebook?'),('<p>Una Pell instructed the marsh team to inspect the eastern beacon.</p>','What did Una Pell instruct the marsh team to do concerning the eastern beacon?')]
  for number,(body,question) in enumerate(samples):
   self.source(body,doc_id='SOURCE-'+str(number))
   for prefix in PREFIXES:
    with self.subTest(question=question,prefix=prefix):
     q=prefix+question[0].lower()+question[1:];a=self.ask(q);self.assertTrue(a['answer_supported'],a['diagnostic']);self.assertEqual(a['question'],q);self.assertTrue(a['claims']);self.assertFalse(a['verification']['truth_verified'])
 def test_whole_question_policy_is_not_replaced(self):
  self.source('<p>Una Pell owns Red Alder Workshop.</p>',not_for='supplied')
  self.assertTrue(self.ask('Who owns Red Alder Workshop?')['answer_supported'])
  a=self.ask('Using only the supplied record, who owns Red Alder Workshop?');self.assertFalse(a['answer_supported']);self.assertEqual(a['claims'],[])
 def test_conditions_named_attributions_and_extra_obligations_survive(self):
  self.source('<p>Una Pell owns Red Alder Workshop.</p>')
  for q in ['If approved, using only the supplied record, who owns Red Alder Workshop?','Using only the supplied record, who owns Red Alder Workshop if the permit is approved?','According to Basil Rowan, who owns Red Alder Workshop?','Using only the supplied record, who owns Red Alder Workshop and who independently verified it?','Using only the supplied record before June 1, who owns Red Alder Workshop?']:
   with self.subTest(question=q):self.assertFalse(self.ask(q)['answer_supported'])
 def test_source_state_negation_and_quoted_scope(self):
  for number,body in enumerate(['<p>Una Pell does not own Red Alder Workshop.</p>','<blockquote><p>Una Pell owns Red Alder Workshop.</p></blockquote>','<p>If the permit is approved.</p><p>Una Pell owns Red Alder Workshop.</p>']):
   with tempfile.TemporaryDirectory() as d:
    write(Path(d),doc_id='ONE',title='Source',scope='source',body_html=body,origin='machine',external='yes')
    for prefix in PREFIXES:self.assertFalse(answer_query(Path(d),prefix+'who owns Red Alder Workshop?').contract['answer_supported'])
  r=self.source('<p>Una Pell owns Red Alder Workshop.</p>');withdraw(self.root,r.id)
  self.assertFalse(self.ask(PREFIXES[0]+'who owns Red Alder Workshop?')['answer_supported'])
 def test_corrupt_changed_actor_and_conflict_do_not_gain_support(self):
  r=self.source('<p>Una Pell owns Red Alder Workshop.</p>');p=self.root/r.path;p.write_bytes(p.read_bytes().replace(b'Una Pell',b'Other One'))
  self.assertFalse(self.ask(PREFIXES[0]+'who owns Red Alder Workshop?')['answer_supported'])
  with tempfile.TemporaryDirectory() as d:
   root=Path(d)
   for ident,who in [('ONE','Una Pell'),('TWO','Basil Rowan')]:write(root,doc_id=ident,title='Source',scope='source',body_html='<p>'+who+' owns Red Alder Workshop.</p>',origin='machine')
   self.assertFalse(answer_query(root,PREFIXES[0]+'who owns Red Alder Workshop?').contract['answer_supported'])
 def test_conditional_clock_is_not_reinterpreted_as_definite_opening(self):
  self.source('<p>Name: Ash Hall</p><p>Opening time: 07:20 only if approved</p>')
  for prefix in ('',)+PREFIXES:
   q=prefix+('When' if not prefix else 'when')+' does Ash Hall open?'
   with self.subTest(question=q):self.assertFalse(self.ask(q)['answer_supported']);self.assertEqual(self.ask(q)['claims'],[])
 def test_unconditional_textual_time_and_explicit_raw_fields_survive(self):
  self.source('<p>Name: Moss Hall</p><p>Opening time: noon</p>')
  self.assertTrue(self.ask('When does Moss Hall open?')['answer_supported'])
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);write(root,doc_id='CLOCK-1',title='Source',scope='source',body_html='<p>Name: Moss Hall</p><p>Opening time: 07:20 only if approved</p>',origin='machine')
   result=answer_query(root,'What is the opening time for record CLOCK-1?').contract
   self.assertTrue(result['answer_supported']);self.assertIn('only if approved',result['text'])
 def test_citation_budget_and_source_profile_still_apply(self):
  self.source('<p>Name: Ash Hall</p><p>Opening time: 07:20</p>')
  q=PREFIXES[0]+'when does Ash Hall open?';self.assertFalse(self.ask(q,max_passages=1)['answer_supported'])
  self.assertFalse(answer_query(self.root,q,PROFILES['external']).contract['answer_supported'])
if __name__=='__main__':unittest.main()
