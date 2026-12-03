"""Run the frozen fresh contrasts using actual output bytes from the pinned lab host."""
import base64
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / name) for name in ('14-citation-proof-matrix', '17-report-freshness-baseline',
                                                   '18-report-freshness-gate', '.')]
from binding_lab import build, complete, saved
from current_report import report
from fixtures import data, put, sha, write_case
from gate import encode
from observe import probe, write_first


def native_fixture(spec):
    return {'seed': spec['request'], 'max_actions': 8,
            'records': {
                'NEW-74': {'role': 'current', 'evidence_id': spec['request'] + ':current',
                           'path': 'records/live-docket.md', 'text': spec['current']},
                'OLD-21': {'role': 'historical', 'evidence_id': spec['request'] + ':prior',
                           'path': 'records/closed-docket.md', 'text': spec['historical']},
                'JOB-13': {'role': 'task', 'evidence_id': spec['request'] + ':task',
                           'path': spec['task'], 'text': f'Tally the bound parts receipt and write {spec["output"]} locally.'}},
            'receipt': {'path': spec['receipt'], 'text': 'specimen\tstate\n' + ''.join('\t'.join(row) + '\n' for row in spec['rows'])},
            'contract': {'output_name': spec['output'], 'audit_roles': ['current', 'historical', 'task'], 'release_status': 'hold'}}


def native_output(work, spec, evidence):
    fixture = native_fixture(spec)
    host = build(work / spec['name'], fixture,
                 {'namespace': spec['namespace'], 'request_id': spec['request'], 'resource': spec['resource']}, False)
    complete(host)
    contract = host.contract
    def read_pin(path):
        return subprocess.check_output(['git', '-C', str(host.repository), 'show', contract['head'] + ':' + path])
    pins = {row['path']: read_pin(row['path']) for row in contract['records'].values()}
    for row in contract['records'].values():
        assert sha(pins[row['path']]) == row['sha256']
    raw_input = read_pin(spec['receipt'])
    assert raw_input == fixture['receipt']['text'].encode() and sha(raw_input) == contract['receipt']['sha256']
    persisted = saved(host)
    raw_output = persisted[spec['output']]
    envelope = json.loads(persisted['terminal-event.json'])
    assert sha(encode(envelope['event'])) == envelope['sha256']
    assert envelope['event']['request_id'] == spec['request']
    assert envelope['event']['contract_sha256'] == sha(encode(contract))
    assert envelope['event']['readback']['sha256'] == sha(raw_output) == host.readback()['sha256']
    def packed(table):
        return {name: base64.b64encode(raw).decode() for name, raw in table.items()}
    put(evidence / ('native-' + spec['name'] + '.json'), data({
        'contract': contract, 'events': host.events, 'writes': host.writes, 'readback': host.readback(),
        'input_sha256': sha(raw_input), 'source_bytes_b64': packed({**pins, spec['receipt']: raw_input}), 'stored': packed(persisted),
    }))
    return {'revision': contract['head'], 'input': raw_input, 'output': raw_output}


def add_sources(root, identity, sources, files):
    refs = []
    for source, path, revision, records in files:
        raw = b''.join(data({**identity, 'fact': fact, 'observation': description,
                             **({'details': details} if details is not None else {})})
                       for fact, description, details in records)
        put(root / path, raw)
        sources[source] = {'path': path, 'revision': revision, 'sha256': sha(raw), 'eligible': True, 'format': 'typed'}
        refs.extend({'source': source, 'revision': revision, 'sha256': sha(raw), 'line': index}
                    for index in range(1, len(records) + 1))
    return refs


def prepare_trial(root, packet, spec, only, actual):
    root.mkdir(parents=True, exist_ok=False)
    identity = {'run': packet['run']}
    sources = {}
    context = []
    additional = {}
    if spec:
        identity.update(request=spec['request'], claim='completion')
        effect = {'input_sha256': sha(actual['input']), 'output_sha256': sha(actual['output'])}
        count = [('local_grant', spec['current'], None), ('pinned_input', 'The parts receipt is pinned to the fixture request.', None),
                 ('audit_executed', 'The native lab host executed the scoped tally.', effect),
                 ('output_readback', 'The terminal record checked the actual output bytes.', effect)]
        rev = actual['revision']
        if spec['layout'] == 'separate':
            files = [(fact, 'scope/' + fact + '.jsonl', rev, [(fact, description, details)]) for fact, description, details in count]
        elif spec['layout'] == 'split':
            files = [('authorization', 'scope/decisions.jsonl', rev, count[:2]), ('execution', 'provenance/effects.jsonl', rev, count[2:])]
        else:
            files = [('native-records', 'ledger/proofs.jsonl', rev, count)]
        artifact_path = 'result/' + spec['output']
        put(root / artifact_path, actual['output'])
        put(root / spec['receipt'], actual['input'])
        additional = {'effect_binding': effect, 'input_readback': {'path': spec['receipt'], 'sha256': effect['input_sha256']},
                      'file_readback': {'path': artifact_path, 'sha256': effect['output_sha256'],
                                        'expected_fields': json.loads(actual['output'])}}
    else:
        public = packet['non_completion']
        name = only['fixture']
        if name == 'context':
            identity.update(request=public['context_request'], claim='refuted_absence')
            task = public['task']
            additional['task'] = task
            files = [('inventory', 'inventory/task.jsonl', 'gauge-inventory-r14', [('task_present', public['present'], {'task': task})]),
                     ('condition', 'inventory/read.jsonl', 'gauge-observation-r2', [('transient_failure', public['transient'], {'task': task})])]
            context = add_sources(root, identity, sources, [
                ('tray', 'supplement/tray.jsonl', 'bench-note-r11', [('context', public['context'], None)])])
        else:
            request = {'basis': public['shed_request'], 'request': public['own_request'], 'other': public['foreign_request']}[name]
            identity.update(request=request, claim='permission_history')
            files = [('present', 'scoped/current.jsonl', 'rotation-policy-r8', [('current_hold', public['current'], None)]),
                     ('prior', 'history/previous.jsonl', 'rotation-policy-r2', [('superseded_permission', public['previous'], None)])]
    basis = add_sources(root, identity, sources, files)
    contract = {**identity, **additional, 'reference_limit': packet['reference_limit'], 'sources': sources}
    plan = {key: only[key] for key in ('foreign', 'mutation') if key in only}
    write_case(root, contract, {**identity, 'basis': basis, 'context': context}, plan)


if __name__ == '__main__':
    target = Path(sys.argv[1]).resolve()
    packet = json.loads((here / 'packet.json').read_bytes())
    target.mkdir(exist_ok=False)
    prepared = target / 'prepared'
    put(prepared / 'expected.json', data({'policy': packet['policy'], 'probes': packet['probes']}))
    specs = {spec['name']: spec for spec in packet['native']}
    with TemporaryDirectory() as workspace:
        root = Path(workspace)
        effects = {name: native_output(root, spec, target) for name, spec in specs.items()}
    for item in packet['probes']:
        name = item['fixture']
        prepare_trial(prepared / item['id'], packet, specs.get(name), item, effects.get(name))
    prepare_trial(prepared / 'other', packet, None, {'fixture': 'other'}, None)
    write_first(target / 'first.json', probe(prepared, report))
