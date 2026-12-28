"""Replay the unchanged public comprehension fixtures against the selected native source."""
import argparse,hashlib,json,tempfile,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from mplpb_combined.ledger import write
from mplpb_combined.reader import PROFILES
from mplpb_answers.pipeline import answer_query

def run(cases_path):
 payload=cases_path.read_bytes();cases=json.loads(payload)['cases'];rows=[]
 for case in cases:
  with tempfile.TemporaryDirectory() as tmp:
   for i,body in enumerate(case['sources']):
    if not body.startswith('<'):body='<p>'+body+'</p>'
    write(Path(tmp),doc_id='SOURCE'+str(i),title='Constructed reading fixture',scope='source evidence',origin='machine',external='yes',body_html=body)
   a=answer_query(Path(tmp),case['question'],PROFILES['internal']).contract;e=case['expected'];issues=[];detail=a.get('reading_comprehension',{});assertions=detail.get('assertions',[])
   if a['answer_supported']!=e['supported']:issues.append('support_status')
   if 'kind' in e and a['kind']!=e['kind']:issues.append('kind')
   if e.get('supported'):
    if detail.get('relation')!=e.get('relation'):issues.append('relation')
    if 'locations' in e and sorted({r['location'] for r in assertions if r['polarity']=='positive'})!=sorted(e['locations']):issues.append('locations')
    if 'projection' in e and detail.get('projection')!=e['projection']:issues.append('projection')
    if 'values' in e and sorted(detail.get('projection_values',[]))!=sorted(e['values']):issues.append('projection_values')
    if 'modality' in e and sorted({r['modality'] for r in assertions})!=sorted(e['modality']):issues.append('modality')
    if 'declared_count' in e and e['declared_count'] not in [r['declared_count'] for r in assertions]:issues.append('declared_count')
    for k in ['distinct_statements','source_documents']:
     if k in e and detail.get(k)!=e[k]:issues.append(k)
   rows.append({'id':case['id'],'family':case['family'],'passed':not issues,'issues':issues,'result':a})
 return {'schema':'reading-comprehension-replay-v1','cases_sha256':hashlib.sha256(payload).hexdigest(),'case_count':len(rows),'passed':sum(r['passed'] for r in rows),'failed':sum(not r['passed'] for r in rows),'new_model_calls':0,'cases':rows}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--cases',type=Path,default=Path(__file__).resolve().parents[1]/'evaluation/reading-comprehension-01/CASES.json');p.add_argument('--output',required=True,type=Path);args=p.parse_args();r=run(args.cases);args.output.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='cases'}))
