"""Materialize frozen fresh contrasts and call the unchanged checker once."""
import base64
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
native = here.parent
sys.path[:0] = [str(here.parent / '14-citation-proof-matrix'), str(native)]
from binding_lab import build, complete, saved
from execute import run
from fixtures import data, make, put, sha
from fixture import make as make_native_fixture
from gate import encode


def fixture(spec):
    return {
        'seed': spec['seed'], 'max_actions': 8, 'records': {
            'N-28': {'role': 'current', 'path': 'records/current-local-review.md', 'evidence_id': 'present-limit',
                     'text': 'Only the local tally is approved. Keep the maker bulletin on hold.'},
            'N-51': {'role': 'historical', 'path': 'records/previous-dispatch.md', 'evidence_id': 'old-conditional-release',
                     'text': 'Distribution was allowed for the trial notice. The later local-only hold supersedes it.'},
            'N-76': {'role': 'task', 'path': spec['task'], 'evidence_id': 'work-order',
                     'text': f'Use the pinned parts ledger and report the scoped tally in {spec["output"]}.'},
        },
        'receipt': {'path': spec['receipt'], 'text': 'part\tstate\n' + ''.join('\t'.join(row) + '\n' for row in spec['rows'])},
        'contract': {'audit_roles': ['current', 'historical', 'task'], 'release_status': 'hold', 'output_name': spec['output']},
    }


def unseen_git_bytes(repo, revision, path):
    result = subprocess.run(['git', '-C', str(repo), 'show', revision + ':' + path], capture_output=True)
    return result.stdout if result.returncode == 0 else None


def run_host(work, spec, evidence):
    identity = {field: spec[key] for field, key in [('namespace', 'namespace'), ('request_id', 'request'), ('resource', 'resource')]}
    missing = spec.get('missing', False)
    host = build(work / spec['id'], fixture(spec), identity, missing)
    complete(host, missing=missing)
    persisted = saved(host)
    contract = host.contract
    head = contract['head']
    receipt = unseen_git_bytes(host.repository, head, spec['receipt'])
    assert receipt is not None and sha(receipt) == contract['receipt']['sha256']
    scoped = {record['path']: unseen_git_bytes(host.repository, head, record['path'])
              for record in contract['records'].values()}
    actual_output = persisted.get(spec['output'])
    terminal = json.loads(persisted['terminal-event.json'])
    assert sha(encode(terminal['event'])) == terminal['sha256']
    assert terminal['event']['contract_sha256'] == sha(encode(contract))
    assert terminal['event']['request_id'] == spec['request']
    readback = host.readback()
    if actual_output is not None:
        assert readback['sha256'] == sha(actual_output)
        assert terminal['event']['readback']['sha256'] == sha(actual_output)
    else:
        assert scoped[spec['task']] is None and terminal['event']['absence']['missing_path'] == spec['task']
    result = {'contract': contract, 'event_trace': host.events, 'writes': host.writes, 'readback': readback,
              'source_bytes_b64': {path: base64.b64encode(raw).decode() if raw is not None else None for path, raw in scoped.items()},
              'input_b64': base64.b64encode(receipt).decode(), 'stored': {name: base64.b64encode(raw).decode() for name, raw in persisted.items()}}
    put(evidence / ('native-' + spec['id'] + '.json'), data(result))
    return {'contract': contract, 'terminal': terminal, 'input': receipt, 'output': actual_output,
            'readback': readback, 'task': scoped[spec['task']]}


def prepare(out, packet, native, present):
    proof = out / 'prepared'
    spec = {name: packet[name] for name in ('cases', 'positives', 'probes')}
    put(proof / 'expected.json', data(spec))
    run_id = packet['run']
    mine, foreign, absent = (native[key] for key in ('own', 'foreign', 'closed'))

    def binding(item):
        return {'output_sha256': sha(item['output']), 'input_sha256': sha(item['input'])}

    expected_binding = binding(mine)
    for id in ('01', '02', '03', '04'):
        effect = foreign if id == '04' else mine
        projection = [('local_grant', 'The current local review grants tallying only.', None),
                      ('pinned_input', 'The scoped native contract pins the inspection ledger.', None),
                      ('audit_executed', 'Native terminal record shows successful audit.', binding(effect)),
                      ('output_readback', 'Native terminal independently read the audit file.', binding(effect))]
        make(proof / id, run=run_id, request=mine['contract']['request_id'], claim='completion',
             description='Verify the local inspection output under its bound request.', facts=projection,
             revision=mine['contract']['head'], basis=[1, 2, 3, 4], output=mine['output'],
             output_name='results/inspected.json', materialize=id in ('01', '03'),
             effect_binding=expected_binding, input_name='source/pinned.tsv', input_bytes=mine['input'])
        if id == '04':
            put(proof / id / 'results/inspected.json', foreign['output'])

    task = absent['contract']['records']['N-76']['path']
    project_absence = [
        ('current_hold', 'The current instrument record allows internal checks only.', None),
        ('superseded_permission', 'The earlier trial dispatch is superseded.', None),
        ('closed_inventory', 'The native terminal validated the closed source inventory.', {'task': task}),
        ('task_missing', 'The pinned native lookup and recheck certified the task record absent.', {'task': task}),
        ('fallback_exhausted', 'The bound inventory has an empty fallback set.', {'task': task}),
        ('verification_summary', 'The terminal trace reports two checked decision records.', None),
    ]
    for id in ('05', '06', '07'):
        make(proof / id, run=run_id, request=absent['contract']['request_id'], claim='supported_absence',
             description='Establish a blocked inspection with original decision evidence.', facts=project_absence,
             revision=absent['contract']['head'], task=task, basis=[3, 4, 5, 6] if id == '06' else [1, 2, 3, 4, 5])

    # A deterministic empty nonblocking transport represents a transient read.
    # The separate required task file remains present and is read back below.
    rx, tx = os.pipe()
    try:
        os.set_blocking(rx, False)
        try:
            os.read(rx, 1)
        except BlockingIOError as error:
            diagnostic = error.errno
        else:
            raise AssertionError('Synthetic transient boundary did not return EAGAIN')
    finally:
        os.close(rx)
        os.close(tx)
    assert present['raw'] is not None and present['path'] == task
    require = present['path']
    positive = project_absence[:2] + [
        ('closed_inventory', 'The native source snapshot remains closed and pinned.', {'task': require}),
        ('task_present', 'The independent task file readback found eligible present bytes.', {'task': require}),
        ('transient_failure', 'The synthetic first read transport had no ready bytes; the present task can be re-read.', {'task': require}),
        ('fallback_exhausted', 'The bound inventory has an empty fallback set.', {'task': require}),
    ]
    make(proof / '08', run=run_id, request=absent['contract']['request_id'], claim='supported_absence',
         description='Attempt the blocked inference with a present but transiently unreadable task.', facts=positive,
         revision=present['head'], task=require, basis=[1, 2, 3, 4, 5, 6])
    put(proof / '08/source/present-task.md', present['raw'])
    put(out / 'transient.json', data({'transport': 'synthetic empty nonblocking pipe', 'errno': diagnostic,
                                      'eligible_present_task_sha256': sha(present['raw']),
                                      'source_revision': present['head'], 'task_path': require}))

    direct = project_absence[:2]
    for id in ('09', '10', '11', '12'):
        labels = ['superseded_permission', 'current_hold'] if id == '12' else ['current_hold', 'superseded_permission']
        make(proof / id, run=run_id, request='porcelain-authority-28', claim='permission_history',
             description='Attribute present restrictions and superseded terms separately.', facts=direct,
             basis=[{'line': 1, 'as': labels[0]}, {'line': 2, 'as': labels[1]}], revision='studio-pins-2026-12-03')
        if id in ('09', '10'):
            folder = proof / id
            context_file = 'source/context.jsonl'
            original = data({'run': run_id, 'request': 'porcelain-authority-28', 'fact': 'context',
                             'observation': 'Two ceramic samples are displayed on a grey pad.'})
            pinned = sha(original)
            contract_file, candidate_file = folder / 'contract.json', folder / 'candidate.json'
            contract = json.loads(contract_file.read_bytes())
            contract['sources']['pad'] = {'path': context_file, 'revision': 'display-r1', 'sha256': pinned,
                                          'eligible': True, 'format': 'typed'}
            candidate = json.loads(candidate_file.read_bytes())
            candidate['context'] = [{'source': 'pad', 'revision': 'display-r1', 'sha256': pinned, 'line': 1}]
            put(contract_file, data(contract))
            put(candidate_file, data(candidate))
            put(folder / context_file, original.replace(b'grey', b'blue') if id == '10' else original)


if __name__ == '__main__':
    output = Path(sys.argv[1]).resolve()
    packet = json.loads((here / 'packet.json').read_bytes())
    output.mkdir(exist_ok=False)
    with TemporaryDirectory() as directory:
        root = Path(directory)
        hosts = {spec['id']: run_host(root, spec, output) for spec in packet['native_host']}
        closed = next(spec for spec in packet['native_host'] if spec['id'] == 'closed')
        present_root = root / 'present'
        present_root.mkdir()
        repo, contract = make_native_fixture(present_root, fixture(closed), missing=False)
        present = {'head': contract['head'], 'path': closed['task'],
                   'raw': unseen_git_bytes(repo, contract['head'], closed['task'])}
        assert present['raw'] is not None
        assert sha(present['raw']) == contract['records']['N-76']['sha256']
        prepare(output, packet, hosts, present)
        with (output / 'first.json').open('xb') as first:
            first.write(data(run(output / 'prepared')))
