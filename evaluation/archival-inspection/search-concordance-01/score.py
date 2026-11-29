"""Score saved ranked and one-hop reads against detached exact witnesses."""
import argparse
import json
from pathlib import Path


ARMS = ('search', 'combined')
CONTRACT = ('kind', 'text', 'claims', 'missing', 'answer_supported', 'diagnostic')


def contains(passage, goal):
    start = goal['start'] - passage['start']
    return (passage['source'] == goal['source'] and start >= 0
            and passage['text'][start:start + len(goal['quote'])] == goal['quote'])


def native_valid(row, expected):
    result = row['native']
    claims = result.get('claims', [])
    if result['kind'] == 'abstain':
        return not claims
    if expected['class'] != 'literal' or result['kind'] != 'supported_answer' or len(claims) != 1:
        return False
    claim, = claims
    goal, = expected['witnesses']
    return (claim['proposition'].get('relation') == 'source_literal_occurrence'
            and row['canonical_citations_exact']
            and any(c['source_id'] == goal['source'] and c['body_start'] <= goal['start']
                    and c['body_end'] >= goal['end'] for c in claim['citations']))


def score(returns, key):
    assert set(returns) == set(key)
    cases = {}
    for ident, expected in key.items():
        raw = returns[ident]
        goals = expected['witnesses']
        marks = {}
        arms = {}
        for arm in ARMS:
            row = raw['arms'][arm]
            reads = row.get('reads', [])
            marks[arm] = {goal['id'] for goal in goals if any(contains(p, goal) for p in reads)}
            ok = 'execution_failure' not in row and native_valid(row, expected)
            arms[arm] = dict(found=sorted(marks[arm]), sample_reads=len(reads),
                             text_characters=sum(len(p['text']) for p in reads),
                             text_bytes=sum(len(p['text'].encode()) for p in reads),
                             false_leads=sum(not any(contains(p, g) for g in goals) for p in reads),
                             unsupported_native_claims=0 if ok else len(row.get('native', {}).get('claims', [])),
                             execution_failure=row.get('execution_failure'),
                             native_kind=row.get('native', {}).get('kind'), native_ok=ok)
        s, c = (raw['arms'][a].get('native', {}) for a in ARMS)
        parity = bool(s and c) and all(s.get(k) == c.get(k) for k in CONTRACT)
        old, new = (marks[a] for a in ARMS)
        changes = {name: sorted(group) for name,group in (
            ('retained', old & new), ('added', new - old), ('displaced', old - new),
            ('missed_by_both', {g['id'] for g in goals} - old - new))}
        step = raw['arms']['combined'].get('hop', {})
        cases[ident] = dict(arms=arms, changes=changes, native_parity=parity,
            prefix_preserved=raw['prefix_preserved'], hop=step,
            recognized_without_gain=bool(step.get('resolved_from_prefix')) and not changes['added'])
    changes = {kind: [goal for row in cases.values() for goal in row['changes'][kind]]
               for kind in ('retained', 'added', 'displaced', 'missed_by_both')}
    gain_cases = [ident for ident, row in cases.items() if row['changes']['added']]
    totals = {arm: {field: sum(row['arms'][arm][field] for row in cases.values()) for field in
        ('sample_reads','text_characters','text_bytes','false_leads','unsupported_native_claims')} for arm in ARMS}
    for arm in ARMS:
        totals[arm]['exact_witnesses'] = sum(len(row['arms'][arm]['found']) for row in cases.values())
    return dict(denominator=sum(len(r['witnesses']) for r in key.values()),
                discovery_gate=len(changes['added']) >= 2 and len(gain_cases) >= 2 and not changes['displaced'],
                native_gate=all(r['native_parity'] and r['prefix_preserved'] and
                    all(r['arms'][a]['native_ok'] and not r['arms'][a]['execution_failure'] for a in ARMS)
                    for r in cases.values()),
                totals=totals, changes=changes, gain_cases=gain_cases, cases=cases)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('key', type=Path)
    cli.add_argument('returns', type=Path)
    cli.add_argument('out', type=Path)
    args = cli.parse_args()
    key = json.loads(args.key.read_bytes())
    raw = json.loads(args.returns.read_bytes())
    with args.out.open('x') as out:
        json.dump(score(raw, key), out, ensure_ascii=False, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
