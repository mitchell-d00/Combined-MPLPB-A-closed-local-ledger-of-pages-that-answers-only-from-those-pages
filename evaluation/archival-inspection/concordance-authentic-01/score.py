"""Grade exact witness offsets independently of native answer status."""
import argparse
import json
from pathlib import Path


BASE = Path(__file__).resolve().parent
ARMS = ('ranking', 'off', 'on')


def contains(read, witness):
    offset = witness['start'] - read['start']
    return (read['source'] == witness['source'] and offset >= 0
            and read['text'][offset:offset + len(witness['quote'])] == witness['quote'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('observations', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    returns = json.loads(args.observations.read_bytes())
    key = json.loads((BASE / 'expectations.json').read_bytes())
    assert set(returns) == set(key)
    rows = {}
    for ident, expected in key.items():
        rows[ident] = graded = {}
        for arm in ARMS:
            raw = returns[ident]['arms'][arm]
            reads = raw.get('reads', [])
            targets = expected['witnesses']
            answer = raw.get('native', {})
            graded[arm] = {
                'witnesses': [any(contains(read, witness) for read in reads) for witness in targets],
                'read_characters': raw.get('read_characters'),
                'off_target_reads': sum(not any(contains(read, target) for target in targets)
                                        for read in reads),
                'native_kind': answer.get('kind'), 'claims': len(answer.get('claims', [])),
                'execution_failure': raw.get('execution_failure'),
                'native_grade': ('execution_failure' if 'execution_failure' in raw else
                    'claim_free_withhold' if answer.get('kind') == 'abstain' and not answer.get('claims') else
                    'manual_editorial_scope_review' if expected['allowed_native'] == 'editorial_id_or_withhold'
                    else 'unexpected_native_answer'),
            }
    totals = {arm: sum(sum(row[arm]['witnesses']) for row in rows.values()) for arm in ARMS}
    protected = all(not any(lost and not kept for lost, kept in zip(
        row[arm]['witnesses'], row['on']['witnesses'], strict=True))
        for row in rows.values() for arm in ('ranking', 'off'))
    threshold = protected and all(totals['on'] >= totals[arm] + 1 for arm in ('ranking', 'off'))
    with args.out.open('x') as stream:
        json.dump({'cases': rows, 'exact_witness_totals': totals,
                   'witness_preservation': protected, 'discovery_threshold_met': threshold},
                  stream, ensure_ascii=False, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
