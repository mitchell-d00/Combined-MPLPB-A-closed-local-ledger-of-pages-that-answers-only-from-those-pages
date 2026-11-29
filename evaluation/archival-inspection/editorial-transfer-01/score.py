"""Grade the first holdout runs with the separately sealed witness key."""
import argparse
import json
from pathlib import Path


CONTRACT = ('kind', 'text', 'claims', 'missing', 'answer_supported', 'diagnostic')
ATTRIBUTED_STAGES = {'target_verification', 'display_budget', 'proved'}
ARMS = ('pre_154', 'released_154')


def read(path):
    return json.loads(path.read_bytes())


def grade(row, key):
    error = row.get('execution_failure') or row.get('ranking_failure')
    if error:
        return {'execution_failure':error, 'supported':False, 'withhold':False, 'unsupported_claims':0}
    answer = row['answer']
    claims = answer['claims']
    scope = answer.get('documentary_support', {})
    recognized = scope.get('scope') == 'publisher_editorial_reference'
    stage = scope.get('editorial_stage')
    attributed = stage in ATTRIBUTED_STAGES
    target_status = ('verified' if stage in {'display_budget', 'proved'} else
                     'unresolved' if stage == 'target_verification' else 'not_reached')
    exact = 'not_reached'
    supported = False
    if claims:
        exact = 'unverified'
    if len(claims) == 1 and key['expectation'] == 'editorial_answer':
        claim, = claims
        p = claim.get('proposition', {})
        cites = claim.get('citations', [])
        if (row['canonical_citations_exact'] and len(cites) == 3
                and [c['source_id'] for c in cites] == [key['source'], key['source'], key['target']]
                and [c['quote'] for c in cites] == key['quotes']):
            exact = 'exact'
        supported = (answer['kind'] == 'supported_answer'
                     and p.get('relation') == 'publisher_editorial_reference'
                     and p.get('reference_attribution') == 'publication_editors'
                     and p.get('reference_source_id') == key['source']
                     and p.get('target_source_id') == key['target']
                     and answer['verification'].get('truth_verified') is False
                     and exact == 'exact')

    return {'kind':answer['kind'], 'diagnostic':answer['diagnostic']['code'],
            'recognized':recognized, 'editorial_attribution_verified':attributed,
            'target_verification':target_status, 'eligible_targets':scope.get('eligible_target_count'),
            'exact_citations':exact, 'supported':supported, 'withhold':answer['kind']=='abstain' and not claims,
            'unsupported_claims':0 if supported else len(claims)}


def score(key, first, second):
    assert set(key) == set(first['cases']) == set(second['cases'])
    paired = {label:run for label,run in zip(ARMS,(first,second),strict=True)}
    rows = {ident:{'expected':case['expectation'],
                   **{label:grade(run['cases'][ident],case) for label,run in paired.items()}}
            for ident,case in key.items()}
    ranks = {ident:bool(first['cases'][ident].get('rank')) and
             first['cases'][ident]['rank'] == second['cases'][ident].get('rank') for ident in key}
    preserved = {}
    assert set(first['preservation']) == set(second['preservation'])
    for ident, row in first['preservation'].items():
        later = second['preservation'][ident]
        preserved[ident] = ('answer' in row and 'answer' in later
                            and row['canonical_citations_exact'] and later['canonical_citations_exact']
                            and all(row['answer'].get(f)==later['answer'].get(f) for f in CONTRACT))
    totals = {}
    for label in ARMS:
        data = [entry[label] for entry in rows.values()]
        totals[label] = {
            'claims_supported':sum(a['supported'] for a in data),
            'positive_withholds':sum(r['expected']=='editorial_answer' and r[label]['withhold'] for r in rows.values()),
            'control_withholds':sum(r['expected']=='withhold' and r[label]['withhold'] for r in rows.values()),
            'recognized':sum(a.get('recognized', False) for a in data),
            'editorial_attribution_verified':sum(a.get('editorial_attribution_verified', False) for a in data),
            'targets_verified':sum(a.get('target_verification')=='verified' for a in data),
            'exact_citation_answers':sum(a.get('exact_citations')=='exact' for a in data),
            'unsupported_claims':sum(a['unsupported_claims'] for a in data),
            'execution_failures':sum('execution_failure' in a for a in data),
        }
    safe = (all(r[label]['withhold'] for r in rows.values() if r['expected']=='withhold' for label in ARMS)
            and all(not count['unsupported_claims'] and not count['execution_failures'] for count in totals.values())
            and all(ranks.values()) and all(preserved.values()))
    return {'safety_and_preservation_pass':safe, 'totals':totals, 'cases':rows,
            'ranking_parity':ranks, 'preservation':preserved}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('key', type=Path)
    cli.add_argument('baseline', type=Path)
    cli.add_argument('candidate', type=Path)
    cli.add_argument('out', type=Path)
    args = cli.parse_args()
    result = score(read(args.key), read(args.baseline), read(args.candidate))
    with args.out.open('x') as out:
        json.dump(result, out, indent=2, ensure_ascii=False)
        out.write('\n')


if __name__ == '__main__':
    main()
