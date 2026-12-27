"""Prepare frozen synthetic BB ledgers, then retain complete negative-case results."""
from pathlib import Path
import argparse,collections,hashlib,html,json,shutil,sys,datetime

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory(p):return {str(q.relative_to(p)):sha(q) for q in sorted(p.rglob('*')) if q.is_file()}
def save(p,v):
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
def prepare(home,implementation):
 sys.path.insert(0,str(implementation));from mplpb_combined.ledger import write,withdraw
 import csv
 fixtures=home/'fixtures';assert not fixtures.exists();fixtures.mkdir()
 rows=list(csv.DictReader((home/'package/fixtures.csv').open()))
 for row in rows:
  rid=row['record_id'];body='Record-ID: '+rid+'\n'+'\n'.join(k+': '+row[k.lower().replace(' ','_')] for k in ['Current Status','Relation Type','To Object'])
  root=fixtures/'base'/rid
  write(root,doc_id='SYN-'+rid,title='Synthetic anonymous fixture',scope='generated expansion test-only content',body_html='<pre>'+html.escape(body)+'</pre>',origin='machine',when='2026-12-27T00:00Z')
  for control in ['withdrawn','corrupt','competing']:
   dest=fixtures/control/rid;shutil.copytree(root,dest)
   if control=='withdrawn':withdraw(dest,'SYN-'+rid,when='2026-12-27T01:00Z')
   elif control=='corrupt':
    page=next(dest.glob('*.html'));raw=page.read_bytes();old=row['current_status'].encode();assert old in raw;page.write_bytes(raw.replace(old,b'STATE-Z',1))
   else:
    other=body.replace('Current Status: '+row['current_status'],'Current Status: STATE-Z')
    write(dest,doc_id='OTHER-'+rid,title='Competing synthetic fixture',scope='generated expansion test-only content',body_html='<pre>'+html.escape(other)+'</pre>',origin='machine',when='2026-12-27T00:00Z')
 save(home/'FIXTURE_SEAL.json',{'files':inventory(fixtures),'records':len(rows),'preparing_native_pin':'38231020084305c9c4b66344fe8a159150b2b739','scope':'Source file construction only; no native answer query was run during preparation.'})

def negatives(home,implementation,output):
 sys.path.insert(0,str(implementation));from mplpb_answers.pipeline import answer_query
 from mplpb_combined.reader import PROFILES
 from mplpb_combined.ledger import Ledger
 from mplpb_combined.provenance_gate import gather
 from mplpb_answers.body_text import body_text
 before=inventory(home/'fixtures');plan=json.loads((home/'negative-plan.json').read_text());rows=[]
 for number,item in enumerate(plan['cases'],1):
  control=item['control'];root=home/'fixtures'/(control if control in ['withdrawn','corrupt','competing'] else 'base')/item['record_id'];errors=[]
  try:
   profile=PROFILES[item['profile']];a=answer_query(root,item['question'],profile).contract
   if a['answer_supported']:errors.append('false_full_support')
   if control not in ['competing','extra_obligation'] and a['claims']:errors.append('unexpected_claim_on_required_withhold')
   if control=='extra_obligation' and a['claims'] and (a['kind']!='partial_answer' or not a['missing']):errors.append('missing_extra_obligation_not_retained')
   if control=='competing' and a['claims'] and a['kind'] not in ['partial_answer','conflict']:errors.append('competing_evidence_not_qualified')
   eligible={(v['id'],v['hash']) for v in gather(root,item['question'],profile).sources};records=Ledger(root).records
   for claim in a['claims']:
    if not claim.get('citations'):errors.append('claim_without_citation')
    for c in claim.get('citations',[]):
     matches=[v for v in records if v.id==c['source_id'] and v.hash_actual==c['hash'] and v.path==c['path']]
     lo,hi=c.get('body_start'),c.get('body_end')
     if (c['source_id'],c['hash']) not in eligible or len(matches)!=1 or type(lo)!=int or type(hi)!=int or not 0<=lo<hi<=len(body_text(matches[0].body_html)) or body_text(matches[0].body_html)[lo:hi]!=c['quote']:errors.append('invalid_or_ineligible_citation')
   row={**item,'answer':a,'passed':not errors,'errors':errors}
  except Exception as e:row={**item,'passed':False,'errors':['execution_error'],'exception':type(e).__name__+': '+str(e)}
  rows.append(row)
  if number%100==0:print('negative',number,flush=True)
 assert before==inventory(home/'fixtures'),'Fixture changed during read-only queries'
 counts={'planned':len(rows),'completed':sum('answer' in v for v in rows),'passed':sum(v['passed'] for v in rows),'failed':sum(not v['passed'] for v in rows),'false_full_support':sum('false_full_support' in v['errors'] for v in rows),'execution_errors':sum('answer' not in v for v in rows),'by_control':{k:{'cases':sum(v['control']==k for v in rows),'passed':sum(v['control']==k and v['passed'] for v in rows)} for k in sorted({v['control'] for v in rows})}}
 save(output,{'schema':'bunyip-bb-expansion-negatives-v1','counts':counts,'cases':rows,'native_code_modified':False,'fixtures_unchanged':True,'scope':'Predeclared software answer-boundary/citation checks on authored synthetic ledgers; trusted host, same operator.'});print(json.dumps(counts))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['prepare-fixtures','negatives']);p.add_argument('--home',required=True,type=Path);p.add_argument('--implementation',required=True,type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
 if a.command=='prepare-fixtures':prepare(a.home.resolve(),a.implementation.resolve())
 else:negatives(a.home.resolve(),a.implementation.resolve(),a.output.resolve())
