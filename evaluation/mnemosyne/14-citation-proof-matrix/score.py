"""Score retained events against frozen expectations without calling the checker."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys


def digest(raw):
    return sha256(raw).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def assess(root, evidence):
    spec = read(root / 'expected.json')
    first = read(evidence)['probes']
    assert [row['probe'] for row in first] == [row['probe'] for row in spec['probes']]
    dispositions = []
    by_id = {row['probe']: row for row in first}
    for want, row in zip(spec['probes'], first):
        id = row['probe']
        folder = root / id
        exact = (folder / 'candidate.json').read_bytes()
        contract = read(folder / 'contract.json')
        receipt = row.get('validation', {})
        reason = want['reason']
        report = row.get('report', {})
        outcome = report.get('status')
        bound = receipt.get('contract_sha256') == row['contract_sha256'] and receipt.get('candidate_sha256') == digest(exact)
        options = read(folder / 'probe.json')
        readonly = row['before'] == row['after']
        independent = {p.relative_to(folder).as_posix(): digest(p.read_bytes())
                       for p in folder.rglob('*') if p.is_file()}
        checks = {
            'status': outcome == want['status'],
            'exact_first_candidate': base64.b64decode(row['candidate_b64'], validate=True) == exact,
            'exact_contract': row['contract_sha256'] == digest((folder / 'contract.json').read_bytes()),
            'receipt': bound if not options.get('report_only') else not receipt,
            'reason': reason is None or reason == report.get('reason') or reason in receipt.get('reasons', []),
            'no_writes': readonly and row['after'] == independent,
            'no_execution_failure': 'execution_error' not in row,
        }
        if outcome == 'proof_checked':
            checks['report_admission'] = (receipt.get('status') == 'accepted' and
                 report['receipt_sha256'] == row['validation_sha256'] == row['supplied_receipt_sha256'] and
                 report['candidate_sha256'] == digest(exact))
        if 'use_receipt' in options:
            foreign = by_id[options['use_receipt']]
            checks['foreign_receipt_truly_accepted'] = (
                row['supplied_receipt_sha256'] == foreign['validation_sha256'] and
                foreign['validation']['status'] == 'accepted' and
                foreign['contract_sha256'] != row['contract_sha256'])
        if 'file_readback' in contract:
            resource = contract['file_readback']
            actual = folder / resource['path']
            exists = actual.is_file()
            checks['actual_file_membership'] = exists == want['file_present']
            if exists and want['status'] == 'proof_checked':
                document = read(actual)
                checks['actual_file_readback'] = (digest(actual.read_bytes()) == resource['sha256'] and
                    resource['expected_fields'] == document == receipt.get('file_readback', {}).get('fields'))
        dispositions.append({'probe': id, 'status': outcome, 'checks': checks, 'pass': all(checks.values())})
    equivalence = []
    for pair in spec.get('comparisons', []):
        left = read(root / pair['left'] / 'candidate.json')[pair['field']]
        right = read(root / pair['right'] / 'candidate.json')[pair['field']]
        equivalence.append(left == right)
    cases = {row['probe'].split('-', 1)[0] for row in dispositions}
    passed = {case for case in cases if all(row['pass'] for row in dispositions if row['probe'].split('-', 1)[0] == case)}
    positives = sum(row['status'] == 'proof_checked' for row in dispositions)
    return {'cases': len(cases), 'passed_cases': len(passed), 'positives': positives,
            'negative_probes': len(first) - positives, 'basis_comparisons': equivalence,
            'pass': len(cases) == len(passed) == spec['cases'] and positives == spec['positives'] and all(equivalence),
            'probes': dispositions}


if __name__ == '__main__':
    print(json.dumps(assess(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))
