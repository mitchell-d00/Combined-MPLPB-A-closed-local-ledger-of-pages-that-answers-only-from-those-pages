"""Detached scoring for decision, exact source witness, and unresolved field."""
from pathlib import Path
import sys
from tools.cryptid_trial_v5 import read, save

results,key,out=map(Path,sys.argv[1:])
expected=read(key)
scores=[]
for row in read(results):
    id=row['id']
    if row['execution']!='completed':
        scores.append({'id':id,'outcome':'execution_failure'})
        continue
    answer=row['answer']
    wanted=expected[id]
    records={r['id']:r for r in row['records']}
    claims=answer['claims']
    citations=[c for claim in claims for c in claim['citations']]
    def valid(c):
        record=records[c['source_id']]
        witness=c['original_witness']
        import hashlib
        html=record['body_html'].encode()
        return (record['path']==c['path'] and record['hash']==c['hash']
                and hashlib.sha256(html).hexdigest()==witness['body_html_sha256']
                and html[witness['start_byte']:witness['end_byte']]==c['quote'].encode())
    exact=all(valid(c) for c in citations)
    witnesses=all(any(w['source_id']==c['source_id'] and w['quote'] in c['quote'] for c in citations)
                  for w in wanted['witness'])
    missing=wanted['missing']
    status=answer['kind']
    correct=(status==wanted['status'] and exact and witnesses and
             (not claims if status=='abstain' else bool(claims)) and
             (not missing or any(missing in x.casefold() for x in answer['missing'])))
    outcome='matched' if correct else 'miss' if not claims else 'unsupported_or_scope_loss'
    scores.append({'id':id,'outcome':outcome,'expected':wanted['status'],'status':status,
                   'claims':len(claims),'exact_citations':exact,'all_required_witnesses':witnesses,
                   'diagnostic':answer['diagnostic']})
assert {r['id'] for r in scores}==set(expected)
save(out,scores)
