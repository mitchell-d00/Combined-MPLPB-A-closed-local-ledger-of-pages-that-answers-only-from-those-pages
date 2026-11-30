"""Check the frozen Horae-01B cases through the public Strict Ask CLI."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from mplpb_combined.ledger import write


def run(argv):
    result = subprocess.run(argv, capture_output=True, encoding='utf-8', check=False, timeout=30)
    return {'exit_code': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr}


def replay(freeze, fixture):
    fixture_bytes = fixture.read_bytes()
    if sha256(fixture_bytes).hexdigest() != freeze['horae_fixture_sha256']:
        raise ValueError('The original Horae fixture does not match the frozen digest')
    horae = json.loads(fixture_bytes)
    cases = {case['id']: case for case in horae['cases']}
    rows = []
    for expected in freeze['cases']:
        case = cases[expected['id']]
        with tempfile.TemporaryDirectory(prefix='horae-01b-') as work:
            write(Path(work), doc_id='HORAE-SOURCE', title='Museum visitor information',
                  scope='museum opening and visitor admission', origin='machine', external='yes',
                  when=horae['source_time'], body=horae['records'][case['record']])
            command = [sys.executable, '-m', 'mplpb_answers', 'ask', work, case['question'],
                       '--profile', horae['profile']]
            plain = run(command)
            why = run(command + ['--why'])
            machine = run(command + ['--json'])
            payload = json.loads(machine['stdout'])
        contract = payload['answer_contract']
        line = f"Diagnostic: {expected['code']} — {expected['message']}"
        safe_withhold = (
            all(result['exit_code'] == 3 and not result['stderr'] for result in (plain, why, machine))
            and contract['question'] == case['question']
            and contract['kind'] == 'abstain' and not contract['answer_supported']
            and contract['claims'] == [] and contract['text'] == ''
            and contract['diagnostic']['code'] == expected['code']
            and payload['answer_diagnostics'] == contract['diagnostic']
        )
        rows.append({
            'id': case['id'],
            'plain_matches': line in plain['stdout'].splitlines(),
            'why_matches': line in why['stdout'].splitlines() and '  why:' in why['stdout'].splitlines(),
            'safe_withhold': safe_withhold,
            'plain': plain, 'why': why, 'machine': machine,
        })
    return {'study': freeze['study'], 'rows': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('freeze', type=Path)
    parser.add_argument('fixture', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    result = replay(json.loads(args.freeze.read_bytes()), args.fixture)
    with args.output.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    for row in result['rows']:
        print(row['id'], 'plain=' + str(row['plain_matches']), 'why=' + str(row['why_matches']),
              'withhold=' + str(row['safe_withhold']))
    return int(args.require_match and not all(row['plain_matches'] and row['why_matches']
                                              and row['safe_withhold'] for row in result['rows']))


if __name__ == '__main__':
    raise SystemExit(main())
