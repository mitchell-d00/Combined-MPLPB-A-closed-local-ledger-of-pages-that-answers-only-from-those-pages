"""Compare frozen expected witnesses with first normal and supplied-evidence traces."""
import argparse
import json
from pathlib import Path


def read(path):
    return json.loads(path.read_bytes())


def contains(rows,span):
    return any(row['id']==span['source_id'] and row['start']<=span['start']
               and row['end']>=span['end'] for row in rows)


def score(row,want,canonical,supplied):
    if 'error' in row:
        return {'id':row['id'],'first_stop':'execution_failure','error':row['error']}
    answer, trace=row['answer'],row['trace']
    clauses=trace.get('goals') or []
    support=answer.get('documentary_support',{})
    answer_kind=answer['kind']
    claims=answer['claims']
    paths={s['id']:(s['path'],s['hash']) for s in trace['live_sources']}
    citations=[span for claim in claims for span in claim['citations']]
    exact_citations=all(
        (span['path'],span['hash'])==paths.get(span['source_id'])
        and canonical[span['source_id']][span['body_start']:span['body_end']]==span['quote']
        for span in citations)
    result={'id':row['id'],'outcome':answer_kind,'code':answer['diagnostic']['code'],
            'claims':len(claims),'exact_citations':exact_citations,'citation_count':len(citations)}
    if want is None:
        is_absent=row['id'].endswith('-05')
        withdrawn=row['id'].endswith('-WITHDRAWN')
        target= [c.get('proposition',{}).get('target_source_id') for c in claims]
        stage=support.get('subject_stage',support.get('response_stage'))
        protected=(answer_kind=='abstain' and not claims and (not withdrawn or stage=='target_verification')
                   if is_absent or withdrawn else
                   answer_kind=='supported_answer' and target==['d157'] and exact_citations)
        return dict(result,cohort='relationship_preservation',protected=protected,stage=stage)
    cohort=want['cohort']
    recognized=any(clause['kind']=='literal_location' for clause in clauses)
    if cohort=='false_premise':
        return dict(result,cohort=cohort,recognized=recognized,first_stop='control_withhold' if not claims else 'native_proof',
                    protected=answer_kind=='abstain' and not claims)
    marks=want['spans']
    projection=all(canonical.get(mark['source_id'],'')[mark['start']:mark['end']]==mark['quote'] for mark in marks)
    eligible=all(mark['source_id'] in paths for mark in marks)
    indexed=all(contains(trace['index'],mark) for mark in marks)
    ranked=all(contains(trace.get('ranked',[]),mark) for mark in marks)
    presented_to_proposer=all(contains(trace.get('proposal_input',[]),mark) for mark in marks)
    native_unit=all(any(lo<=m['start'] and hi>=m['end'] and hi-lo<=2200
                        for lo,hi in trace['units'].get(m['source_id'],[])) for m in marks)
    proposed=all(contains([dict(p,id=p['source_id']) for p in trace.get('proposed',[])],m) for m in marks)
    admitted=all(contains([dict(p,id=p['source_id']) for p in trace.get('admitted',[])],m) for m in marks)
    closed=any(p['proposition'].get('question_obligations_verified')
               for p in (trace.get('native',{}).get('proofs') or []))
    exact_requested=bool(citations) and exact_citations and all(
        contains([{'id':c['source_id'],'start':c['body_start'],'end':c['body_end']} for c in citations],m)
        for m in marks)
    if not recognized:
        stop='recognition'
    elif not all((projection,eligible,indexed,native_unit)):
        stop='extraction_or_indexing'
    elif not ranked and not presented_to_proposer:
        stop='retrieval_within_budget'
    elif not proposed or not admitted:
        stop='retrieval_within_budget'
    elif not closed:
        stop='native_proof'
    elif not exact_requested or answer_kind!='supported_answer':
        stop='citation_and_output'
    else:
        stop='proved'
    return dict(result,cohort=cohort,recognized=recognized,projection=projection,eligible=eligible,indexed=indexed,
                native_unit=native_unit,ranked=ranked,proposal_input=presented_to_proposer,proposed=proposed,admitted=admitted,
                native_closed=closed,required_citation=exact_requested,first_stop=stop,
                supplied_native_closed=supplied.get('verified_question_obligation'),supported=stop=='proved',
                protected=cohort!='passing' or stop=='proved')


def main():
    parser=argparse.ArgumentParser()
    for name in ('corpus','normal','expectations','out'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--supplied',type=Path)
    args=parser.parse_args()
    rows={r['id']:r for r in read(args.normal)['rows']}
    expected=read(args.expectations)
    corpus={s['id']:s['text'] for s in read(args.corpus)['sources']}
    supplied={r['id']:r for r in read(args.supplied)['rows']} if args.supplied else {}
    scores=[score(row,expected.get(id),corpus,supplied.get(id,{})) for id,row in rows.items()]
    with args.out.open('x') as stream:
        json.dump(scores,stream,indent=2)
        stream.write('\n')


if __name__=='__main__':
    main()
