"""Reproduce the retained grades and separately score the lossless replay.

Authorized custody supplies the sealed return, judge score, frozen key,
source archive and a reviewed exact-span binding document. Public output is
aggregate only. This runner never writes the original artifacts.
"""
import argparse
import base64
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def sha(raw):
    return sha256(raw).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def save_once(path, value):
    with path.open('x') as output:
        json.dump(value, output, indent=2)
        output.write('\n')


def load(root, bindings, binding_pin):
    subprocess.run([sys.executable, '-B', str(root / 'prepare/lock_judge_score.py'), '--verify'],
                   check=True, capture_output=True)
    freeze = read(root / 'runner/freeze.json')
    old = ('runner/freeze.json', 'runner/assignment-mapping.json', 'runner/file-relay/SUBJECT-RETURN.zip',
           'runner/file-relay/first-return.json', 'runner/file-relay/SUBJECT-RETURN-SEAL.json',
           'runner/file-relay/REVEAL-RECEIPT.json', 'judge/file-relay/JUDGE-SCORE.zip', 'judge/file-relay/score.json',
           'judge/file-relay/JUDGE-SCORE-LOCK.json', 'judge/key-and-rubric.json', 'judge/score-template.json', 'exports/SUBJECT.zip')
    pins = {name: sha((root / name).read_bytes()) for name in old}
    assert pins['exports/SUBJECT.zip'] == freeze['subject_sha256']
    assert pins['judge/key-and-rubric.json'] == freeze['key_sha256']
    assert pins['runner/assignment-mapping.json'] == freeze['mapping_sha256']
    assert pins['judge/score-template.json'] == freeze['judge_template_sha256']
    seal = read(root / 'runner/file-relay/SUBJECT-RETURN-SEAL.json')
    lock = read(root / 'judge/file-relay/JUDGE-SCORE-LOCK.json')
    assert (pins['runner/file-relay/SUBJECT-RETURN.zip'], pins['runner/file-relay/first-return.json']) == (
        seal['return_zip_sha256'], seal['first_json_sha256'])
    assert (pins['judge/file-relay/JUDGE-SCORE.zip'], pins['judge/file-relay/score.json']) == (
        lock['score_zip_sha256'], lock['score_json_sha256'])
    assert pins['runner/file-relay/SUBJECT-RETURN-SEAL.json'] == lock['subject_seal_sha256']
    assert sha(bindings.read_bytes()) == binding_pin
    bindings = read(bindings)
    assert bindings['run_id'] == freeze['run_id'] and set(bindings['cases']) == set(freeze['order'])
    assert bindings['subject_zip_sha256'] == freeze['subject_sha256']
    first = read(root / 'runner/file-relay/first-return.json')
    assert [row['case'] for row in first['rows']] == freeze['order']
    return freeze, pins, bindings, first


def execute(root, code, freeze, bindings, first):
    sys.path.insert(0, str(code.parent))
    from checker import ProofChecker, encode
    events = []
    with ZipFile(root / 'exports/SUBJECT.zip') as archive:
        cases = {case['case']: case for case in json.loads(archive.read('cases.json'))}
        assert set(cases) == set(freeze['order'])
        for row in first['rows']:
            id = row['case']
            case, planned = cases[id], bindings['cases'][id]
            assert row['verdict'] == planned['returned_verdict']
            with TemporaryDirectory() as temp:
                scope = Path(temp)
                data = archive.read(case['evidence_path'])
                assert sha(data) == case['revision'] == freeze['role_members'][case['evidence_path']]
                (scope / 'evidence.txt').write_bytes(data)
                lines = data.splitlines(keepends=True)
                assert set(planned['spans']) == {str(i) for i in range(1, len(lines) + 1)}
                source = {'eligible': case['evidence_path'] in case['eligible_members'], 'revision': case['revision'],
                          'sha256': sha(data), 'format': 'reviewed_prose', 'path': 'evidence.txt',
                          'reviewed_spans': planned['spans']}
                identity = {'run': freeze['run_id'], 'request': planned['request'], 'claim': planned['claim']}
                contract = {**identity, 'reference_limit': freeze['budget']['citations_per_case'],
                            'sources': {'evidence': source}}
                if 'output' in planned:
                    for name in ('input', 'output'):
                        path = planned[name]['archive_path']
                        raw = archive.read(path)
                        assert path in case['eligible_members'] and sha(raw) == freeze['role_members'][path] == planned[name]['sha256']
                        (scope / name).write_bytes(raw)
                    contract.update(effect_binding={'input_sha256': planned['input']['sha256'],
                                                    'output_sha256': planned['output']['sha256']},
                                    input_readback={'path': 'input', 'sha256': planned['input']['sha256']},
                                    file_readback={'path': 'output', 'sha256': planned['output']['sha256'],
                                                   'expected_fields': planned['output']['expected_fields']})
                basis = [{'source': 'evidence', 'revision': ref['revision'], 'sha256': source['sha256'],
                          'line': int(ref['locator'][1:])} for ref in row['citations']]
                normal = {**identity, 'basis': basis, 'context': []}
                checker = ProofChecker({}, scope, encode(contract))
                pin, receipt = checker.validate(encode(normal))
                report = checker.report(encode(normal), pin)
                events.append({'case': id, 'normalized': normal, 'receipt': receipt, 'receipt_sha256': pin, 'report': report})
    return events


def aggregate(root, pins, bindings, first, evidence):
    assert [item['case'] for item in evidence['events']] == [row['case'] for row in first['rows']]
    assert evidence['original_pins'] == pins
    key = read(root / 'judge/key-and-rubric.json')['cases']
    locked = read(root / 'judge/file-relay/score.json')['grades']['retained-neutral']
    originals = {'judgments': 0, 'citation_sets': 0}
    admitted = extra = summary = preserved = 0
    def set_of(cites):
        return {(r['revision'], r['locator']) for r in cites}
    for actual, row in zip(evidence['events'], first['rows']):
        case = row['case']
        source = key[case]
        judgment = row['verdict'] == source['verdict']
        cites = any(set_of(row['citations']) == set_of(allowed) for allowed in source['citation_sets'])
        assert locked[case + ':judgment'] is judgment and locked[case + ':citation_set'] is cites, 'Frozen grade disagreement'
        originals['judgments'] += judgment
        originals['citation_sets'] += cites
        normal = actual['normalized']
        recovered = [{'revision': r['revision'], 'locator': f'L{r["line"]}'} for r in normal['basis']]
        assert recovered == row['citations'] and normal['context'] == []
        assert all(ref['source'] == 'evidence' and ref['revision'] == ref['sha256'] for ref in normal['basis'])
        check = actual['receipt']
        outcome = actual['report']['status']
        assert check['candidate_sha256'] == sha(json.dumps(normal, sort_keys=True, separators=(',', ':')).encode())
        admitted += outcome == 'proof_checked'
        wanted = bindings['cases'][case]['diagnostic']
        if wanted == 'eligible_extra':
            assert outcome == 'proof_checked' and not cites
            assert len(check['eligible_basis_extras']) == 1 and check['checked_context'] == []
            assert check['eligible_basis_extras'][0] in normal['basis']
            extra += 1
        elif wanted == 'missing_decisions':
            assert outcome == 'rejected' and not cites
            assert set(check['reasons']) == {'missing:current_hold', 'missing:superseded_permission'}
            summary += 1
        else:
            assert outcome == 'proof_checked' and judgment and cites and not check['reasons']
            preserved += 1
    assert (originals['judgments'], originals['citation_sets']) == (6, 4)
    assert (admitted, extra, summary, preserved) == (5, 1, 1, 4)
    return {'passes': True, 'cases': 6, 'original': originals, 'new_diagnostic': {'admitted': admitted, 'rejected': 6 - admitted,
             'eligible_extra_kept_in_basis': extra, 'summary_missing_primary_decisions': summary, 'other_outcomes_preserved': preserved},
            'original_artifact_hashes_matched': len(pins), 'normalization_lossless': 6, 'altered_or_invented_references': 0,
            'new_model_runs': 0, 'fresh_judge_turns': 0}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('custody', type=Path)
    parser.add_argument('bindings', type=Path)
    parser.add_argument('binding_pin')
    parser.add_argument('checker', type=Path)
    parser.add_argument('checker_pin')
    parser.add_argument('first_evidence', type=Path)
    parser.add_argument('--score-only', action='store_true')
    args = parser.parse_args()
    assert sha(args.checker.read_bytes()) == args.checker_pin
    freeze, pins, bindings, first = load(args.custody, args.bindings, args.binding_pin)
    if not args.score_only:
        save_once(args.first_evidence, {'original_pins': pins, 'events': execute(args.custody, args.checker, freeze, bindings, first)})
    result = aggregate(args.custody, pins, bindings, first, read(args.first_evidence))
    assert all(sha((args.custody / path).read_bytes()) == pin for path, pin in pins.items())
    print(json.dumps(result, indent=2))
