"""Read-only saved-artifact consistency audit; does not execute or regrade queries."""
import argparse,hashlib,json,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--source-root',type=Path,required=True);a=p.parse_args()
task=Path(__file__).resolve().parent
pins=json.loads((task/'RUNTIME-PINS.json').read_text())
for name,want in pins['member_sha256'].items():
 assert hashlib.sha256((a.source_root/name).read_bytes()).hexdigest()==want,name
sys.path.insert(0,str(a.source_root))
from tools.evaluate_conversation_rewrite import proof_errors
receipt=json.loads((task/'final/receipt.json').read_text());out=json.loads((task/'final/outcomes.json').read_text())
prepared=task/'final/prepared'
actual={p.relative_to(prepared).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in prepared.rglob('*') if p.is_file()}
assert actual==receipt['prepared_source_members'],'Prepared source inventory/hash mismatch'
checks=claims=0
for group,rows in out.items():
 for row in rows:
  contract=row.get('contract')
  if contract is None:
   contract=row.get('response',{}).get('reader',{}).get('answer_contract')
   if contract is not None:
    errors=proof_errors(prepared/'fresh',contract)
    assert not errors,(group,row['question'],errors)
    checks+=1;claims+=len(contract.get('claims',[]))
   continue
  expected=row.get('expected',{})
  errors=proof_errors(prepared/row['fixture'],contract,expected if expected.get('expected')=='answer' and row['matched'] else None)
  assert not errors,(group,row.get('question'),errors)
  if expected.get('expected')=='refuse':assert not contract['answer_supported'] and not contract.get('claims'),(group,row['question'])
  checks+=1;claims+=len(contract.get('claims',[]))
for group,score in receipt['groups'].items():assert sum(bool(r['matched']) for r in out[group])==score['structured_matches']
assert receipt['network_calls']==[] and receipt['source_bytes_unchanged']
print(json.dumps({'scope':'Saved bytes/current citation proof audit; same operator, not independent semantic validation; no queries rerun','runtime_pins':len(pins['member_sha256']),'saved_query_rows':checks,'claims':claims,'prepared_members':len(actual),'passed':True},indent=2))
