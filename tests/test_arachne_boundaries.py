"""Additional post-candidate contrasts retained separately from the prospective first set."""
import html,tempfile,unittest
from pathlib import Path
from mplpb_combined.ledger import write
from mplpb_answers.pipeline import answer_query

class ArachneBoundaryTests(unittest.TestCase):
 def test_long_counter_field_is_not_silently_dropped(self):
  with tempfile.TemporaryDirectory() as root:
   body='Name: River Lantern Hall. Opening time: 08:35. Opening time: '+('unresolved conditions remain '*30)+'.'
   write(root,doc_id='LONG-COUNTER',title='Counter',scope='River Lantern Hall hours',body_html='<p>'+html.escape(body)+'</p>')
   a=answer_query(root,'What time does River Lantern Hall open?').contract
   self.assertFalse(a['answer_supported'])
 def test_unmatched_inspection_question_still_maps_eligible_sources(self):
  from mplpb_answers.arachne import question_map
  with tempfile.TemporaryDirectory() as root:
   write(root,doc_id='MAP-SOURCE',title='Hours',scope='River Lantern Hall hours',body='Name: River Lantern Hall\n\nOpening time: 08:35.')
   for q in ['What can I ask?','?','']:
    with self.subTest(q=q):self.assertTrue(question_map(root,q)['question_families'])

 def test_inline_name_abbreviations_and_decimal_fragments_do_not_become_entities(self):
  cases=[('Dr. River Lantern Hall','Dr'),('River St. Lantern Hall','River St'),('A. River Lantern Hall','A'),('Node.js Archive','Node'),('Sector 3.2 Signal Hall','Sector 3')]
  for declared,fragment in cases:
   with self.subTest(declared=declared),tempfile.TemporaryDirectory() as root:
    write(root,doc_id='NAME-BOUNDARY',title='Name boundary',scope=declared+' hours',body_html='<p>'+html.escape('Name: '+declared+'. Opening time: 08:35.')+'</p>')
    self.assertFalse(answer_query(root,'What time does '+fragment+' open?').contract['answer_supported'])
