"""Detached scoring for decision, exact source witness, and unresolved field."""
from pathlib import Path
from hashlib import sha256
import html
import sys
from tools.cryptid_trial_v5 import read, save

results,key,operator,out=map(Path,sys.argv[1:])
inputs={item['id']:item for item in read(operator)}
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
        lo,hi=c['body_start'],c['body_end']
        text=record['body']
        if not ((record['path'],record['hash'])==(c['path'],c['hash'])
                and 0<=lo<hi<=len(text) and text[lo:hi]==c['quote']):
            return False
        witness=c.get('original_witness')
        if witness is None:
            return True
        source=next(item for item in inputs[id]['sources'] if item['id']==record['id'])
        heading='<h1>'+html.escape(' '.join(source['title'].split()),quote=False)+'</h1>\n'
        original=(heading+source['body_html']).encode()
        lo,hi=witness['start_byte'],witness['end_byte']
        return (sha256(original).hexdigest()==witness['body_html_sha256']
                and 0<=lo<hi<=len(original) and original[lo:hi]==c['quote'].encode())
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
