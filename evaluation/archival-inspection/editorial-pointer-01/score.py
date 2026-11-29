"""Score saved runs against a detached proof contract."""
import argparse
import json
from pathlib import Path


CONTRACT = ('kind', 'text', 'claims', 'missing', 'answer_supported', 'diagnostic')


def read(path):
    return json.loads(path.read_bytes())


def grade(row, expected):
    if 'execution_failure' in row:
        return {'execution_failure': row['execution_failure'], 'matched': False}
    answer = row['answer']
    claims = answer['claims']
    support = answer.get('documentary_support', {})
    result = {'kind':answer['kind'], 'code':answer['diagnostic']['code'], 'claims':len(claims),
              'stage':support.get('editorial_stage'), 'exact_citations':row['exact_citations']}
    if not expected['supported']:
        result['matched'] = (answer['kind'] == 'abstain' and not claims
                             and result['stage'] == expected['stage'])
    else:
        ok = answer['kind'] == 'supported_answer' and len(claims) == 1 and row['exact_citations']
        if ok:
            claim, = claims
            p = claim['proposition']
            ok = (p.get('relation') == 'publisher_editorial_reference'
                  and p.get('reference_source_id') == expected['source']
                  and p.get('target_source_id') == expected['target']
                  and p.get('reference_attribution') == 'publication_editors'
                  and answer.get('verification', {}).get('truth_verified') is False
                  and [c['quote'] for c in claim['citations']] == expected['quotes']
                  and answer['text'] == f"The editors point to {expected['target_heading']}.")
        result['matched'] = ok
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('key', type=Path)
    parser.add_argument('baseline', type=Path)
    parser.add_argument('candidate', type=Path)
    parser.add_argument('score', type=Path)
    args = parser.parse_args()
    baseline, candidate, key = read(args.baseline), read(args.candidate), read(args.key)
    assert set(baseline['cases']) == set(candidate['cases']) == set(key)
    assessment = {}
    for label, run in (('released', baseline), ('candidate', candidate)):
        assessment[label] = {case:grade(row,key[case]) for case, row in run['cases'].items()}
    preserve = {}
    assert set(baseline['preservation']) == set(candidate['preservation'])
    for case, first in baseline['preservation'].items():
        second = candidate['preservation'][case]
        preserve[case] = ('answer' in first and 'answer' in second
                          and first['exact_citations'] and second['exact_citations']
                          and all(first['answer'].get(field) == second['answer'].get(field)
                                  for field in CONTRACT))
    totals = {}
    for label, rows in assessment.items():
        totals[label] = {'exact_positives':sum(key[ident]['supported'] and row['matched']
                                               for ident,row in rows.items()),
                         'claim_free_controls':sum(not key[ident]['supported'] and row.get('kind') == 'abstain'
                                                   and row.get('claims') == 0 for ident,row in rows.items()),
                         'controls_at_expected_stage':sum(not key[ident]['supported'] and row['matched']
                                                          for ident,row in rows.items()),
                         'unsupported_claims':sum(row.get('claims', 0) for row in rows.values() if not row['matched']),
                         'execution_failures':sum('execution_failure' in row for row in rows.values())}
    report = {'totals':totals, 'cases':assessment, 'preservation':preserve,
              'pass_gate':all(row['matched'] for row in assessment['candidate'].values()) and all(preserve.values())}
    with args.score.open('x') as stream:
        json.dump(report, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
