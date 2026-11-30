"""Detached comparison with the sealed #158 coordinates."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from frozen_cases import CASES


def score(result, prior_key, volume, projected_body):
    expected = dict(CASES)
    assert set(result['cases']) == set(expected)
    matches = {}
    for ident, row in result['cases'].items():
        matches[ident] = row['status'] == expected[ident]
        if ident not in ('N1', 'N2', 'N3'):
            matches[ident] &= 'note' not in row
            continue
        if not matches[ident]:
            continue
        note = row['note']
        frozen, = (x for x in prior_key['notes'] if x['n'] == ident[1:])
        matches[ident] &= all(note[k] == frozen[k] for k in
                              ('n', 'xml_id', 'original_marker', 'original_note',
                               'canonical_characters', 'canonical_text'))
        references = note['references']
        matches[ident] &= len(references) == len(frozen['original_references'])
        for actual, exact in zip(references, frozen['original_references']):
            lo, hi = exact['volume_bytes']
            quote = actual['canonical_text']
            start, end = actual['canonical_characters']
            begin, finish = frozen['canonical_characters']
            matches[ident] &= (
                actual['original_reference'] == {k: exact[k] for k in ('volume_bytes', 'sha256')}
                and sha256(volume[lo:hi]).hexdigest() == exact['sha256']
                and actual['target'] == exact['target']
                and quote == 'Document ' + exact['target'][2:]
                and begin <= start < end <= finish
                and projected_body[start:end] == quote
            )
    guards = (result['imported_projection_unchanged'] and result['swap_projection_unchanged']
              and result['withdrawal_recorded'])
    return {
        'matches': matches,
        'passed': sum(matches.values()),
        'required': len(matches),
        'incorrect_accepted_bindings': sum('note' in row and not matches[ident]
                                           for ident, row in result['cases'].items()),
        'execution_failures': sum(row['status'] == 'execution_failure'
                                  for row in result['cases'].values()),
        'byte_and_state_guards': guards,
        'accepted': all(matches.values()) and guards,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ('returns', 'prior_key', 'volume', 'frozen_body', 'score'):
        ap.add_argument(name, type=Path)
    args = ap.parse_args()
    report = score(json.loads(args.returns.read_bytes()), json.loads(args.prior_key.read_bytes()),
                   args.volume.read_bytes(), args.frozen_body.read_bytes().decode())
    with args.score.open('x', encoding='utf8') as out:
        json.dump(report, out, indent=2)
        out.write('\n')
    if not report['accepted']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
