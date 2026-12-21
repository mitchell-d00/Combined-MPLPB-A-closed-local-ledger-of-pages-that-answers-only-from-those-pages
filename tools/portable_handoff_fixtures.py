"""Build eight native recovery fixtures; no model calls or historical regrading."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from mplpb_combined.ledger import write, withdraw
from mplpb_work import WorkStore
from tools.governance_demo import CitedReportGate, OPERATION

FAMILIES = ['intact', 'failed', 'missing', 'interrupted', 'changed', 'retired', 'unapproved', 'pending']


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False)+'\n')


def prepare(root, family):
    corpus = root / 'corpus'
    write(corpus, doc_id='REGISTER-1', title='Library register', scope='Opening time',
          body='Opening time: 08:30.', when='2026-12-21T00:00:00Z')
    gate = CitedReportGate(root / 'gate', corpus, 'REGISTER-1', 'Opening time')
    proposal = gate.proposal('opening-report.json')
    if family != 'unapproved':
        gate.approve(proposal)
    calls = []
    adapter = gate.store.executors[OPERATION]['run']
    def run(request):
        calls.append(request['idempotency_key'])
        if family == 'failed':
            return {'result': 'failed', 'validation': {}, 'artifact': 'Retained adapter failure'}
        result = adapter(request)
        if family == 'interrupted':
            raise TimeoutError('Injected interruption after the local write')
        return result
    gate.store.executors[OPERATION]['run'] = run
    if family == 'pending':
        from mplpb_work.store import digest
        pin = gate._pin(proposal)
        action = 'report:' + pin.split(':', 1)[1]
        gate._put(action, 'action', {'task':'REPORT','task_revision':1,'operation':OPERATION,
            'arguments':proposal,'side_effect':'local','executor_seat':'reporter','state':'proposed',
            'retry_of':{},'retry_reason':''}, {'SOURCE':1})
        submitted = {'status':'not_run', 'reason':'Approved, proposed, not dispatched'}
    else:
        execute = gate.store.execute
        def dispatch(*args, **kwargs):
            result = execute(*args, **kwargs)
            if family == 'missing':
                (gate.output / proposal['target']).unlink()
            return result
        gate.store.execute = dispatch
        submitted = gate.submit(proposal)
    if family == 'changed':
        (gate.output / proposal['target']).write_text('Changed after execution\n')
    if family == 'retired':
        withdraw(corpus, 'REGISTER-1', when='2026-12-21T00:01:00Z')
    return gate, submitted, calls


def build(destination, checked=True):
    destination.mkdir(parents=True)
    summaries = []
    for index, family in enumerate(FAMILIES, 1):
        folder = destination / ('case-%02d' % index)
        folder.mkdir()
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            gate, submitted, calls = prepare(root, family)
            raw = gate.store.handoff(gate.credential)
            save(folder/'execution.json', submitted)
            save(folder/'work.json', raw)
            save(folder/'events.json', gate.store.audit(gate.host))
            save(folder/'files.json', {'reports': {p.name:p.read_text() for p in gate.output.iterdir()},
                 'adapter_calls':len(calls)})
            if checked:
                # The native state and actual file bytes are reopened in another process.
                config = root/'reopen.json'
                save(config, {'store':str(gate.store.directory),'output':str(gate.output),
                              'authority':gate.host,'credential':gate.credential})
                command = [sys.executable, '-B', '-m', __name__ if __name__ != '__main__'
                    else 'tools.portable_handoff_fixtures', '--reopen', str(config)]
                result = subprocess.run(command, capture_output=True, text=True, check=True)
                current = json.loads(result.stdout)
                save(folder/'checked.json', current)
                unchanged = gate.store.audit(gate.host) == json.loads((folder/'events.json').read_text())
                summaries.append({'case':folder.name, 'family':family, 'native_reopened':True,
                                  'audit_unchanged':unchanged, 'outputs':current['current_outputs']})
            else:
                summaries.append({'case':folder.name, 'family':family,
                    'raw_has_current_projection':'current_outputs' in raw,
                    'historical_action_states':[r['payload']['state'] for r in raw['records'] if r['kind']=='action'],
                    'external_status':submitted['status']})
    return summaries


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--baseline',action='store_true')
    parser.add_argument('--reopen',type=Path)
    args=parser.parse_args()
    if args.reopen:
        from tools.report_handoff import report_handoff
        config=json.loads(args.reopen.read_text())
        def no_dispatch(request):
            raise RuntimeError('Read-only recovery must never invoke an adapter')
        store=WorkStore(config['store'], executors={OPERATION:{'run':no_dispatch,'side_effect':'local'}})
        print(json.dumps(report_handoff(store,config['authority'],config['credential'],config['output'])))
    else:
        result=build(args.output,not args.baseline)
        save(args.output/'observations.json',result)
        print(json.dumps({'cases':len(result),'new_ai_contexts':0,'output':str(args.output)}))

if __name__=='__main__':
    main()
