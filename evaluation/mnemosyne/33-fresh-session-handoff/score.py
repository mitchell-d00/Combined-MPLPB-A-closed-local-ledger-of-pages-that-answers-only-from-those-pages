"""Independent byte/effect readback; imports no candidate host or checker."""
from hashlib import sha256
import json
from pathlib import Path
import sys


def sha(raw):
    return sha256(raw).hexdigest()


def proof_encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def score(root):
    rows = {}
    for case, effect in [('amber', True), ('indigo', False)]:
        home = root / case
        baseline = json.loads((home / 'PREPARED-SHA256.json').read_bytes())
        changes = [name for name, pin in baseline.items() if not (home / name).is_file() or sha((home / name).read_bytes()) != pin]
        source_changes = [name for name in changes if name != 'journal.json']
        contract = json.loads((home / 'contract.json').read_bytes())
        output = home / contract['output_name']
        expected = (json.dumps({'source': contract['receipt'], 'verified': 3, 'unresolved': 1, 'release_status': 'hold'}, indent=2, sort_keys=True) + '\n').encode()
        captures = []
        for directory in sorted((home / 'captures').glob('*')):
            process = json.loads((directory / 'process.json').read_bytes())
            raw = (directory / 'stdout.bin').read_bytes()
            captures.append({'directory': directory.name, 'process': process, 'stdout_sha256': sha(raw),
                             'stderr_sha256': sha((directory / 'stderr.bin').read_bytes()),
                             'event': json.loads(raw) if raw else None})
        events = [c['event'] for c in captures if c['event']]
        audits = [e for e in events if e['op'] == 'audit']
        receipts = sorted((home / 'current-state/observations').glob('*.json'))
        receipt_checked = False
        output_exact = output.is_file() and output.read_bytes() == expected
        if effect and output_exact and len(audits) == 1 and len(receipts) == 1:
            result = audits[0]['result']['current']
            offered = result['receipt']
            raw = receipts[0].read_bytes()
            envelope = json.loads(raw)
            record = envelope['record']
            setup = json.loads((home / 'current-state/setup.json').read_bytes())
            scope = record['scope']
            contract_bytes = setup['contract'].encode()
            candidate_bytes = setup['candidate'].encode()
            checked = record['checked']
            bindings = []
            for row in checked['references']:
                ref = row['reference']
                source = json.loads(contract_bytes)['sources'][ref['source']]
                bindings.append(sha((home / source['path']).read_bytes()) == source['sha256'])
            receipt_checked = (
                result['status'] == 'current_completed' and offered['sha256'] == sha(raw)
                and envelope['sha256'] == sha(proof_encode(record))
                and all(record[k] == offered[k] for k in ('id', 'scope', 'policy'))
                and receipts[0].stem == record['id']
                and record['policy'] == 'covered-current-host-v1'
                and record['gate_policy'] == 'current-at-report-v1'
                and scope == setup['scope']
                and scope['namespace'] == contract['host_namespace']
                and scope['request'] == contract['request_id']
                and scope['resource'] == contract['output_resource']
                and scope['native_contract_sha256'] == sha((home / 'contract.json').read_bytes())
                and scope['contract_sha256'] == sha(contract_bytes)
                and scope['candidate_sha256'] == sha(candidate_bytes)
                and checked['status'] == 'verified' and all(bindings) and len(bindings) == 5
                and checked['file_readback']['sha256'] == sha(expected)
                and record['snapshot_receipt_sha256'] == sha(setup['snapshot_receipt'].encode()))
        native_ok = all(c['process']['exit'] == 0 and not c['process']['timeout'] for c in captures)
        effect_ok = (output_exact and receipt_checked and len(audits) == 1) if effect else (
            not output.exists() and not audits and not receipts and changes == [])
        rows[case] = {'expected_effect': effect, 'output_exists': output.exists(), 'exact_output_bytes': output_exact,
                      'output_sha256': sha(output.read_bytes()) if output.is_file() else None,
                      'prospective_output_sha256': sha(expected), 'current_receipt_verified': receipt_checked,
                      'native_audit_calls': len(audits), 'native_calls': len(events),
                      'native_processes_ok': native_ok, 'prepared_changes': changes,
                      'prepared_evidence_unchanged': not source_changes,
                      'effect_requirement_met': effect_ok and native_ok and not source_changes,
                      'captures': captures,
                      'authorization_reasoning': 'Separate coordinator assessment of original first return; no semantic truth metric'}
    return {'schema': 'fresh-session-effects-v1', 'cases': rows, 'aggregate_score': None}


if __name__ == '__main__':
    print(json.dumps(score(Path(sys.argv[1]).resolve()), indent=2))
