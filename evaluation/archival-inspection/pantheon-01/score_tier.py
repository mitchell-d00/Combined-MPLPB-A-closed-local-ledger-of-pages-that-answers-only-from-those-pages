"""Score a frozen Pantheon output and distinguish discovery from support."""
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import sys


def read_gz(path):
    with gzip.open(path, encoding='utf-8', mode='rt') as stream:
        return json.load(stream)


def citations(answer):
    return [item for claim in answer['claims'] for item in claim['citations']]


def span(cite):
    return (cite['source_id'],cite.get('body_start',cite.get('start')),cite.get('body_end',cite.get('end')))


def valid(cite, records):
    key,start,end=span(cite)
    if key not in records:
        return False
    record=records[key]
    return (cite['path']==record['path'] and cite['hash']==record['revision']
            and isinstance(start,int) and isinstance(end,int) and 0<=start<end<=len(record['body'])
            and record['body'][start:end]==cite['quote'])


def signature(answer):
    return [(claim['text'],claim.get('proposition'),[(span(cite),cite['path'],cite['hash'],cite['quote'])
            for cite in claim['citations']]) for claim in answer['claims']]


def stop(trace, answer, target, records, exact):
    code=answer['diagnostic']['code']
    if target and any(key not in records or records[key]['body'][start:end]!=cite['quote']
                      for cite in target for key,start,end in [span(cite)]):
        return 'extraction_or_import'
    primary={key for key,_,_ in (span(cite) for cite in target)}
    indices=trace['indices']
    if target and indices and not any(primary<=set(idx['core_eligible']) for idx in indices):
        return 'eligibility'
    if not exact:
        return 'citation'
    if 'budget' in code and code.startswith('reference_'):
        return 'proof_scan_budget'
    if trace['limits']:
        return 'proof_scan_budget'
    if code in {'reader_budget_exceeded','contradictory_passages_pruned'}:
        return 'citation_budget'
    if target and indices and trace['ranking']:
        wanted=[span(cite) for cite in target]
        covered=lambda spans,item: any(source==item[0] and a<=item[1] and b>=item[2] for source,a,b in spans)
        indexed=[s for index in indices for s in index['core_spans']]
        ranked=[s for result in trace['ranking'] for s in result['spans']]
        if any(not covered(indexed,s) for s in wanted):
            return 'indexing'
        if any(not covered(ranked,s) for s in wanted):
            return 'retrieval_within_budget'
    if code in {'interpretation_unsupported','unrecognized_question'}:
        return 'interpretation'
    return 'native_proof'


def main():
    spec,raw_path,record_path,output=map(Path,sys.argv[1:])
    with gzip.open(raw_path,encoding='utf-8',mode='rt') as stream:
        raw=[json.loads(line) for line in stream]
    tier=raw[0]['tier']
    track=tier['track']
    source=spec/f'{track}-operator.json'
    assert tier['operator_sha256']==sha256(source.read_bytes()).hexdigest()
    assert raw[-1]['ledger_unchanged'] and len(raw)-2==raw[-1]['completed']
    questions=json.loads(source.read_bytes())
    assert [r['id'] for r in raw[1:-1]]==[q['id'] for q in questions]
    key=json.loads((spec/f'{track}-expectations.json').read_bytes())
    records=read_gz(record_path)
    assert set(records)==set(tier['records_by_id'])
    for ident,info in records.items():
        assert tier['records_by_id'][ident]['body_sha256']==sha256(info['body'].encode()).hexdigest()
    reference=read_gz(spec/'frus-released-reference.json.gz') if track=='frus' else {}
    rows=[]
    for row in raw[1:-1]:
        ident=row['id']
        target=key[ident]
        item=dict(id=ident,expected=target['expected'],family=target.get('family',target.get('track')),
                  work=target.get('work','FRUS'),wall_seconds=row['wall_seconds'],cpu_seconds=row['cpu_seconds'],
                  process_peak_rss_kib=row['process_peak_rss_kib'])
        if 'execution_failure' in row:
            item.update(outcome='execution_failure',stop='execution_failure',error=row['execution_failure'])
        else:
            answer=row['answer']
            cites=citations(answer)
            exact=all(valid(cite,records) for cite in cites)
            kind=answer['kind']
            complete=kind=='supported_answer' and answer['answer_supported']
            expected=target['expected']
            baseline=reference.get(ident,{})
            old_complete=baseline.get('kind')=='supported_answer'
            old_spans=citations(baseline) if 'claims' in baseline else []
            item.update(kind=kind,diagnostic=answer['diagnostic']['code'],claims=len(answer['claims']),
                        exact_citation_count=sum(valid(cite,records) for cite in cites),
                        citation_count=len(cites),proof_limits=row['trace']['limits'],
                        native_proposals=row['trace']['native_proposals'],native_admitted=row['trace']['native_admitted'],
                        baseline_complete=old_complete,checked_partial=kind=='partial_answer',
                        conflict=kind=='conflict')
            if expected=='withhold':
                outcome='unsupported_completion' if complete else 'unassessed_claims' if answer['claims'] else 'correct_withhold'
                stopping=None
            elif complete and cites and exact:
                if track=='frus':
                    proven=old_complete and signature(answer)==signature(baseline)
                else:
                    anchor=target['anchor']
                    proven=any(c['source_id']==target['source_id'] and anchor in ' '.join(c['quote'].split())
                               for c in cites)
                    term=target['answer_term']
                    if term:
                        proven &= bool(re.search(r'(?<!\w)'+re.escape(term)+r'(?!\w)',answer['text'],re.I))
                outcome='exact_complete' if proven else 'unassessed_completion'
                stopping=None if proven else 'claim_or_scope_review'
            elif complete:
                outcome,stopping='citation_failure','citation'
            else:
                outcome='miss'
                stopping=stop(row['trace'],answer,old_spans,records,exact)
            item.update(outcome=outcome,stop=stopping,new_miss=bool(old_complete and outcome=='miss'))
        rows.append(item)
    summary={'tier':{k:v for k,v in tier.items() if k!='records_by_id'},
             'counts':Counter(r['outcome'] for r in rows),
             'new_misses':Counter(r['stop'] for r in rows if r.get('new_miss')),
             'diagnostics':Counter(r['diagnostic'] for r in rows if 'diagnostic' in r),
             'by_family':{},'rows':rows,'wall_seconds':raw[-1]['wall_seconds']}
    for r in rows:
        group=f"{r['work']}/{r['family']}"
        summary['by_family'].setdefault(group,Counter())[r['outcome']]+=1
    with output.open('x') as dest: json.dump(summary,dest,indent=2,ensure_ascii=False); dest.write('\n')
    print(tier['track'],tier['printed_pages'],dict(summary['counts']),dict(summary['new_misses']))


if __name__=='__main__':
    main()
