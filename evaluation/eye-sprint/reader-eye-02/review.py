"""Serve shared trace cases and count per-case lookups."""

import argparse
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_bytes())


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def append(path, entry):
    path.parent.mkdir(exist_ok=True)
    with path.open('a', encoding='utf-8') as out:
        out.write(json.dumps(entry, ensure_ascii=False) + '\n')


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('reviewer')
parser.add_argument('operation', choices=('start', 'case', 'lookup', 'submit'))
parser.add_argument('case', nargs='?')
parser.add_argument('document', nargs='?')
args = parser.parse_args()
assignment = read('assignments.json').get(args.reviewer)
if assignment is None:
    parser.error('Unknown reviewer')
returned = ROOT / 'returns' / f'{args.reviewer}.jsonl'
lookups = ROOT / 'lookups' / f'{args.reviewer}.jsonl'
done = rows(returned)
if args.operation == 'start':
    print('Case order:', ' '.join(assignment['order']))
    print('Next case:', assignment['order'][len(done)] if len(done) < len(assignment['order']) else 'complete')
    raise SystemExit(0)
if len(done) >= len(assignment['order']) or args.case != assignment['order'][len(done)]:
    parser.error('Only the next unsubmitted case is available')
sealed = read('cases.json')
case = sealed['cases'][args.case]
if args.operation == 'case':
    print(case['title'])
    print(f"Up to {sealed['maximum_lookups']} document reads for this case.")
    for ident, doc in case['documents'].items():
        print(ident, doc['label'])
    if assignment['mode'] == 'eye':
        print('Reader Eye report:')
        print(json.dumps(read('report.json')[args.case], indent=2, ensure_ascii=False))
elif args.operation == 'lookup':
    doc = case['documents'].get(args.document)
    if doc is None:
        parser.error('Unknown document')
    used = sum(row['case'] == args.case and row['served'] for row in rows(lookups))
    allowed = used < sealed['maximum_lookups']
    append(lookups, {'case': args.case, 'document': args.document, 'served': allowed})
    if not allowed:
        raise SystemExit('Lookup budget exhausted')
    print(f'Lookup {used + 1}')
    print(json.dumps(doc, indent=2, ensure_ascii=False))
else:
    answer = json.load(sys.stdin)
    required = {'last_confirmed', 'first_stop', 'diagnostic', 'cause', 'return', 'native_citation', 'evidence', 'unresolved'}
    if set(answer) != required:
        parser.error('Use all required response fields')
    if not isinstance(answer['evidence'], list):
        parser.error('Evidence must be a list')
    answer['case'] = args.case
    append(returned, answer)
    print('First response recorded for', args.case)
