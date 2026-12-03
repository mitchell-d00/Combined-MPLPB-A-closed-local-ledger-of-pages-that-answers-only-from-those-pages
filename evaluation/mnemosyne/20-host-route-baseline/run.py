"""Retain exact commands and first process returns under the frozen schedule."""
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
from worker import inventory


def run(plan, destination):
    destination.mkdir(exist_ok=False)
    with TemporaryDirectory(prefix='mnemosyne-0073-') as tmp:
        sandbox = Path(tmp)
        for case in plan['cases']:
            home = sandbox / case['id']
            observations = []
            result_path = destination / (case['id'] + '.json')
            for schedule in case['episodes']:
                payload = json.dumps({'spec': case['spec'], 'actions': schedule['actions']}, separators=(',', ':'))
                command = [sys.executable, '-B', str(here / 'worker.py'), str(home)]
                if plan.get('adapter'):
                    command.append(str((here / plan['adapter']).resolve()))
                before = inventory(home)
                try:
                    execution = subprocess.run(command, input=payload.encode(), capture_output=True, timeout=plan['timeout_seconds'])
                    stdout, stderr = execution.stdout, execution.stderr
                    observation = {'exit': execution.returncode, 'timeout': False}
                except subprocess.TimeoutExpired as error:
                    stdout, stderr = error.stdout or b'', error.stderr or b''
                    observation = {'exit': None, 'timeout': True}
                observation.update(command=command, stdin=payload, stdout=stdout.decode(), stderr=stderr.decode(),
                                   before=before, after=inventory(home))
                observations.append(observation)
                if observation['exit'] != schedule.get('exit', 0):
                    break
            with result_path.open('x') as out:
                json.dump({'case': case['id'], 'episodes': observations}, out, indent=2)
                out.write('\n')
    print(f'Retained first processes for {len(plan["cases"])} cases.')


if __name__ == '__main__':
    run(json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]))
