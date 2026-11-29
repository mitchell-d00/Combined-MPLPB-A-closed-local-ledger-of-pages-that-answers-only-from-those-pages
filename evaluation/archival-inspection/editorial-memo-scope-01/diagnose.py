"""Replay a consumed packet and its separately frozen equivalent wording."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory


def read(path):
    return json.loads(path.read_bytes())


def stage(row, expected):
    if 'execution_failure' in row:
        return {'execution_failure':row['execution_failure']}
    answer = row['answer']
    route = answer.get('documentary_support', {})
    state = route.get('editorial_stage')
    claims = answer['claims']
    exact = claims and row['exact_citations'] and len(claims) == 1
    if exact:
        claim, = claims
        prop = claim['proposition']
        exact = (expected['expectation'] == 'editorial_answer'
                 and prop.get('relation') == 'publisher_editorial_reference'
                 and prop.get('reference_attribution') == 'publication_editors'
                 and prop.get('reference_source_id') == expected['source']
                 and prop.get('target_source_id') == expected['target']
                 and [c['quote'] for c in claim['citations']] == expected['quotes'])
    return {
        'code':answer['diagnostic']['code'], 'editorial_stage':state,
        'recognized':route.get('scope') == 'publisher_editorial_reference',
        'pointer_verified':state in ('target_verification','display_budget','proved'),
        'target_verified':state in ('display_budget','proved'),
        'eligible_targets':route.get('eligible_target_count'),
        'scope_candidates':route.get('eligible_reference_count'),
        'admitted_spans':route.get('admission', {}).get('passages_admitted', 0),
        'source_state':route.get('final_source_state'),
        'exact_cited_support':bool(exact and answer['kind'] == 'supported_answer'),
        'claims':len(claims),'native_rank_calls':len(row['trace']['ranking']),
    }


def replay(packet, dependency, scratch):
    sys.path.append(str(dependency))
    from mplpb_combined.ledger import withdraw
    from run_tier import prepare, probe, snapshot
    from score_tier import citations, valid

    operator = read(packet/'operator.json')
    corpora = read(packet/'corpora.json')
    pairs = read(packet/'wording-pairs.json')
    key = read(packet/'key.json')
    seal = read(packet/'diagnostic-freeze.json')
    assert sha256((packet/'wording-pairs.json').read_bytes()).hexdigest() == seal['pairs_sha256']
    returned, summary = {}, {}
    for op in operator:
        ident = op['id']
        with TemporaryDirectory(dir=scratch,prefix='editorial-wording-') as temp:
            ledger = Path(temp)/'ledger'
            records = prepare(ledger,corpora[op['corpus']],[])
            for source in op.get('withdraw',[]):
                withdraw(ledger,source,when='2026-11-16T00:00Z')
            pinned = snapshot(ledger)
            forms = {'first_wording':op['question']}
            if alternate := pairs[ident]['canonical_question']:
                forms['canonical'] = alternate
            rows = {}
            for label, question in forms.items():
                case = {'id':ident,'question':question}
                row = probe((ledger,case,set(records)))
                if 'answer' in row:
                    row['exact_citations'] = all(valid(c,records) for c in citations(row['answer']))
                assert snapshot(ledger) == pinned
                rows[label] = row
            eligibility = [row['trace']['indices'][0]['core_eligible'] for row in rows.values()
                           if row['trace']['indices']]
            assert eligibility and all(first == eligibility[0] for first in eligibility)
            returned[ident] = rows
            summary[ident] = {'relation':pairs[ident]['relation'],'role':pairs[ident]['role'],
                              'direction':pairs[ident]['direction'],
                              'same_eligibility':True,
                              'forms':{label:stage(row,key[ident]) for label,row in rows.items()}}
    return {'raw':returned, 'stages':summary}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--packet',type=Path,required=True)
    cli.add_argument('--deps',type=Path,required=True)
    cli.add_argument('--scratch',type=Path,required=True)
    cli.add_argument('--out',type=Path,required=True)
    args = cli.parse_args()
    result = replay(args.packet,args.deps,args.scratch)
    with args.out.open('x') as output:
        json.dump(result,output,ensure_ascii=False,indent=2)
        output.write('\n')


if __name__ == '__main__':
    main()
