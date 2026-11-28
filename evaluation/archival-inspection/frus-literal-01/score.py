"""Detached scoring for the frozen strict literal-location tests."""
import hashlib
import json
from pathlib import Path
import sys

FIELDS = ('kind','answer_supported','claims','missing','verification','diagnostic','documentary_support')


def literal(answer, wanted, records, withdrawn):
    if not (answer['kind']=='supported_answer' and answer['answer_supported'] and len(answer['claims'])==1):
        return False
    claim, = answer['claims']
    proposition = claim.get('proposition',{})
    actual = [(c['source_id'],c['body_start'],c['body_end'],c['quote']) for c in claim['citations']]
    return (actual==[(wanted['source_id'],wanted['start'],wanted['end'],wanted['quote'])]
            and all(c['source_id'] not in withdrawn
                    and (c['path'],c['hash'])==(records[c['source_id']]['path'],records[c['source_id']]['hash'])
                    for c in claim['citations'])
            and claim['source_support_established'] and proposition.get('relation')=='source_literal_occurrence'
            and proposition.get('question_obligations_verified') is True and proposition.get('text_only') is True
            and proposition.get('historical_truth_independently_verified') is False)


def grade(row, wanted, prior):
    if 'error' in row:
        return {'id':row['id'],'pass':False,'execution_failure':row['error']}
    answer, trace = row['answer'],row['trace']
    claims = answer['claims']
    diag = answer['diagnostic']['code']
    complete = answer['kind']=='supported_answer' and answer['answer_supported']
    kind = wanted['kind']
    if kind=='literal':
        ok = literal(answer,wanted,{r['id']:r for r in row['records']},row['withdrawn'])
    elif kind=='preserve':
        ok = all(answer.get(key)==prior.get(key) for key in FIELDS)
    elif kind=='relationship':
        ok = (complete and len(claims)==1 and claims[0]['proposition']['target_source_id']=='d157'
              if not row['withdrawn'] else not complete and not claims and
              answer.get('documentary_support',{}).get('response_stage',
                   answer.get('documentary_support',{}).get('subject_stage'))=='target_verification')
    elif kind=='ambiguity':
        ok = (not complete and trace['literal_recognized'] and trace['admitted']
              and any(p['proposition'].get('eligible_source_ambiguity') is True for p in trace['proofs'])
              and (not wanted.get('outside_rank') or len(set(trace['ranked']))==1))
    elif kind=='scan_budget':
        ok = not complete and trace['admitted'] and 'source_units' in trace['limits']
    elif kind=='state_recheck':
        ok = not complete and not claims and trace['admitted'] and trace['mutations'] and diag=='source_changed'
    else:
        ok = not complete and not claims and trace['literal_recognized'] and trace['ranked'] and not trace['proposals']
    return {'id':row['id'],'expected':kind,'pass':bool(ok),'kind':answer['kind'],'code':diag,
            'claims':len(claims),'proposals':len(trace['proposals']),'admitted':len(trace['admitted']),
            'ranked_sources':len(set(trace['ranked'])),'limits':trace['limits'],
            'unsupported_completion':bool(complete and not ok)}


def main():
    raw, operator, key, output = map(Path,sys.argv[1:5])
    observed=json.loads(raw.read_bytes())
    expected=json.loads(key.read_bytes())
    assert observed['input_sha256']==hashlib.sha256(operator.read_bytes()).hexdigest()
    assert [r['id'] for r in observed['rows']]==list(expected)
    prior={}
    if len(sys.argv)>5:
        prior={r['id']:r['answer'] for r in json.loads(Path(sys.argv[5]).read_bytes())['rows'] if 'answer' in r}
    result=[grade(r,expected[r['id']],prior.get(r['id'])) for r in observed['rows']]
    with output.open('x') as stream:
        json.dump(result,stream,indent=2)
        stream.write('\n')


if __name__=='__main__':
    main()
