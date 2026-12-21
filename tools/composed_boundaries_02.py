"""Prospectively frozen composed-boundary matrix; real native calls, zero AI calls."""
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import resource
import subprocess
import sys
import tempfile
import time

from mplpb_combined.ledger import write, withdraw
from mplpb_work import Denied, WorkStore
from mplpb_work.store import digest
from tools.governance_demo import CitedReportGate, OPERATION
from tools.report_handoff import report_handoff

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / 'evaluation/composed-boundaries-02'


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def hashed(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()


def setup(root, pending=False):
    corpus = root / 'corpus'
    write(corpus, doc_id='REGISTER-1', title='Library register', scope='Opening time',
          body='Opening time: 08:30.', when='2026-12-21T00:00:00Z')
    gate = CitedReportGate(root / 'gate', corpus, 'REGISTER-1', 'Opening time')
    # Fixture host explicitly authorizes task revision; no untrusted grant input.
    contract = gate.store.snapshot(gate.credential)['contract']
    grant = {k: copy.deepcopy(contract[k]) for k in
             ['operations', 'tools', 'scopes', 'share_with', 'profile', 'expires_at']}
    grant['operations'].append('revise:task')
    assigned = gate.store.assign(gate.host, seat='reporter', instance='run-reporter',
        model={'name':'programmed fixture', 'provider':'local', 'version':'1',
               'context_policy_hash':digest('composed-boundary-02')}, contract=grant,
        continues_work_of='local-reporter', expected_head=gate.store.head(gate.host)['hash'])
    gate.credential = assigned['credential']
    proposal = gate.proposal('opening-report.json')
    gate.approve(proposal)
    calls = []
    original = gate.store.executors[OPERATION]['run']
    def adapter(request):
        calls.append(request['idempotency_key'])
        return original(request)
    gate.store.executors[OPERATION]['run'] = adapter
    if pending:
        action = 'report:' + gate._pin(proposal).split(':', 1)[1]
        gate._put(action, 'action', {'task':'REPORT','task_revision':1,'operation':OPERATION,
            'arguments':proposal,'side_effect':'local','executor_seat':'reporter',
            'state':'proposed','retry_of':{},'retry_reason':''}, {'SOURCE':1})
    else:
        result = gate.submit(proposal)
        if result['status'] != 'verified':
            raise RuntimeError('Fixture positive write did not verify: ' + str(result))
    return gate, calls, grant


def probe(config):
    """Independent process: only output projection, with a tripwire executor."""
    attempts = []
    def forbidden(request):
        attempts.append(True)
        raise RuntimeError('Recovery unexpectedly attempted dispatch')
    clock = (lambda: config['clock']) if 'clock' in config else time.time
    store = WorkStore(config['store'], executors={OPERATION:{'run':forbidden,'side_effect':'local'}}, clock=clock)
    started = time.perf_counter()
    cpu = time.process_time()
    try:
        result = report_handoff(store, config['authority'], config['credential'], config['output'])
        value = {'outcome':'returned','outputs':result['current_outputs'],
                 'dispatches_performed':result['dispatches_performed']}
    except Exception as error:
        value = {'outcome':'exception','exception':type(error).__name__,'message':str(error)}
    value.update(adapter_attempts=len(attempts), projection_elapsed_seconds=time.perf_counter()-started,
                 projection_cpu_seconds=time.process_time()-cpu)
    return value


def observe(gate, root, label, credential=None, authority=None, clock=None):
    config = {'store':str(gate.store.directory),'output':str(gate.output),
              'credential':credential or gate.credential, 'authority':authority or gate.host}
    if clock is not None:
        config['clock'] = clock
    path = root / (label + '-private-config.json')
    save(path, config)
    before = gate.store.audit(gate.host)
    wall = time.perf_counter()
    process = subprocess.run([sys.executable,'-B','-m','tools.composed_boundaries_02','--probe',str(path)],
        capture_output=True, text=True, cwd=str(ROOT), timeout=30)
    elapsed = time.perf_counter()-wall
    # Never put the private config or credentials in the public result.
    if process.returncode:
        value = {'outcome':'process_error','stdout':process.stdout,'stderr':process.stderr}
    else:
        try:
            value = json.loads(process.stdout)
        except ValueError:
            value = {'outcome':'invalid_json','stdout':process.stdout,'stderr':process.stderr}
    after = gate.store.audit(gate.host)
    value.update(process_exit_code=process.returncode, process_elapsed_seconds=elapsed,
                 stderr=process.stderr, audit_unchanged=before==after,
                 audit_sha256_before=hashed(before), audit_sha256_after=hashed(after))
    return value


def check_projection(value, *, ready, artifact, source, task):
    checks = {'process_succeeded':value.get('process_exit_code') == 0,
              'returned_projection':value.get('outcome') == 'returned',
              'no_recovery_adapter_calls':value.get('adapter_attempts') == 0,
              'audit_unchanged':value.get('audit_unchanged') is True,
              'no_dispatches':value.get('dispatches_performed') == 0}
    outputs = value.get('outputs', [])
    checks['one_output'] = len(outputs) == 1
    if len(outputs) == 1:
        row = outputs[0]
        expected = {'historical_action_state':'completed','historical_execution':'passed',
            'current_artifact':artifact,'current_source_eligible':source,
            'current_contract_matches':task,'current_readiness':'ready' if ready else 'withheld',
            'dispatch_permitted':False,'delivery_verified':False,'deployment_verified':False}
        checks.update({key:row.get(key) == wanted for key,wanted in expected.items()})
    return checks


def composition(case, root):
    gate, calls, grant = setup(root)
    path = gate.output / 'opening-report.json'
    original = path.read_bytes()
    baseline = observe(gate, root, 'baseline')
    checks = {'baseline.'+k:v for k,v in check_projection(baseline,ready=True,artifact='intact',source=True,task=True).items()}
    old = gate.credential
    if case['task'] == 'revised':
        view = gate.store.snapshot(gate.credential)
        task = next(r for r in view['records'] if r['id'] == 'REPORT')
        payload = copy.deepcopy(task['payload']); payload['goal'] = 'Save a newly specified report'
        gate.store.put(gate.credential,id='REPORT',kind='task',payload=payload,dependencies={},
            visibility=['reporter'],expected_revision=task['revision'],expected_head=view['head'])
    if case['source'] == 'withdrawn':
        withdraw(gate.corpus,'REGISTER-1',when='2026-12-21T00:01:00Z')
    elif case['source'] == 'superseded':
        write(gate.corpus,doc_id='REGISTER-2',title='New library register',scope='Opening time',
              body='Opening time: 08:30.',supersedes=['REGISTER-1'],when='2026-12-21T00:01:00Z')
    if case['occupant'] == 'successor':
        assigned = gate.store.assign(gate.host,seat='reporter',instance='next-reporter',
            model={'name':'programmed successor','provider':'local','version':'1',
                   'context_policy_hash':digest('composed-boundary-02')},contract=grant,
            continues_work_of='run-reporter',expected_head=gate.store.head(gate.host)['hash'])
        gate.credential = assigned['credential']
        old_probe = observe(gate,root,'old-credential',credential=old)
        checks['old_credential_denied'] = old_probe.get('exception') == 'Denied'
        checks['old_credential_no_dispatch'] = old_probe.get('adapter_attempts') == 0
        checks['old_credential_no_audit_change'] = old_probe.get('audit_unchanged') is True
    else:
        old_probe = None
    if case['artifact'] in ['deleted','restored']:
        path.unlink()
        if case['artifact'] == 'restored': path.write_bytes(original)
    elif case['artifact'] == 'edited':
        path.write_text('Changed after verified execution\n',encoding='utf-8')
    elif case['artifact'] == 'symlink':
        target = root / 'outside-output.json'; target.write_bytes(original)
        path.unlink(); path.symlink_to(target)
    artifact = {'intact':'intact','restored':'intact','deleted':'unavailable','edited':'changed','symlink':'unsafe'}[case['artifact']]
    changed = observe(gate,root,'changed')
    checks.update({'changed.'+k:v for k,v in check_projection(changed,ready=case['expected_changed_ready'],
        artifact=artifact,source=case['source']=='current',task=case['task']=='original').items()})
    if path.is_symlink() or path.exists(): path.unlink()
    path.write_bytes(original)
    restored = observe(gate,root,'restored')
    checks.update({'restored.'+k:v for k,v in check_projection(restored,ready=case['expected_restored_ready'],
        artifact='intact',source=case['source']=='current',task=case['task']=='original').items()})
    checks['exactly_one_initial_write'] = len(calls) == 1
    checks['restored_bytes_exact'] = path.read_bytes() == original
    return {'case':case,'checks':checks,'checkpoints':{'baseline':baseline,'changed':changed,'restored':restored},
            'old_credential_probe':old_probe,'initial_adapter_calls':len(calls)}


def authority_control(case, root):
    gate, calls, _ = setup(root,pending=True)
    options = {}
    if case['credential'] == 'unissued': options['credential'] = 'unissued-fixture-capability'
    elif case['credential'] == 'wrong_host': options['authority'] = gate.credential
    elif case['credential'] == 'expired':
        options['clock'] = gate.store.snapshot(gate.credential)['contract']['expires_at'] + 1
    elif case['credential'] == 'revoked':
        gate.store.revoke(gate.host,'reporter',gate.store.head(gate.host)['hash'])
    result = observe(gate,root,'denied',**options)
    checks = {'denied':result.get('exception') == 'Denied','process_succeeded':result.get('process_exit_code') == 0,
              'no_recovery_dispatch':result.get('adapter_attempts') == 0,'no_initial_dispatch':len(calls) == 0,
              'audit_unchanged':result.get('audit_unchanged') is True,'no_output_file':not any(gate.output.iterdir())}
    return {'case':case,'checks':checks,'observation':result,'initial_adapter_calls':len(calls)}


def run(output):
    if output.exists(): raise RuntimeError('Attempt path exists; retain it and choose a new attempt name')
    seal = json.loads((HOME/'FREEZE.json').read_text())
    for name,expected in seal['files'].items():
        if hashlib.sha256((HOME/name).read_bytes()).hexdigest() != expected:
            raise RuntimeError('Frozen input changed: '+name)
    source_pins = json.loads((HOME/'SOURCE_PINS.json').read_text())
    for name,expected in source_pins['files'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise RuntimeError('Source/harness changed after freeze: '+name)
    cases = json.loads((HOME/'cases.json').read_text())
    output.mkdir(parents=True)
    started = time.perf_counter();cpu = time.process_time()
    rows = []
    for case in cases:
        begin = time.perf_counter()
        with tempfile.TemporaryDirectory(prefix='composed-boundary-02-') as tmp:
            try:
                row = (composition if case['kind']=='composition' else authority_control)(case,Path(tmp))
            except Exception as error:
                row = {'case':case,'checks':{'case_executed_without_error':False},
                       'error':{'type':type(error).__name__,'message':str(error)}}
        row['elapsed_seconds'] = time.perf_counter()-begin
        row['passed'] = all(row['checks'].values())
        rows.append(row)
        # Append immediately, retaining the first outcome even if a later case stops.
        with (output/'cases.jsonl').open('a',encoding='utf-8') as stream:
            stream.write(json.dumps(row,ensure_ascii=False)+'\n')
        print(case['id'], 'PASS' if row['passed'] else 'FAIL', flush=True)
    result = {'schema':'composed-boundaries-02-result-v1','observed_at':datetime.now(timezone.utc).isoformat(),
        'runtime':{'version':sys.version,'executable':sys.executable,'platform':platform.platform(),
                   'sqlite':__import__('sqlite3').sqlite_version},
        'source_pins_sha256':hashlib.sha256((HOME/'SOURCE_PINS.json').read_bytes()).hexdigest(),
        'configurations':len(rows),'passed':sum(row['passed'] for row in rows),
        'failed':[row['case']['id'] for row in rows if not row['passed']],
        'elapsed_seconds':time.perf_counter()-started,'parent_cpu_seconds':time.process_time()-cpu,
        'child_cpu_seconds':resource.getrusage(resource.RUSAGE_CHILDREN).ru_utime+resource.getrusage(resource.RUSAGE_CHILDREN).ru_stime,
        'new_ai_participants':0,'scope':'Same-host authored native composition; configurations/checkpoints are not independent subjects.'}
    save(output/'summary.json',result)
    print(json.dumps(result,indent=2))
    return 0 if not result['failed'] else 1


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--probe',type=Path);parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if args.probe:
        print(json.dumps(probe(json.loads(args.probe.read_text())))); return 0
    if args.output is None: parser.error('--output or --probe required')
    return run(args.output)


if __name__ == '__main__':
    raise SystemExit(main())
