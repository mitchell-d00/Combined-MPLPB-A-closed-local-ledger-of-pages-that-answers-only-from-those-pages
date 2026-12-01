"""Score the first two lines of the frozen Horae withholds in both CLI modes."""

import argparse
import json
from pathlib import Path

from replay_cli import replay


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('order_freeze', type=Path)
    parser.add_argument('cli_freeze', type=Path)
    parser.add_argument('horae_freeze', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    order = json.loads(args.order_freeze.read_bytes())
    cli = json.loads(args.cli_freeze.read_bytes())
    cases = cli['cases']
    if [case['id'] for case in cases] != order['case_ids']:
        raise ValueError('The CLI case IDs must match the frozen order check')
    result = replay(cli, args.horae_freeze)
    result['study'] = order['study']
    for row, case in zip(result['rows'], cases, strict=True):
        for mode in ('plain', 'why'):
            stdout = row[mode]['stdout']
            lines = stdout.splitlines()
            row[mode + '_order_matches'] = (
                lines[:2] == [order['heading'], case['message']]
                and order['excluded_text'] not in stdout
                and lines.count(case['message']) == 1
                and ('  why:' in lines) == (mode == 'why')
            )
        print(row['id'], 'plain=' + str(row['plain_order_matches']),
              'why=' + str(row['why_order_matches']), 'withhold=' + str(row['safe_withhold']))
    with args.output.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    return int(args.require_match and not all(row['plain_order_matches'] and row['why_order_matches']
                                              and row['safe_withhold'] for row in result['rows']))


if __name__ == '__main__':
    raise SystemExit(main())
