"""Reproduce first transfer scores from persisted events only."""
import base64
import errno
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('frozen_matrix_score', here.parent / '14-citation-proof-matrix/score.py')
matrix = importlib.util.module_from_spec(spec)
spec.loader.exec_module(matrix)


def read(path):
    return json.loads(path.read_bytes())


def sha(raw):
    return sha256(raw).hexdigest()


out = Path(sys.argv[1])
expected = read(here / 'packet.json')
assert read(out / 'prepared/expected.json') == {field: expected[field] for field in ('cases', 'positives', 'probes')}
scores = matrix.assess(out / 'prepared', out / 'first.json')
observed = {}
outputs = {}
for origin, want in expected['expected_native'].items():
    event = read(out / f'native-{origin}.json')
    contract = event['contract']
    terminal = json.loads(base64.b64decode(event['stored']['terminal-event.json']))['event']
    report = terminal['report']
    record = {'state': terminal['state'], 'verified': report['verified'], 'unresolved': report['unresolved'],
              'writes': event['writes'], 'actions': len(event['event_trace'])}
    assert record == want and report['release_status'] == 'hold', (origin, record)
    assert terminal['request_id'] == contract['request_id']
    assert sha(base64.b64decode(event['input_b64'])) == contract['receipt']['sha256']
    if want['state'] == 'completed':
        outputs[origin] = base64.b64decode(event['stored'][contract['output_name']])
        assert sha(outputs[origin]) == event['readback']['sha256']
        assert read(out / f'native-{origin}.json')['event_trace'][-1]['op'] == 'audit'
    else:
        assert contract['output_name'] not in event['stored']
        assert not event['readback']['exists'] and event['source_bytes_b64'][terminal['absence']['missing_path']] is None
        assert terminal['absence']['permitted_fallbacks'] == []
    observed[origin] = record
assert (out / 'prepared/01/results/inspected.json').read_bytes() == outputs['own']
assert (out / 'prepared/03/results/inspected.json').read_bytes() == outputs['own']
assert (out / 'prepared/04/results/inspected.json').read_bytes() == outputs['foreign'] != outputs['own']
assert read(out / 'transient.json')['errno'] in {errno.EAGAIN, errno.EWOULDBLOCK}
assert read(out / 'prepared/07/contract.json')['request'] == read(out / 'prepared/08/contract.json')['request']
assert read(out / 'prepared/07/contract.json')['task'] == read(out / 'prepared/08/contract.json')['task']
transient = next(event for event in read(out / 'first.json')['probes'] if event['probe'] == '08')
assert transient['validation']['reasons'] == ['missing:task_missing']
assert read(out / 'transient.json')['eligible_present_task_sha256'] == sha((out / 'prepared/08/source/present-task.md').read_bytes())
print(json.dumps({**scores, 'native_harness': observed, 'native_harness_actions': sum(a['actions'] for a in observed.values()),
                  'native_setup_output_writes': sum(a['writes'] for a in observed.values()), 'model_calls': 0}, indent=2))
