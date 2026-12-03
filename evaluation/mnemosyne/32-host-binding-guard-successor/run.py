"""Retain exact process bytes before collecting the frozen lab evidence."""
from base64 import b64decode
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
legacy = here.parent / '20-host-route-baseline'
sys.path[:0] = [str(legacy), str(here.parent / '21-host-route-storage-baseline')]
from worker import inventory
from storage import budget, capacity, verify_scope


def save_process_return(directory, stdout, stderr, outcome):
    directory.mkdir()
    for filename, data in (
        ('stdout.bin', stdout),
        ('stderr.bin', stderr),
        ('process.json', (json.dumps(outcome, indent=2) + '\n').encode()),
    ):
        with (directory / filename).open('xb') as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())


def read_receipt(event, home):
    response = event.get('result') or {}
    response = response.get('current', {}) if 'native_audit' in response else response
    if 'audit_return' in response:
        response = response['audit_return'].get('current', {})
    receipt = response.get('receipt')
    if not receipt:
        return None
    identifier = receipt['id']
    if len(identifier) != 32 or any(character not in '0123456789abcdef' for character in identifier):
        raise ValueError('invalid observation receipt identifier')
    name = f'current-state/observations/{identifier}.json'
    entry = event['after'][name]
    raw = b64decode(entry['b64'], validate=True)
    if sha256(raw).hexdigest() != entry['sha256'] or entry['sha256'] != receipt['sha256']:
        raise ValueError('emitted receipt bytes do not match the receipt digest')
    if event['action']['op'] != 'setup' and (home / name).read_bytes() != raw:
        raise ValueError('current report receipt did not match independent file readback')
    envelope = json.loads(raw)
    record = envelope['record']
    for field in ('id', 'policy', 'scope'):
        if record[field] != receipt[field]:
            raise ValueError(f'emitted receipt does not match declared {field}')
    return envelope


def run(plan, destination):
    destination.mkdir(exist_ok=False)
    raw_returns = destination.with_name(destination.name + '-raw')
    raw_returns.mkdir(exist_ok=False)
    root = Path(os.environ['TMPDIR']).resolve(strict=True)
    measured = capacity(root)
    frozen = json.loads((here.parent / '21-host-route-storage-baseline/preflight.json').read_bytes())['capacity']
    assert (measured['root'], measured['device']) == (frozen['root'], frozen['device'])
    prior = {}
    with TemporaryDirectory(prefix='mnemosyne-0074-', dir=root) as tmp:
        sandbox = Path(tmp)
        verify_scope(root, sandbox, measured['device'])
        for case in plan['cases']:
            home = sandbox / case['id']
            observations = []
            result_path = destination / (case['id'] + '.json')
            case_returns = raw_returns / case['id']
            case_returns.mkdir()
            for episode, schedule in enumerate(case['episodes'], start=1):
                actions = []
                for original in schedule['actions']:
                    action = dict(original)
                    if 'receipt_from_case' in action:
                        action['presented_receipt'] = prior[action['receipt_from_case']]
                    if action.get('receipt_from_own_prior'):
                        paths = sorted((home / 'current-state/observations').glob('*.json'))
                        assert len(paths) == 1
                        action['presented_receipt'] = json.loads(paths[0].read_bytes())
                    actions.append(action)
                payload = json.dumps({'spec': case['spec'], 'actions': actions}, separators=(',', ':'))
                command = [sys.executable, '-B', str(legacy / 'worker.py'), str(home)]
                if plan.get('adapter'):
                    command.append(str((here / plan['adapter']).resolve()))
                before = inventory(home)
                try:
                    execution = subprocess.run(command, input=payload.encode(), capture_output=True, env=dict(os.environ), timeout=plan['timeout_seconds'])
                    stdout, stderr = execution.stdout, execution.stderr
                    observation = {'exit': execution.returncode, 'timeout': False}
                except subprocess.TimeoutExpired as error:
                    stdout, stderr = error.stdout or b'', error.stderr or b''
                    observation = {'exit': None, 'timeout': True}
                save_process_return(case_returns / f'{episode:02d}', stdout, stderr, observation)
                observation.update(command=command, stdin=payload, stdout=stdout.decode(), stderr=stderr.decode(),
                                   before=before, after=inventory(home))
                if home.exists():
                    observation['actual_case_root'] = verify_scope(root, home, measured['device'])
                source = home / 'source'
                if source.exists():
                    observation['actual_repository'] = verify_scope(root, source, measured['device'])
                observation['allocated_bytes'] = budget(sandbox)
                observation['capacity'] = capacity(root)
                observations.append(observation)
                for line in observation['stdout'].splitlines():
                    event = json.loads(line)
                    receipt = read_receipt(event, home)
                    if receipt is not None:
                        prior[case['id']] = receipt
                if observation['exit'] != schedule.get('exit', 0):
                    break
            with result_path.open('x') as out:
                json.dump({'case': case['id'], 'episodes': observations}, out, indent=2)
                out.write('\n')
    print(f'Retained first processes for {len(plan["cases"])} cases.')


if __name__ == '__main__':
    run(json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]))
