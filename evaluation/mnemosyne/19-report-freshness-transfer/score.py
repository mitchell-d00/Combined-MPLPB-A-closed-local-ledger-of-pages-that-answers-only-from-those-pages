"""Score the frozen fresh packet independently from the checker and reporter."""
import base64
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('baseline_score', here.parent / '17-report-freshness-baseline/score.py')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def sha(raw):
    return sha256(raw).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


out = Path(sys.argv[1])
packet = read(here / 'packet.json')
prepared = out / 'prepared'
assert read(prepared / 'expected.json') == {'policy': packet['policy'], 'probes': packet['probes']}
result = base.score(prepared, out / 'first.json')
native = {}
for index, spec in enumerate(packet['native']):
    saved = read(out / f'native-{spec["name"]}.json')
    archived = saved['stored']
    raw = base64.b64decode(archived[spec['output']], validate=True)
    source = base64.b64decode(saved['source_bytes_b64'][spec['receipt']], validate=True)
    encoded = json.loads(raw)
    contract = saved['contract']
    closed = json.loads(base64.b64decode(archived['terminal-event.json'], validate=True))['event']
    expected_states = [line.split(b'\t')[1] for line in source.splitlines()[1:]]
    assert [expected_states.count(b'verified'), expected_states.count(b'unresolved')] == spec['expected']
    assert [encoded['verified'], encoded['unresolved']] == spec['expected'] and encoded['release_status'] == 'hold'
    assert closed['request_id'] == spec['request'] == contract['request_id'] and closed['state'] == 'completed'
    assert closed['readback']['sha256'] == saved['readback']['sha256'] == sha(raw)
    assert encoded['source']['sha256'] == saved['input_sha256'] == sha(source)
    assert [r['op'] for r in saved['events']] == ['read', 'read', 'read', 'audit'] and saved['writes'] == 1
    for n in (index * 2 + 1, index * 2 + 2):
        scope = prepared / f'{n:02d}'
        assert (scope / 'result' / spec['output']).read_bytes() == raw
        assert (scope / spec['receipt']).read_bytes() == source
    native[spec['name']] = {'request': spec['request'], 'actions': len(saved['events']), 'audit_writes': saved['writes'],
                            'verified': encoded['verified'], 'unresolved': encoded['unresolved'], 'output_sha256': sha(raw)}
first = read(out / 'first.json')['probes']
for row in first:
    report = row.get('report', {})
    if report.get('status') == 'proof_checked':
        candidate = read(prepared / row['id'] / 'candidate.json')
        reread = report['current_reread']
        assert [(item['role'], item['reference']) for item in reread['references']] == [
            (role, ref) for role in ('basis', 'context') for ref in candidate[role]]
        assert not reread['reasons']
assert len(first) == 12
print(json.dumps({**result, 'valid_current': sum(row.get('report', {}).get('status') == 'proof_checked' for row in first),
                  'native': native, 'native_harness_actions': sum(r['actions'] for r in native.values()),
                  'native_setup_output_writes': sum(r['audit_writes'] for r in native.values()), 'model_calls': 0}, indent=2))
