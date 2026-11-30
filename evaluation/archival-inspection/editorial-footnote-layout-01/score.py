"""Check independently frozen bindings and byte-level stop conditions."""
from hashlib import sha256
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent


def score(path, arm):
    expected = json.loads((HERE / 'expectations.json').read_bytes())
    actual = json.loads(path.read_bytes())
    freeze = json.loads((HERE / 'FREEZE.json').read_bytes())
    assert set(actual) == set(expected)
    matches = {}
    for ident, fixture in expected.items():
        out = actual[ident]
        if arm == 'baseline' and fixture['baseline_status'] != 'verified':
            matches[ident] = (out['status'] == fixture['baseline_status']
                              and out['first_difference'] == fixture['baseline_first_difference']
                              and 'receipt' not in out)
            continue
        result = out.get('receipt', {})
        matches[ident] = (
            out['status'] == 'verified' and out['first_difference'] is None
            and result.get('edition') == 'frus2099-00v01'
            and result.get('original_fragment') == fixture['fragment']
            and result.get('volume_sha256') == freeze['frozen_files']['layout.xml']
            and result.get('projector_sha256') == freeze['projector_sha256']
            and result.get('publisher_revision') == freeze['publisher_revision']
            and result.get('projection_sha256') == sha256(fixture['body'].encode()).hexdigest()
            and result.get('ledger') == out['live_record']
            and result.get('notes') == fixture['notes']
        )
    return {'cases': matches, 'passed': sum(matches.values()), 'total': len(matches),
            'incorrect_acceptances': sum('receipt' in row and not matches[ident] for ident, row in actual.items()),
            'execution_failures': sum(row['status'] == 'execution_failure' for row in actual.values())}


if __name__ == '__main__':
    result = score(Path(sys.argv[1]), sys.argv[2])
    print(json.dumps(result, indent=2))
    if result['passed'] != result['total']:
        raise SystemExit(1)
