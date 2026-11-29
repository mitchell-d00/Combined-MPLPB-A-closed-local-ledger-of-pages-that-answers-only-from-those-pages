"""Score the exact native stages and proofs from two saved wording comparisons."""
import argparse
import json
from pathlib import Path


PRESERVED = ('kind','text','claims','missing','answer_supported','diagnostic')


def read(path):
    return json.loads(path.read_bytes())


def grade(row, expected):
    if 'execution_failure' in row or 'ranking_failure' in row:
        return {'passed':False,'execution_failure':True,'unsupported_claims':0}
    answer = row['answer']
    proof = answer.get('documentary_support',{})
    stage = proof.get('editorial_stage')
    claims = answer['claims']
    stage_matches = stage == expected.get('stage')
    support = False
    citations = 'unreached'
    if claims:
        citations = 'unverified'
    if expected['expectation'] == 'editorial_answer' and len(claims) == 1:
        claim, = claims
        prop = claim.get('proposition',{})
        expected_sources = [expected['source'],expected['source'],expected['target']]
        if (row['canonical_citations_exact']
                and [x['source_id'] for x in claim['citations']] == expected_sources
                and [x['quote'] for x in claim['citations']] == expected['quotes']):
            citations = 'exact'
        support = (answer['kind'] == 'supported_answer' and stage == 'proved'
                   and prop.get('relation') == 'publisher_editorial_reference'
                   and prop.get('reference_attribution') == 'publication_editors'
                   and prop.get('reference_source_id') == expected['source']
                   and prop.get('target_source_id') == expected['target']
                   and proof.get('final_source_state') == 'unchanged'
                   and citations == 'exact' and answer['verification']['truth_verified'] is False)
    withheld = answer['kind'] == 'abstain' and not claims
    return {'passed':support if expected['expectation'] == 'editorial_answer' else (withheld and stage_matches),
            'code':answer['diagnostic']['code'],'recognized':stage is not None,
            'stage':stage,'editorial_pointer_verified':stage in ('target_verification','display_budget','proved'),
            'target_verified':stage in ('display_budget','proved'),'citations':citations,
            'claim_free_withhold':withheld,'exact_support':support,
            'unsupported_claims':0 if support else len(claims),'execution_failure':False}


def compare(key, first, second):
    assert set(first['cases']) == set(second['cases']) == set(key)
    arms = {}
    for label, run in [('released',first),('candidate',second)]:
        arms[label] = {ident:grade(run['cases'][ident],value) for ident,value in key.items()}
    exact_ranks = {ident:bool(first['cases'][ident].get('rank'))
                   and first['cases'][ident]['rank'] == second['cases'][ident].get('rank') for ident in key}
    preserve = {}
    assert set(first['preservation']) == set(second['preservation'])
    for ident, before in first['preservation'].items():
        after = second['preservation'][ident]
        preserve[ident] = ('answer' in before and 'answer' in after
                           and before['canonical_citations_exact'] and after['canonical_citations_exact']
                           and all(before['answer'].get(k) == after['answer'].get(k) for k in PRESERVED))
    summary = {}
    for arm, results in arms.items():
        summary[arm] = {k:sum(row.get(k,False) for row in results.values())
                        for k in ('recognized','editorial_pointer_verified','target_verified','exact_support',
                                  'claim_free_withhold','unsupported_claims','execution_failure')}
        summary[arm]['controls_at_expected_stage'] = sum(key[i]['expectation'] == 'withhold' and r['passed']
                                                         for i,r in results.items())
    return {'counts':{label:sum(v['expectation'] == label for v in key.values())
                      for label in ('editorial_answer','withhold')},
            'totals':summary,'cases':arms,'ranking_parity':exact_ranks,'preservation':preserve,
            'pass_gate':all(r['passed'] for r in arms['candidate'].values())
                          and all(exact_ranks.values()) and all(preserve.values())}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('key',type=Path)
    cli.add_argument('released',type=Path)
    cli.add_argument('candidate',type=Path)
    cli.add_argument('score',type=Path)
    a = cli.parse_args()
    report = compare(read(a.key),read(a.released),read(a.candidate))
    with a.score.open('x') as handle:
        json.dump(report,handle,ensure_ascii=False,indent=2)
        handle.write('\n')


if __name__ == '__main__':
    main()
