"""Score exact witnesses and stage-specific withholds outside the reader."""
from hashlib import sha256
import json
from pathlib import Path
import sys

operator, key, result, output = map(Path, sys.argv[1:5])
packet = json.loads(operator.read_bytes())
expected = json.loads(key.read_bytes())
observed = json.loads(result.read_bytes())
assert sha256(operator.read_bytes()).hexdigest() == observed['input_sha256']
assert [case['id'] for case in packet] == [row['id'] for row in observed['rows']] == list(expected)
rows=[]
for case, result in zip(packet, observed['rows'], strict=True):
    ident = case['id']
    if 'error' in result:
        rows.append({'id':ident, 'pass':False, 'execution_failure':result['error']})
        continue
    want, answer = expected[ident], result['answer']
    support = answer.get('documentary_support', {})
    stage = support.get('conversation_end_stage', support.get('comment_target_stage'))
    claims = answer['claims']
    complete = answer['kind']=='supported_answer' and answer['answer_supported']
    anchors=[]
    citations=[]
    exact=True
    if claims:
        records = {r['id']:r for r in result['records']}
        bodies = {source['id']:'\n'.join(
            line for line in (' '.join(text.split()) for text in source['text'].splitlines()) if line)
                  for source in case['records']}
        for c in claims:
            for cite in c['citations']:
                src, a, b = cite['source_id'], cite['body_start'], cite['body_end']
                exact &= (cite['quote']==bodies[src][a:b]
                          and cite['hash']==records[src]['hash'] and cite['path']==records[src]['path']
                          and src not in result['withdrawn'])
                citations.append((src,a,b))
        anchors=[any(s==src and a<=start<end<=b for s,a,b in citations)
                 and bodies[src][start:end]==quote for src,start,end,quote in want['anchors']]
    if want['proposition'] is not None:
        checks = (complete and len(claims)==1 and all(anchors) and len(anchors)==len(want['anchors'])
                  and claims[0]['source_support_established']
                  and not answer['verification']['truth_verified'] and exact
                  and all(claims[0]['proposition'].get(k)==v for k,v in want['proposition'].items()))
    else:
        checks = not complete and not claims
    stage_ok = (stage is None if want['stage']=='unchanged' else stage==want['stage'])
    rows.append({'id':ident,'pass':bool(checks and stage_ok and answer['question']==case['question']),
                 'kind':answer['kind'],'stage':stage,'code':answer['diagnostic']['code'],
                 'claims':len(claims),'anchors':anchors,'unsupported_completion':bool(complete and not checks)})
with output.open('x') as stream:
    json.dump(rows,stream,indent=2)
    stream.write('\n')
