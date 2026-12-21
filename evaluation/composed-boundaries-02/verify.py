"""Offline verification of retained outcomes and identities; no native/model rerun."""
import gzip
import hashlib
import json
from pathlib import Path

HOME = Path(__file__).resolve().parent

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def verify():
    freeze = load(HOME/'FREEZE.json')
    for name, expected in freeze['files'].items():
        assert hashlib.sha256((HOME/name).read_bytes()).hexdigest() == expected, name
    cases = load(HOME/'cases.json')
    assert len(cases) == 64
    for label in ['python38-first','python310-first','python312-first']:
        folder = HOME/'attempts'/label
        receipt = load(folder/'raw-compression.json')
        compressed = (folder/'cases.jsonl.gz').read_bytes()
        raw = gzip.decompress(compressed)
        assert hashlib.sha256(compressed).hexdigest() == receipt['gzip_sha256']
        assert hashlib.sha256(raw).hexdigest() == receipt['raw_sha256']
        rows = [json.loads(line) for line in raw.decode('utf-8').splitlines()]
        assert [r['case'] for r in rows] == cases
        # Check semantic fields independently of the harness's stored booleans.
        ready_count = withhold_count = 0
        failed = []
        for row in rows:
            case = row['case']
            if case['kind'] == 'composition':
                artifact = {'intact':'intact','restored':'intact','deleted':'unavailable','edited':'changed','symlink':'unsafe'}[case['artifact']]
                expected = [('baseline',True,'intact',True,True),
                            ('changed',case['expected_changed_ready'],artifact,case['source']=='current',case['task']=='original'),
                            ('restored',case['expected_restored_ready'],'intact',case['source']=='current',case['task']=='original')]
                for phase,ready,artifact,source,task in expected:
                    obs = row['checkpoints'][phase]
                    assert obs['outcome'] == 'returned' and obs['process_exit_code'] == 0
                    assert obs['audit_unchanged'] and obs['audit_sha256_before'] == obs['audit_sha256_after']
                    assert obs['adapter_attempts'] == obs['dispatches_performed'] == 0
                    output, = obs['outputs']
                    for key, value in {'historical_action_state':'completed','historical_execution':'passed',
                        'current_artifact':artifact,'current_source_eligible':source,
                        'current_contract_matches':task,'current_readiness':'ready' if ready else 'withheld',
                        'dispatch_permitted':False,'delivery_verified':False,'deployment_verified':False}.items():
                        assert output[key] == value, (label,case['id'],phase,key)
                if case['expected_changed_ready']: ready_count += 1
                else: withhold_count += 1
                assert row['initial_adapter_calls'] == 1
                if case['occupant'] == 'successor':
                    obs=row['old_credential_probe']
                    assert obs['exception'] == 'Denied' and obs['audit_unchanged'] and obs['adapter_attempts'] == 0
            else:
                obs = row['observation']
                assert obs['outcome'] == 'exception' and obs['exception'] == 'Denied'
                assert obs['adapter_attempts'] == row['initial_adapter_calls'] == 0
                assert obs['audit_unchanged'] and obs['audit_sha256_before'] == obs['audit_sha256_after']
            if not row['passed']: failed.append(case['id'])
        assert (ready_count,withhold_count) == (4,56)
        summary = load(folder/'summary.json')
        assert summary['failed'] == failed and summary['passed'] == 64-len(failed)
        print(label,summary['passed'],'/64; changed checkpoint ready controls',ready_count,'withhold controls',withhold_count)
    print('PASS: retained semantic outcomes and raw-byte identities. Not independent adjudication or new inference.')


if __name__ == '__main__':
    verify()
