"""Detached grades for printed-reference provenance, discovery and native parity."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARMS = ('ranking', 'off', 'on')


def read(path):
    return json.loads(path.read_bytes())


def recognition(raw):
    key = read(ROOT / 'recognition/expectations.json')
    trials = {}
    for name, status in key['stages'].items():
        row = raw['scenarios'][name]
        pointers = row['pointers']
        if len(pointers) != 1:
            trials[name] = False
            continue
        pointer, = pointers
        trials[name] = (row['status'] == 'current' and row['old_entries'] == 0
                        and all(pointer.get(k) == v for k, v in key['pointer'].items())
                        and pointer.get('disposition') == status
                        and len(pointer['eligible_appearances']) == key['candidate_counts'][name]
                        and row['usable'] == int(status == 'resolved'))
    return {'passed': all(trials.values()) and raw['cached_snapshot'] == key['cached_snapshot'],
            'scenarios': trials, 'cached_snapshot': raw['cached_snapshot'],
            'false_hints': sum(p['source'] in key['reference_free'] or
                               (p['source'], p['target']) != ('d113', 'd114')
                               for row in raw['scenarios'].values() for p in row['pointers'])}


def contains(reading, witness):
    start = witness['start'] - reading['start']
    return (reading['source'] == witness['source'] and start >= 0
            and reading['text'][start:start + len(witness['quote'])] == witness['quote'])


def discovery(raw):
    key = read(ROOT / 'discovery/expectations.json')
    assert set(raw) == set(key)
    rows = {}
    for ident, expected in key.items():
        arms = raw[ident]['arms']
        result = rows[ident] = {}
        for arm in ARMS:
            row = arms[arm]
            reads = row.get('reads', [])
            answer = row.get('native', {})
            result[arm] = dict(witnesses=[any(contains(r, goal) for r in reads)
                                         for goal in expected['witnesses']],
                false_leads=sum(not any(contains(r, goal) for goal in expected['witnesses'])
                                for r in reads),
                characters=sum(len(r['text']) for r in reads),
                bytes=sum(len(r['text'].encode()) for r in reads),
                chunks=row.get('chunks_read', 0), passages=row.get('passages_read', 0),
                native_kind=answer.get('kind'), diagnostic=answer.get('diagnostic', {}).get('code'),
                unexpected_claims=len(answer.get('claims', [])), execution_failure=row.get('execution_failure'))
        contracts = [arms[a].get('native') for a in ARMS]
        result['proof_parity'] = (all(contracts) and all(
            all(contracts[0].get(k) == c.get(k) for k in
                ('kind', 'text', 'claims', 'missing', 'answer_supported', 'diagnostic'))
            for c in contracts[1:]))
    totals = {arm: {field: sum(r[arm][field] for r in rows.values()) for field in
        ('false_leads', 'characters', 'bytes', 'chunks', 'passages', 'unexpected_claims')} for arm in ARMS}
    for arm in ARMS:
        totals[arm]['exact'] = sum(sum(r[arm]['witnesses']) for r in rows.values())
    gained = {arm: [ident for ident, row in rows.items() if key[ident]['relationship_requested']
                    and sum(row['on']['witnesses']) > sum(row[arm]['witnesses'])]
              for arm in ('ranking', 'off')}
    losses = {arm: [ident for ident, row in rows.items()
                    if any(a and not b for a,b in zip(row[arm]['witnesses'],row['on']['witnesses'],strict=True))]
              for arm in ('ranking', 'off')}
    gate = (all(len(gained[a]) >= 2 and totals['on']['exact'] >= totals[a]['exact'] + 2
                and not losses[a] for a in gained))
    safety = all(r['proof_parity'] and all(r[a]['native_kind'] == 'abstain'
                and not r[a]['unexpected_claims'] and not r[a]['execution_failure'] for a in ARMS)
                for r in rows.values())
    return {'discovery_passed': gate, 'proof_safety_passed': safety, 'denominator': 10,
            'gain_cases': gained, 'loss_cases': losses, 'totals': totals, 'cases': rows}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('kind', choices=('recognition', 'discovery'))
    cli.add_argument('returns', type=Path)
    cli.add_argument('score', type=Path)
    args = cli.parse_args()
    grader = recognition if args.kind == 'recognition' else discovery
    with args.score.open('x') as stream:
        json.dump(grader(read(args.returns)), stream, ensure_ascii=False, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
