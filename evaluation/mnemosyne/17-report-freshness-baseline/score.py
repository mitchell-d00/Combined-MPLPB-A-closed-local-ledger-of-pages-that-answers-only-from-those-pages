"""Independently score first report-time traces against frozen packet bytes."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys


def read(path):
    return json.loads(path.read_bytes())


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def inventory(directory):
    return {p.relative_to(directory).as_posix(): digest(p.read_bytes())
            for p in sorted(directory.rglob('*')) if p.is_file()}


def score(root, evidence):
    packet = read(root / 'expected.json')
    first = read(evidence)['probes']
    assert [row['id'] for row in first] == [w['id'] for w in packet['probes']]
    outcomes = []
    for want, e in zip(packet['probes'], first):
        id = want['id']
        if 'execution_error' in e:
            outcomes.append({'id': id, 'structural': False, 'matches_current': False, 'error': e['execution_error']})
            continue
        case = root / id
        candidate = (case / 'candidate.json').read_bytes()
        contract = (case / 'contract.json').read_bytes()
        config = json.loads(contract)
        plan = read(case / 'probe.json')
        expected_files = inventory(case)
        after = dict(expected_files)
        sequence = ['validation']
        mutation = plan.get('mutation')
        exact_mutation = True
        if mutation:
            sequence.append('mutation')
            path = mutation['path']
            if mutation['operation'] == 'delete':
                del after[path]
                exact_mutation = 'changed_bytes_b64' not in e
            else:
                mutated = (case / path).read_bytes() + mutation['suffix'].encode()
                after[path] = digest(mutated)
                exact_mutation = base64.b64decode(e['changed_bytes_b64'], validate=True) == mutated
        sequence.append('report')
        seal = e['validation']
        pin = e['validation_sha256']
        matching = e['supplied_receipt_sha256'] == pin
        status = e['report']['status']
        file_rule = config.get('file_readback')
        observed = e['report'].get('current_reread', {})
        checks = {
            'initial_acceptance': seal['status'] == 'accepted',
            'exact_original_candidate': base64.b64decode(e['candidate_b64'], validate=True) == candidate,
            'binding': seal['contract_sha256'] == e['contract_sha256'] == digest(contract) and
                        seal['candidate_sha256'] == digest(candidate) and pin == digest(canonical(seal)),
            'ordering': e['sequence'] == sequence,
            'exact_intervening_mutation': exact_mutation and e['before_report'] == after,
            'no_runtime_mutations': e['before_validation'] == e['before_mutation'] == expected_files and
                                    e['after_report'] == after,
            'receipts_retained': e['ledger_before_report'] == e['ledger_after_report'] and
                                  e['ledger_before_report'].get(pin) == pin,
        }
        if file_rule:
            readback = seal['file_readback']
            checks['verified_original_output'] = (
                readback['sha256'] == file_rule['sha256'] == expected_files[file_rule['path']] and
                readback['fields'] == read(case / file_rule['path']))
        if plan.get('foreign'):
            foreign = e['foreign_validation']
            checks['foreign_was_genuine'] = foreign['status'] == 'accepted' and foreign['request'] != config['request'] and (
                e['supplied_receipt_sha256'] == e['foreign_receipt_sha256'] == digest(canonical(foreign)))
        elif plan.get('omit_receipt'):
            checks['receipt_omitted'] = e['supplied_receipt_sha256'] is None
        else:
            checks['supplied_matching_receipt'] = matching
        if packet['policy'] == 'current-at-report-v1':
            if status == 'proof_checked':
                checks['reread_boundary_observed'] = observed.get('status') == 'verified' and all(
                    after[config['sources'][ref['source']]['path']] == ref['sha256']
                    for ref in json.loads(candidate)['basis'] + json.loads(candidate)['context'])
                if file_rule:
                    checks['exact_final_output'] = observed['file_readback']['sha256'] == after[file_rule['path']]
            if mutation and want['current'] == 'held':
                failures = observed.get('reasons', [])
                checks['reread_cause'] = observed.get('status') == 'rejected' and want['cause'] in failures
        correct = (status == 'proof_checked') == (want['current'] == 'proof_checked')
        if status == 'proof_checked':
            checks['admission_binding'] = matching and e['report']['receipt_sha256'] == pin
        outcomes.append({'id': id, 'report': status, 'initial_validation': seal['status'], 'checks': checks,
                         'structural': all(checks.values()), 'matches_current': correct,
                         'stale_admitted': bool(mutation and want['current'] == 'held' and status == 'proof_checked')})
    structural = all(x['structural'] for x in outcomes)
    hits = sum(x['matches_current'] for x in outcomes)
    stale = sum(x.get('stale_admitted', False) for x in outcomes)
    controls = all(x['matches_current'] for x in outcomes if x['id'] in packet.get('required_controls', []))
    return {'cases': len(outcomes), 'correct_current': hits, 'stale_admissions': stale,
            'structural_checks': structural, 'required_controls': controls,
            'pass_current': structural and hits == len(outcomes),
            'baseline_prerequisite': (structural and controls and stale > 0) if packet['policy'] == 'snapshot' else None,
            'outcomes': outcomes}


if __name__ == '__main__':
    print(json.dumps(score(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))
