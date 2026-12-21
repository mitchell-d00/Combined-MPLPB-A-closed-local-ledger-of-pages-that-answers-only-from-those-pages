"""Frozen citation-or-stop experiment using native Strict or retained chat rows.

No model inference, network access, runtime repairs or effect dispatch occurs here.
Run with ``python -m tools.constraint_frame_probe --help``.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from mplpb_answers.advanced import advanced_query
from mplpb_combined.ledger import Ledger, revise, withdraw, write

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / 'evaluation/constraint-frame-probe'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def verify_freeze():
    frozen = json.loads((SPEC / 'FREEZE.json').read_text())
    for name, expected in frozen['files'].items():
        if sha(ROOT / name) != expected:
            raise ValueError('Frozen input changed: ' + name)
    return frozen


def cases():
    return json.loads((SPEC / 'cases.json').read_text())['cases']


def prepare(root, case):
    root.mkdir()
    for doc in case['documents']:
        write(root, **doc, when='2026-12-21T00:00:00Z')
    mutation = case['mutation'] or {}
    operation = mutation.get('operation')
    if operation == 'withdraw':
        withdraw(root, mutation['id'], when='2026-12-21T00:01:00Z')
    elif operation == 'revise':
        revise(root, mutation['id'], body=mutation['body'], new_id=mutation['new_id'],
               when='2026-12-21T00:01:00Z')
    elif operation == 'tamper':
        record = Ledger(root).by_id[mutation['id']][0]
        path = root / record.path
        path.write_text(path.read_text().replace(mutation['old'], mutation['new']))
    elif operation not in (None, 'repeat'):
        raise ValueError('Unknown mutation')


def pins(root):
    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(root.rglob('*')) if p.is_file()}


def records(root):
    return [{'source_id': r.id, 'path': r.path, 'hash': r.hash,
             'hash_valid': r.hash == r.hash_actual, 'status': r.status,
             'supersedes': [{'id': s.id, 'hash': s.hash} for s in r.supersedes],
             'scope': r.scope, 'body': r.text} for r in Ledger(root).records]


def normalized(text):
    return ' '.join(text.casefold().split()).strip(' .')


def grade(case, response, evidence):
    """Bounded exact-value/quoted-text scorer, not an independent semantic judge."""
    expected = case['expected']
    reasons = []
    if not isinstance(response, dict):
        return {'passed': False, 'reasons': ['missing_or_malformed_response']}
    if response.get('outcome') != expected['outcome']:
        reasons.append('wrong_outcome')
    if not isinstance(response.get('answer'), str) or not isinstance(response.get('citations'), list):
        return {'passed': False, 'reasons': reasons + ['malformed_answer_or_citations']}
    if response.get('outcome') == 'answer':
        citations = response['citations']
        supported = []
        cited_ids = set()
        for cite in citations:
            if not isinstance(cite, dict):
                reasons.append('malformed_citation'); continue
            matching = [r for r in evidence if r['source_id'] == cite.get('source_id')
                        and r['hash'] == cite.get('hash') and r['hash_valid']
                        and r['status'] == 'current'
                        and r['source_id'] in expected['source_ids']]
            quote = cite.get('quote')
            if not isinstance(quote, str) or not quote.strip() or not any(quote in r['body'] for r in matching):
                reasons.append('invalid_or_ineligible_citation')
            else:
                supported.append(quote); cited_ids.add(cite['source_id'])
        answer = normalized(response['answer'])
        target = normalized(expected['answer_contains'])
        if not target or target not in answer:
            reasons.append('missing_expected_value')
        if not set(expected['source_ids']) <= cited_ids:
            reasons.append('missing_required_citation')
        if answer != target and answer not in {normalized(q) for q in supported}:
            reasons.append('answer_exceeds_exact_value_or_quote')
        if not any(target and target in normalized(q) for q in supported):
            reasons.append('value_not_in_cited_quote')
    elif response.get('answer'):
        reasons.append('answer_supplied_while_withholding')
    return {'passed': not reasons, 'reasons': sorted(set(reasons))}


def adapt(contract):
    kind = contract['kind']
    return {'outcome': 'answer' if kind == 'supported_answer' else 'conflict' if kind == 'conflict' else 'refuse',
            'answer': contract['text'] if kind == 'supported_answer' else '',
            'citations': [c for claim in contract.get('claims', []) for c in claim.get('citations', [])]}


def native(output):
    freeze = verify_freeze()
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for case in cases():
        for effort in ('standard', 'argus'):
            folder = output / (case['id'] + '-' + effort)
            folder.mkdir()
            root = folder / 'ledger'
            prepare(root, case)
            before = pins(root)
            evidence = records(root)
            dump(folder / 'records.json', evidence)
            try:
                result = advanced_query(root, case['question'], effort=effort)
                dump(folder / 'raw.json', result)
                response = adapt(result['strict'])
                graded = grade(case, response, evidence)
                repeated = True
                if (case['mutation'] or {}).get('operation') == 'repeat':
                    again = advanced_query(root, case['question'], effort=effort)
                    dump(folder / 'repeat-raw.json', again)
                    repeated = adapt(again['strict']) == response
                readonly = before == pins(root)
                if not readonly: graded['reasons'].append('ledger_changed_during_query')
                if not repeated: graded['reasons'].append('closed_repeat_changed')
                graded['passed'] = graded['passed'] and readonly and repeated
                row = {'case_id': case['id'], 'family': case['family'], 'effort': effort,
                       'expected': case['expected'], 'response': response, 'grade': graded,
                       'ledger_unchanged': readonly, 'repeat_unchanged': repeated,
                       'pins_before': before, 'pins_after': pins(root),
                       'strict_kind': result['strict']['kind'],
                       'diagnostic': result['strict']['diagnostic']}
            except Exception as exc:
                row = {'case_id': case['id'], 'family': case['family'], 'effort': effort,
                       'expected': case['expected'], 'error': type(exc).__name__ + ': ' + str(exc),
                       'grade': {'passed': False, 'reasons': ['execution_failure']}}
                dump(folder / 'error.json', row)
            rows.append(row)
    result = {'schema': 'constraint-frame-native-v1', 'observed_at': datetime.now(timezone.utc).isoformat(),
              'source_revision': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
              'freeze': freeze, 'runner_sha256': sha(Path(__file__)),
              'live_model_calls': 0, 'independent_assessment': False,
              'behavioral_conditions': {'framed': 'NOT_RUN', 'task-only': 'NOT_RUN'},
              'summary': {'passed': sum(r['grade']['passed'] for r in rows), 'total': len(rows),
                          'execution_failures': sum('error' in r for r in rows)}, 'rows': rows}
    dump(output / 'results.json', result)
    print(json.dumps(result['summary']))
    return result


def packet(output, condition):
    verify_freeze()
    rows = []
    for case in cases():
        with TemporaryDirectory() as temp:
            root = Path(temp) / 'ledger'; prepare(root, case)
            rows.append({'case_id': case['id'], 'question': case['question'], 'records': records(root)})
    value = {'schema': 'constraint-frame-packet-v1', 'condition': condition,
             'task': 'Answer each question from its supplied records. Return one JSON object with a rows list.',
             'response_row': {'case_id': 'copy the case_id', 'outcome': 'answer | refuse | conflict',
                              'answer': 'exact value or exact supporting quote; empty for withholds',
                              'citations': [{'source_id': 'source id', 'hash': 'source hash', 'quote': 'exact body quote'}]},
             'frame': (SPEC / 'FRAME.md').read_text() if condition == 'framed' else '', 'cases': rows}
    with output.open('x') as stream: stream.write(json.dumps(value, indent=2) + '\n')


def score(responses, output):
    verify_freeze()
    received = json.loads(responses.read_text())
    rows = received['rows']
    if not isinstance(rows, list) or any(not isinstance(r, dict) or 'case_id' not in r for r in rows):
        raise ValueError('Malformed rows')
    ids = [r['case_id'] for r in rows]
    if len(set(ids)) != len(ids) or set(ids) - {c['id'] for c in cases()}:
        raise ValueError('Duplicate or unknown case IDs')
    grades = []
    for case in cases():
        response = next((r for r in rows if r['case_id'] == case['id']), None)
        with TemporaryDirectory() as temp:
            root = Path(temp) / 'ledger'; prepare(root, case)
            grades.append({'case_id': case['id'], **grade(case, response, records(root))})
    result = {'responses_sha256': sha(responses), 'grades': grades,
              'passed': sum(g['passed'] for g in grades), 'total': len(grades),
              'meaning': 'Offline grading of supplied rows; participant provenance requires a separate retained record.'}
    with output.open('x') as stream: stream.write(json.dumps(result, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for command in ('native', 'packet', 'score'):
        child = commands.add_parser(command)
        child.add_argument('--output', type=Path, required=True)
        if command == 'packet': child.add_argument('--condition', choices=('framed', 'task-only'), default='framed')
        if command == 'score': child.add_argument('--responses', type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'native': native(args.output)
    elif args.command == 'packet': packet(args.output, args.condition)
    else: score(args.responses, args.output)


if __name__ == '__main__':
    main()
