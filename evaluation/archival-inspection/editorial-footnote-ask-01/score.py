"""Score native returns independently of the reader and import host."""
import argparse
import json
from pathlib import Path


def load(path):
    return json.loads(path.read_bytes())


def assess(output, key):
    assert set(output) == set(key)
    scores = {}
    for case, expected in key.items():
        row = output[case]
        if 'error' in row:
            scores[case] = {'passed': False, 'error': row['error']}
            continue
        answer = row['answer']
        claims = answer['claims']
        support = answer.get('documentary_support', {})
        stage = support.get('editorial_stage', answer.get('diagnostic', {}).get('stage'))
        if 'target' in expected:
            okay = answer['kind'] == 'supported_answer' and len(claims) == 1 and row['exact_citations']
            if okay:
                claim, = claims
                prop = claim['proposition']
                wanted = [tuple(item) for item in expected['spans']]
                actual = [(c['source_id'], c['body_start'], c['body_end'], c['quote'])
                          for c in claim['citations']]
                okay = (prop['target_source_id'] == expected['target']
                        and prop['reference_attribution'] == 'publication_editors'
                        and prop['editorial_footnote_number'] == str(expected['note'])
                        and prop['historical_truth_independently_verified'] is False
                        and actual == wanted)
        else:
            okay = (answer['kind'] == 'abstain' and not claims and stage == expected['stage']
                    and answer['diagnostic']['code'] == expected['code'])
            if expected['stage'] in {'pointer_verification', 'target_verification'}:
                okay &= support.get('verified_footnote') == str(expected['note'])
        scores[case] = {'passed': okay, 'kind': answer['kind'], 'stage': stage,
                        'code': answer['diagnostic']['code'], 'claims': len(claims)}
    return {'cases':scores, 'passed':sum(row['passed'] for row in scores.values()),
            'required':len(scores), 'errors':sum('error' in row for row in scores.values()),
            'unsupported_claims':sum(row.get('claims', 0) for row in scores.values() if not row['passed'])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('returns', 'key', 'score'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    report = assess(load(args.returns), load(args.key))
    with args.score.open('x',encoding='utf8') as out:
        json.dump(report,out,indent=2)
        out.write('\n')
    print(report['passed'], '/', report['required'], 'errors', report['errors'],
          'unsupported claims', report['unsupported_claims'])
    if report['passed'] != report['required']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
