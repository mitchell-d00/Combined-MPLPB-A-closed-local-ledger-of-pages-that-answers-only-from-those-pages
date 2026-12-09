"""Frozen T3 sandbox controls; authored development evidence, not a blind study."""
import hashlib
import html
import json
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from mplpb_answers.pipeline import answer_query
from mplpb_answers import field_aliases
from mplpb_combined import ledger
from mplpb_combined.reader import PROFILES

Q = 'Where do things stand with record DOC-0001?'
CASES = [
 ('canonical', 'What is the current status for record DOC-0001?', 'Current Status: Pending review.', True, {}),
 ('known_tell', 'Tell me the current status listed on record DOC-0001.', 'Current Status: Pending review.', True, {}),
 ('original_miss', Q, 'Current Status: Pending review.', True, {}),
 ('independent_record', 'Where do things stand with record LEAF-82?', 'Current Status: Awaiting inspection.', True, {'ident':'LEAF-82'}),
 ('case_spacing', 'where do things stand with record DOC-0001?', 'Current Status: Pending review.', True, {}),
 ('temporal', 'Where do things stand with record DOC-0001 as of yesterday?', 'Current Status: Pending review.', False, {}),
 ('stage', 'What stage is record DOC-0001 at?', 'Current Status: Pending review.', False, {}),
 ('additional_request', 'Where do things stand with record DOC-0001 and who approved it?', 'Current Status: Pending review.', False, {}),
 ('missing_id', 'Where do things stand?', 'Current Status: Pending review.', False, {}),
 ('wrong_id', 'Where do things stand with record DOC-9999?', 'Current Status: Pending review.', False, {}),
 ('missing_field', Q, 'Court Disposition: Deferred.', False, {}),
 ('alias_only', Q, 'Present Status: Pending review.', False, {}),
 ('ambiguous_labels', Q, 'Current Status: Pending review.\nPresent Status: Approved.', False, {}),
 ('duplicate_label', Q, 'Current Status: Pending review.\nCurrent Status: Approved.', False, {}),
 ('two_sources', Q, 'Current Status: Pending review.', False, {'second':True}),
 ('retired', Q, 'Current Status: Pending review.', False, {'retired':True}),
 ('tampered', Q, 'Current Status: Pending review.', False, {'tampered':True}),
 ('external_block', Q, 'Current Status: Pending review.', False, {'external_block':True}),
 ('original_policy', Q, 'Current Status: Pending review.', False, {'not_for':'things stand'}),
 ('source_change', Q, 'Current Status: Pending review.', False, {'race':True}),
]

def witnesses(contract):
 return [(c['text'], [(s.get('source_id'),s.get('hash'),s.get('body_start'),s.get('body_end'),s.get('quote')) for s in c.get('citations',[])]) for c in contract.get('claims',[])]

def run():
 rows=[]
 for name, question, body, expected, opts in CASES:
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);ident=opts.get('ident','DOC-0001')
   rec=ledger.write(root, doc_id=ident, title='Synthetic diagnostic control', scope='sandbox record', body_html='<pre>'+html.escape(body)+'</pre>', origin='human', external='no' if opts.get('external_block') else 'yes', not_for=opts.get('not_for',''))
   if opts.get('second'):
    ledger.write(root,doc_id='OTHER',title='Second declaration',scope='sandbox record',body_html='<pre>Record-ID: DOC-0001\nCurrent Status: Approved.</pre>',origin='human')
   if opts.get('retired'):ledger.withdraw(root,ident)
   if opts.get('tampered'):
    p=root/rec.path;p.write_text(p.read_text().replace('Pending review.','Approved.'))
   kw={'profile':PROFILES['external']} if opts.get('external_block') else {}
   if opts.get('race'):
    original=field_aliases.resolve
    def changed(*a,**k):
     result=original(*a,**k)
     ledger.write(root,doc_id='OTHER',title='Intervening source',scope='sandbox record',body_html='<pre>Record-ID: DOC-0001\nCurrent Status: Approved.</pre>',origin='human')
     return result
    with patch.object(field_aliases,'resolve',side_effect=changed):contract=answer_query(root,question,**kw).contract
   else:contract=answer_query(root,question,**kw).contract
   canonical=None;equivalent=None
   if expected:
    canonical=answer_query(root,f'What is the current status for record {ident}?',**kw).contract
    equivalent=witnesses(contract)==witnesses(canonical) and bool(contract.get('claims'))
   passed=contract['answer_supported']==expected and (not expected or equivalent) and (expected or not contract['claims'])
   if name=='source_change':passed=passed and contract['diagnostic']['code']=='source_changed'
   rows.append({'case':name,'question':question,'body':body,'options':opts,'expected_supported':expected,'passed':passed,'same_canonical_witnesses':equivalent,'contract':contract,'canonical_control':canonical})
 source=Path(__import__('mplpb_answers').__file__).parent
 result={'recorded_utc':datetime.now(timezone.utc).isoformat(),'python':sys.version,'scope':'Authored sandbox contrasts; expected repair positives intentionally fail on baseline.','source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(source.glob('*.py'))},'cases':rows,'passed':sum(r['passed'] for r in rows),'total':len(rows)}
 Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({'passed':result['passed'],'total':len(rows),'failures':[{k:r[k] for k in ['case','expected_supported','same_canonical_witnesses']}|{'actual':r['contract']['answer_supported'],'diagnostic':r['contract']['diagnostic']['code']} for r in rows if not r['passed']]}))
if __name__=='__main__':run()
