"""Held-candidate notices are attributed review pointers, never authority."""
import tempfile,unittest
from pathlib import Path
from mplpb_combined.ledger import write,withdraw
from mplpb_answers.arachne import question_map,check_map

class HeldNoticeTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
 def record(self,ident,name='Operation Juniper',status='Approved',date='2026-04-02',reason=None,**kw):
  fields=[f'Name: {name}',f'Deployment status: {status}']
  if date:fields.append(f'Decision date: {date}.')
  if reason:fields.append(f'Hold reason: {reason}')
  return write(self.root,doc_id=ident,title='Decision record',scope='Operation Juniper deployment status',body='\n\n'.join(fields),**kw)
 def test_approval_has_pinned_held_candidate_and_reason_without_rewrite(self):
  approval=self.record('APPROVAL');held=self.record('HOLD',status='Held',date='2026-04-11',reason='Awaiting fire inspection.')
  before={p:p.read_bytes() for p in self.root.rglob('*.html')};m=question_map(self.root)
  notices=m['review_notices'];self.assertEqual(len(notices),1);n=notices[0]
  self.assertEqual(n['kind'],'held_candidate');self.assertEqual(n['approval']['source_id'],approval.id);self.assertEqual(n['candidate']['source_id'],held.id)
  self.assertEqual(n['chronology']['relation'],'candidate_later');self.assertEqual(n['reason']['state'],'source_stated');self.assertIn('fire inspection',n['reason']['value'])
  self.assertFalse(n['execution_authorized']);self.assertFalse(n['source_status_changed']);self.assertEqual(m['annotations'][approval.id],[n])
  self.assertTrue(check_map(self.root,m));self.assertEqual(before,{p:p.read_bytes() for p in before})
 def test_missing_reason_and_nonlater_dates_do_not_get_invented_or_hide_hold(self):
  self.record('APPROVAL',date='2026-04-11');self.record('OLD-HOLD',status='Held',date='2026-04-02')
  n=question_map(self.root)['review_notices'][0];self.assertEqual(n['reason']['state'],'not_stated');self.assertEqual(n['chronology']['relation'],'candidate_earlier')
 def test_multiple_holds_stay_candidates_and_undated_is_unknown(self):
  self.record('APPROVAL');self.record('HOLD-ONE',status='Held',date=None);self.record('HOLD-TWO',status='Held',date='2026-04-11')
  ns=question_map(self.root)['review_notices'];self.assertEqual(len(ns),2);self.assertEqual({n['chronology']['relation'] for n in ns},{'unknown','candidate_later'});self.assertTrue(all(n['review_required'] for n in ns))
 def test_different_subject_or_conditional_status_does_not_attach(self):
  self.record('APPROVAL');self.record('OTHER',name='Operation Cedar',status='Held');self.record('CONDITIONAL',status='Held if inspection fails')
  self.assertEqual(question_map(self.root)['review_notices'],[])
 def test_retired_changed_and_external_sources_do_not_attach(self):
  from mplpb_combined.reader import PROFILES
  self.record('APPROVAL');held=self.record('HOLD',status='Held');m=question_map(self.root);self.assertEqual(len(m['review_notices']),1)
  withdraw(self.root,held.id);self.assertFalse(check_map(self.root,m));self.assertEqual(question_map(self.root)['review_notices'],[])
  self.record('OTHER-HOLD',status='Held');self.assertEqual(question_map(self.root,profile=PROFILES['external'])['review_notices'],[])
 def test_forged_notice_is_not_a_current_map(self):
  self.record('APPROVAL');self.record('HOLD',status='Held');m=question_map(self.root);m['review_notices'][0]['execution_authorized']=True;self.assertFalse(check_map(self.root,m))
 def test_quoted_qualified_and_multiple_names_do_not_bind(self):
  self.record('APPROVAL')
  write(self.root,doc_id='QUOTE',title='Quoted report',scope='Operation Juniper deployment status',body_html='<blockquote>Name: Operation Juniper\n\nDeployment status: Held</blockquote>')
  write(self.root,doc_id='NAMES',title='Ambiguous names',scope='Operation Juniper deployment status',body='Name: Operation Juniper\n\nName: Operation Cedar\n\nDeployment status: Held')
  self.assertEqual(question_map(self.root)['review_notices'],[])
 def test_date_role_is_not_authority_and_invalid_date_stays_unknown(self):
  self.record('APPROVAL');self.record('HOLD',status='Held',date='2026-13-40',reason='Review requested.')
  n=question_map(self.root)['review_notices'][0];self.assertEqual(n['chronology']['relation'],'unknown');self.assertTrue(n['review_required']);self.assertFalse(n['execution_authorized'])
 def test_source_change_during_notice_check_withholds_all_notices(self):
  from unittest.mock import patch
  import mplpb_answers.arachne as module
  self.record('APPROVAL');held=self.record('HOLD',status='Held');original=module.held_notices
  def changed(*args):
   result=original(*args);withdraw(self.root,held.id);return result
  with patch.object(module,'held_notices',changed):m=question_map(self.root)
  self.assertEqual(m['status'],'source_changed');self.assertEqual(m['review_notices'],[]);self.assertEqual(m['annotations'],{})
