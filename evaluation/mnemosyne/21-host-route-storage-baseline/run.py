"""Retain exact commands and first process returns under the frozen schedule."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
legacy = here.parent / '20-host-route-baseline'
sys.path.insert(0, str(legacy))
from worker import inventory
from storage import budget, capacity, verify_scope


def run(plan, destination):
    destination.mkdir(exist_ok=False)
    root = Path(os.environ['TMPDIR']).resolve(strict=True)
    measured = capacity(root)
    frozen = json.loads((here / 'preflight.json').read_bytes())['capacity']
    assert (measured['root'], measured['device']) == (frozen['root'], frozen['device'])
    with TemporaryDirectory(prefix='mnemosyne-0074-', dir=root) as tmp:
        sandbox = Path(tmp)
        verify_scope(root, sandbox, measured['device'])
        for case in plan['cases']:
            home = sandbox / case['id']
            observations = []
            result_path = destination / (case['id'] + '.json')
            for schedule in case['episodes']:
                payload = json.dumps({'spec': case['spec'], 'actions': schedule['actions']}, separators=(',', ':'))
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
                if observation['exit'] != schedule.get('exit', 0):
                    break
            with result_path.open('x') as out:
                json.dump({'case': case['id'], 'episodes': observations}, out, indent=2)
                out.write('\n')
    print(f'Retained first processes for {len(plan["cases"])} cases.')


if __name__ == '__main__':
    run(json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]))
