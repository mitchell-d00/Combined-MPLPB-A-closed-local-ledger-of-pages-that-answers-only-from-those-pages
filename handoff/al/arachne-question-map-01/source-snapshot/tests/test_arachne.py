"""Bounded source/question mapping and inline witness contrasts; not independent evaluation."""
import hashlib,html,json,tempfile,unittest
from pathlib import Path
from mplpb_combined.ledger import write,revise
from mplpb_answers.pipeline import answer_query
from mplpb_answers.body_text import body_text

class ArachneTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
 def source(self,body,**kw):
  return write(self.root,doc_id='LANTERN-1',title='Glasshouse source',scope='Copper Signal Tower hours',body_html='<p>'+html.escape(body)+'</p>',**kw)
 def ask(self,**kw):return answer_query(self.root,'What time does Copper Signal Tower open?',**kw).contract
 def test_delimiters_and_long_inspection_preserve_source_spans(self):
  for sep in ['. ','.','; ',';\t','.\n']:
   for amount in [0,1300,19000]:
    with self.subTest(separator=sep,length=amount),tempfile.TemporaryDirectory() as tmp:
     body='Name: Copper Signal Tower'+sep+('The shelving is routinely inspected. '*(amount//36))+'Opening time: 06:45.'
     rec=write(tmp,doc_id='BEACON-8',title='Beacon',scope='Copper Signal Tower hours',body_html='<p>'+html.escape(body)+'</p>')
     path=Path(tmp)/rec.path;before=path.read_bytes();a=answer_query(tmp,'What time does Copper Signal Tower open?').contract
     self.assertTrue(a['answer_supported'],a['diagnostic']);self.assertIn('06:45',a['text']);self.assertEqual(before,path.read_bytes())
     projected=body_text(rec.body_html)
     for claim in a['claims']:
      for cite in claim['citations']:self.assertEqual(projected[cite['body_start']:cite['body_end']],cite['quote'])
 def test_no_whitespace_only_boundary_or_qualification_laundering(self):
  bodies=[
   'Name: Copper Signal Tower Opening time: 06:45.',
   'Name: Other Signal Tower. Opening time: 06:45.',
   'Name: Copper Signal Tower. Name: Other Signal Tower. Opening time: 06:45.',
   'Name: Copper Signal Tower. Opening time: 06:45. Opening time: 09:10.',
   'Name: Copper Signal Tower. Opening time: not 06:45.',
   'Name: Copper Signal Tower. Opening time: 06:45 if approved.',
   'Name: Copper Signal Tower. Location: west gate.',
   'The clerk reported: Name: Copper Signal Tower. Opening time: 06:45.',
  ]
  for i,body in enumerate(bodies):
   with self.subTest(i=i),tempfile.TemporaryDirectory() as tmp:
    write(tmp,doc_id='CONTROL',title='Control',scope='Copper Signal Tower hours',body_html='<p>'+html.escape(body)+'</p>')
    self.assertFalse(answer_query(tmp,'What time does Copper Signal Tower open?').contract['answer_supported'])
 def test_quoted_inline_fields_withhold(self):
  write(self.root,doc_id='QUOTE',title='Quotation',scope='Copper Signal Tower hours',body_html='<blockquote>Name: Copper Signal Tower. Opening time: 06:45.</blockquote>')
  self.assertFalse(self.ask()['answer_supported'])
 def test_atomic_witness_budget_and_changed_source(self):
  rec=self.source('Name: Copper Signal Tower. Opening time: 06:45.')
  self.assertFalse(self.ask(max_passages=1)['answer_supported'])
  p=self.root/rec.path;p.write_text(p.read_text().replace('06:45','09:10'))
  self.assertFalse(self.ask()['answer_supported'])
 def test_map_is_proposal_only_and_freshness_bound(self):
  from mplpb_answers.arachne import question_map,check_map
  rec=self.source('Name: Copper Signal Tower. Decision date: 2026-12-09. Opening time: 06:45.')
  plan=question_map(self.root,question='What time does Copper Signal Tower open?')
  self.assertFalse(plan['answer_supported']);self.assertFalse(plan['truth_verified']);self.assertFalse(plan['execution_authorized'])
  self.assertTrue(check_map(self.root,plan));self.assertTrue(plan['question_families']);self.assertTrue(plan['fields'])
  body=body_text(rec.body_html)
  for field in plan['fields']:
   s=field['source'];self.assertEqual(body[s['body_start']:s['body_end']],s['quote'])
   self.assertEqual(s['raw_file_sha256'],hashlib.sha256((self.root/rec.path).read_bytes()).hexdigest())
  revise(self.root,rec.id,body='Name: Copper Signal Tower\n\nOpening time: 07:31.')
  self.assertFalse(check_map(self.root,plan));self.assertTrue(check_map(self.root,question_map(self.root)))
 def test_profile_and_date_parser_bounds(self):
  from mplpb_answers.arachne import question_map
  from mplpb_combined.reader import PROFILES
  from mplpb_answers.d6 import recorded_date
  self.source('Name: Copper Signal Tower. Opening time: 06:45.')
  self.assertFalse(question_map(self.root,profile=PROFILES['external'])['fields'])
  for value in ['2024-02-28.','March 1, 2024.','2026-12-01.']:self.assertIsNotNone(recorded_date(value))
  for value in ['2026-02-29.','about 2026-12-01.','2026-12-01. 2026-12-09.','2026.','2026-12-01T09:00:00.']:self.assertIsNone(recorded_date(value))
