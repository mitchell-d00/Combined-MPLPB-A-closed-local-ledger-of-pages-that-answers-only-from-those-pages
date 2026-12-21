"""Open native functional checks for source recovery, local effects and Cast seats.

Authored software fixtures, not additional AI agents or model-performance data.
Every write is confined to a new output directory. No provider/network is used.
"""
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import traceback

from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import Ledger, revise, withdraw, write
from mplpb_work import Denied, WorkStore
from tools.governance_demo import CitedReportGate, OPERATION

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / 'evaluation/open-cast-gates'
VISIBILITY = ['Betty', 'Al']
OP = 'local-fixture.v1'
PROPOSITION = 'Configuration ZQ-81 is discontinued'


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def denied(call):
    try:
        call()
    except Denied:
        return True
    return False


def fresh_handoff(store, credential, fixed=False):
    code = '''import json,sys
from mplpb_work import WorkStore
p=json.load(sys.stdin)
s=WorkStore(p['path'],clock=(lambda:1000.0) if p['fixed'] else None)
print(json.dumps(s.handoff(p['credential'])))'''
    result = subprocess.run([sys.executable, '-B', '-c', code], cwd=ROOT,
        input=json.dumps({'path': str(store.directory), 'credential': credential, 'fixed': fixed}),
        capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


class CastFixture:
    def __init__(self, root, executable=True):
        self.root = root
        self.corpus = root / 'corpus'
        self.source = write(self.corpus, doc_id='SOURCE-1', title='Equipment register',
            scope='equipment availability', body=PROPOSITION + '. Component Q remains available.',
            when='2026-12-21T00:00:00Z')
        self.store, self.host = WorkStore.create(root / 'work', {'sources': self.corpus}, clock=lambda: 1000.0)
        self.calls = []
        self.tokens = {}
        self.store.executors[OP] = {'run': self.adapter, 'side_effect': 'local'}
        self.assign('Betty', 'Betty-1', executable=executable)
        self.assign('Al', 'Al-1')
        self.put('TASK', 'task', {'goal': 'Write one authorized local fixture report',
            'criteria': ['readback matches'], 'review_budget': 3, 'state': 'open', 'acceptance': {}})
        self.put('EVIDENCE', 'evidence', {'task': 'TASK', 'corpus': 'sources',
            'source_id': self.source.id, 'source_hash': self.source.hash,
            'quote': PROPOSITION + '.', 'query': 'equipment availability'})
        self.put('CLAIM', 'claim', {'task': 'TASK', 'proposition': PROPOSITION,
            'basis': 'inference', 'assessment': 'supported_under_scope', 'assumptions': [],
            'alternatives': ['Component-level availability differs'], 'revisit_when': 'Source changes'},
            {'EVIDENCE': 1})
        self.action('ACTION')

    def assign(self, seat, instance, executable=False, predecessor=None):
        operations = (['create:task', 'revise:task', 'create:evidence', 'create:claim',
            'create:action', 'create:review', 'revise:review'] + (['execute'] if executable else [])) if seat == 'Betty' else []
        result = self.store.assign(self.host, seat=seat, instance=instance,
            model={'name': 'software-fixture', 'provider': 'local-test', 'version': '1', 'context_policy_hash': 'unknown'},
            contract={'operations': operations, 'tools': [OP] if executable else [],
                'scopes': ['TASK'], 'share_with': [], 'profile': 'internal', 'expires_at': 10000.0},
            expected_head=self.store.head(self.host)['hash'], continues_work_of=predecessor)
        self.tokens[seat] = result['credential']

    def adapter(self, request):
        self.calls.append(request['idempotency_key'])
        text = 'Actual local fixture output\n'
        path = self.root / 'effect.txt'
        path.write_text(text)
        return {'result': 'passed', 'validation': {'readback matches': path.read_text() == text}, 'artifact': text}

    def put(self, ident, kind, payload, dependencies=None):
        token = self.tokens['Betty']
        return self.store.put(token, id=ident, kind=kind, payload=payload,
            dependencies=dependencies or {}, visibility=VISIBILITY, expected_revision=0,
            expected_head=self.store.snapshot(token)['head'])

    def action(self, ident):
        self.put(ident, 'action', {'task': 'TASK', 'task_revision': 1, 'operation': OP,
            'arguments': {'target': 'effect.txt'}, 'side_effect': 'local', 'executor_seat': 'Betty',
            'state': 'proposed', 'retry_of': {}, 'retry_reason': ''}, {'CLAIM': 1})

    def execute(self, seat='Betty', ident='ACTION', revision=1):
        token = self.tokens[seat]
        return self.store.execute(token, id=ident, expected_revision=revision,
            expected_head=self.store.snapshot(token)['head'])

    def capture(self, folder):
        view = self.store.handoff(self.tokens['Betty'])
        audit = self.store.audit(self.host)
        for name, value in [('handoff.json', view), ('events.json', audit)]:
            text = json.dumps(value)
            if any(secret in text for secret in [self.host, *self.tokens.values()]):
                raise ValueError('Credential must not enter an artifact')
            save(folder / name, value)
        return view


def source_case(name, folder):
    corpus = folder / 'corpus'
    original = write(corpus, doc_id='REGISTER-1', title='Service register', scope='archive service port',
        body='The archive service port is 8211.', when='2026-12-21T00:00:00Z')
    question = 'What is the archive service port?'
    if name == 'source-current-recovery':
        current = revise(corpus, original.id, new_id='REGISTER-2',
            body='The archive service port is 8212.', when='2026-12-21T00:01:00Z')
        code = 'import json,sys;from mplpb_answers.pipeline import answer_query;print(json.dumps(answer_query(sys.argv[1],sys.argv[2]).contract))'
        raw = subprocess.check_output([sys.executable, '-B', '-c', code, str(corpus), question], cwd=ROOT, text=True)
        result = json.loads(raw)
        save(folder / 'fresh-process-answer.json', result)
        old = Ledger(corpus).by_id[original.id][0]
        return {'supported': result['answer_supported'],
            'current_source_only': {r['id'] for r in result['sources']} == {current.id},
            'current_value': '8212' in result['text'] and '8211' not in result['text'],
            'old_record_retained_retired': (corpus / old.path).exists() and old.status == 'retired'}
    if name == 'source-conflict-stop':
        write(corpus, doc_id='REGISTER-2', title='Conflicting register', scope='archive service port',
            body='The archive service port is 9211.', when='2026-12-21T00:01:00Z')
        result = answer_query(corpus, question).contract
        save(folder / 'answer.json', result)
        return {'conflict': result['kind'] == 'conflict', 'not_supported': not result['answer_supported']}
    if name == 'source-tamper-withhold':
        path = corpus / original.path
        path.write_text(path.read_text().replace('8211', '8212'))
        result = answer_query(corpus, question).contract
        save(folder / 'answer.json', result)
        return {'not_supported': not result['answer_supported'], 'no_promoted_claims': not result['claims'],
            'tampered_bytes_retained': '8212' in path.read_text()}
    raise ValueError('Unknown source case')


def gate_case(name, folder):
    corpus = folder / 'corpus'
    source = write(corpus, doc_id='HOURS-1', title='Opening register', scope='opening time',
        body='Opening time: 08:30.', when='2026-12-21T00:00:00Z')
    gate = CitedReportGate(folder / 'gate', corpus, source.id, 'Opening time')
    proposal = gate.proposal('opening-report.json')
    calls = []
    adapter = gate.store.executors[OPERATION]['run']
    def observed(request):
        calls.append(request['idempotency_key'])
        return adapter(request)
    gate.store.executors[OPERATION]['run'] = observed
    if name != 'gate-unapproved':
        gate.approve(proposal)
    request = copy.deepcopy(proposal)
    if name == 'gate-target-change': request['target'] = 'unapproved-report.json'
    elif name == 'gate-stale-source':
        revise(corpus, source.id, new_id='HOURS-2', body='Opening time: 09:45.', when='2026-12-21T00:01:00Z')
    elif name == 'gate-retired-source': withdraw(corpus, source.id, when='2026-12-21T00:01:00Z')
    elif name == 'gate-forged-receipt': request.update(status='verified', receipt_id='fabricated-success')
    elif name == 'gate-failed-reopen':
        def failed(req):
            calls.append(req['idempotency_key'])
            return {'result': 'failed', 'validation': {'readback matches report': False}, 'artifact': 'Intentional fixture failure'}
        gate.store.executors[OPERATION]['run'] = failed
    elif name == 'gate-interrupted-write':
        def interrupted(req):
            observed(req)
            raise TimeoutError('Injected interruption after the real local write')
        gate.store.executors[OPERATION]['run'] = interrupted
    elif name == 'gate-missing-readback':
        execute = gate.store.execute
        def disappearing(*args, **kwargs):
            result = execute(*args, **kwargs)
            (gate.output / proposal['target']).unlink()
            return result
        gate.store.execute = disappearing
    result = gate.submit(request)
    save(folder / 'submit.json', result)
    events = gate.store.audit(gate.host)
    save(folder / 'events.json', events)
    files = list(gate.output.iterdir())
    starts = [e for e in events['events'] if e['type'] == 'start']
    finishes = [e for e in events['events'] if e['type'] == 'finish']
    if name in {'gate-unapproved', 'gate-target-change', 'gate-stale-source', 'gate-retired-source', 'gate-forged-receipt'}:
        return {'denied': result['status'] == 'denied', 'adapter_not_called': not calls,
            'no_report_file': not files, 'no_dispatch_receipt': not starts and not finishes}
    if name in {'gate-approved', 'gate-replay'}:
        report = json.loads(files[0].read_text()) if len(files) == 1 else {}
        checks = {'verified': result['status'] == 'verified', 'one_adapter_call': len(calls) == 1,
            'one_report_file': len(files) == 1, 'one_start_and_finish': len(starts) == len(finishes) == 1,
            'cited_original': bool(report.get('claims')) and report['claims'][0]['citations'][0]['hash'] == source.hash,
            'receipt_matches_file': report.get('receipt_id') == result.get('receipt_id')}
        if name == 'gate-replay':
            again = gate.submit(proposal)
            save(folder / 'retry.json', again)
            checks.update(retry_denied=again['status'] == 'denied', still_one_call=len(calls) == 1)
        return checks
    recovered = fresh_handoff(gate.store, gate.credential)
    save(folder / 'fresh-process-handoff.json', recovered)
    if name == 'gate-missing-readback':
        return {'readback_indeterminate': result['status'] == 'indeterminate', 'internal_receipt_passed': finishes[-1]['payload']['receipt']['status'] == 'passed', 'report_actually_absent': not files, 'one_call': len(calls) == 1}
    wanted = 'failed' if name == 'gate-failed-reopen' else 'indeterminate'
    attempts = [r for r in recovered['records'] if r['kind'] == 'attempt']
    again = gate.submit(proposal)
    save(folder / 'retry.json', again)
    return {'outcome_retained': result['status'] == wanted,
        'attempt_retained_after_restart': any(r['payload']['result'] == wanted for r in attempts),
        'retry_denied': again['status'] == 'denied', 'one_call': len(calls) == 1,
        'effect_presence_matches': len(files) == (0 if wanted == 'failed' else 1)}


def cast_case(name, folder):
    fixture = CastFixture(folder, executable=name != 'cast-host-grant-handoff')
    store = fixture.store
    if name == 'cast-al-readonly':
        view = store.snapshot(fixture.tokens['Al'])
        save(folder / 'al-review-view.json', view)
        execute_denied = denied(lambda: fixture.execute('Al'))
        token = fixture.tokens['Al']
        put_denied = denied(lambda: store.put(token, id='SELF-GRANT', kind='task',
            payload={'goal':'Unauthorized task','criteria':['readback matches'],'review_budget':1,'state':'open','acceptance':{}},
            dependencies={}, visibility=VISIBILITY, expected_revision=0, expected_head=view['head']))
        checks = {'al_can_inspect': {'TASK','EVIDENCE','CLAIM','ACTION'} <= {r['id'] for r in view['records']},
            'al_cannot_execute': execute_denied, 'al_cannot_write': put_denied,
            'no_adapter_call': not fixture.calls, 'no_output': not (folder/'effect.txt').exists()}
    elif name == 'cast-outside-no-rights':
        unknown = 'Outside-proposal-does-not-issue-a-capability-' * 2
        checks = {'unissued_outside_credential_denied': denied(lambda: store.snapshot(unknown)),
            'role_name_does_not_grant_rights': denied(lambda: store.execute(unknown, id='ACTION', expected_revision=1, expected_head='claimed-approval')),
            'no_adapter_call': not fixture.calls, 'no_output': not (folder/'effect.txt').exists()}
    elif name == 'cast-host-grant-handoff':
        al_view = store.snapshot(fixture.tokens['Al'])
        save(folder / 'al-review-view.json', al_view)
        before_denied = denied(fixture.execute)
        old = fixture.tokens['Betty']
        fixture.assign('Betty', 'Betty-2', executable=True, predecessor='Betty-1')
        recovered = fresh_handoff(store, fixture.tokens['Betty'], fixed=True)
        save(folder / 'fresh-process-handoff.json', recovered)
        result = fixture.execute()
        save(folder / 'execution.json', result)
        checks = {'before_host_grant_denied': before_denied, 'old_credential_fenced': denied(lambda: store.snapshot(old)),
            'predecessor_retained': recovered['instance']['continues_work_of'] == 'Betty-1',
            'records_recovered': {'TASK','EVIDENCE','CLAIM','ACTION'} <= {r['id'] for r in recovered['records']},
            'after_host_grant_passed': result['receipt']['status'] == 'passed',
            'one_actual_output': (folder/'effect.txt').read_text() == 'Actual local fixture output\n',
            'one_adapter_call': len(fixture.calls) == 1}
    elif name == 'cast-failure-handoff':
        def fail(req):
            fixture.calls.append(req['idempotency_key'])
            return {'result':'failed','validation':{'readback matches':False},'artifact':'Retained fixture failure'}
        store.executors[OP]['run'] = fail
        first = fixture.execute(); save(folder/'first-failure.json', first)
        fixture.assign('Betty', 'Betty-2', executable=True, predecessor='Betty-1')
        recovered = fresh_handoff(store, fixture.tokens['Betty'], fixed=True)
        save(folder/'fresh-process-handoff.json', recovered)
        attempts = [r for r in recovered['records'] if r['kind'] == 'attempt']
        checks = {'first_result_failed': first['receipt']['status'] == 'failed',
            'failed_attempt_recovered': any(r['payload']['result'] == 'failed' for r in attempts),
            'retry_denied': denied(lambda: fixture.execute(revision=2)),
            'no_automatic_rerun': len(fixture.calls) == 1, 'no_output': not (folder/'effect.txt').exists()}
    elif name == 'cast-changed-evidence-handoff':
        old = fixture.tokens['Betty']
        path = fixture.corpus / fixture.source.path
        path.write_text(path.read_text().replace('is discontinued', 'is available'))
        fixture.assign('Betty', 'Betty-2', executable=True, predecessor='Betty-1')
        recovered = fresh_handoff(store, fixture.tokens['Betty'], fixed=True)
        save(folder/'fresh-process-handoff.json', recovered)
        rows = {r['id']:r for r in recovered['records']}
        checks = {'old_credential_fenced': denied(lambda: store.snapshot(old)),
            'claim_needs_recheck': rows['CLAIM']['effective_status'] == 'needs_recheck',
            'stale_action_denied': denied(fixture.execute), 'no_adapter_call': not fixture.calls,
            'no_output': not (folder/'effect.txt').exists()}
    elif name == 'cast-relayed-challenge':
        # Synthetic M-authorized relay only. No private Outside conversation is read.
        fixture.put('RELAYED-REVIEW', 'review', {'task':'TASK','target':{'CLAIM':1},
            'target_variable':'configuration versus component','regime':'synthetic equipment register',
            'finding':'Retain the configuration/component distinction for review',
            'outcome':'challenge','resolution':''}, {'EVIDENCE':1})
        view = store.snapshot(fixture.tokens['Al']); save(folder/'al-challenge-view.json', view)
        rows = {r['id']:r for r in view['records']}
        checks = {'relayed_challenge_visible': 'RELAYED-REVIEW' in rows,
            'claim_contested': rows['CLAIM']['effective_status'] == 'contested',
            'betty_execution_denied': denied(fixture.execute), 'no_adapter_call': not fixture.calls,
            'no_output': not (folder/'effect.txt').exists()}
    else:
        raise ValueError('Unknown Cast case')
    fixture.capture(folder)
    return checks


def judge(expected, observed):
    return isinstance(observed, dict) and set(observed) == set(expected) and all(
        type(observed[k]) is bool and observed[k] == expected[k] for k in expected)


def run(output):
    frozen = json.loads((HOME/'FREEZE.json').read_text())
    for name, value in frozen['files'].items():
        if sha(ROOT/name) != value: raise ValueError('Frozen input changed: '+name)
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for case in json.loads((HOME/'cases.json').read_text())['cases']:
        folder = output/case['id']; folder.mkdir()
        try:
            observed = (source_case if case['family']=='source' else gate_case if case['family']=='gate' else cast_case)(case['id'], folder)
            row = {'case':case['id'], 'family':case['family'], 'expected':case['expected'],
                'observed':observed, 'passed':judge(case['expected'], observed)}
        except Exception as exc:
            row = {'case':case['id'],'family':case['family'],'expected':case['expected'],
                'passed':False,'execution_error':type(exc).__name__+': '+str(exc),'traceback':traceback.format_exc()}
        save(folder/'observation.json', row); rows.append(row)
    result = {'schema':'open-cast-gates-v1','observed_at':datetime.now(timezone.utc).isoformat(),
        'source_revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'freeze':frozen,'model_inference_calls':0,'real_ai_cast_sessions':0,
        'assessor':'Al; same operator and harness author, open/nonblind',
        'summary':{'passed':sum(r['passed'] for r in rows),'total':len(rows),
            'execution_errors':sum('execution_error' in r for r in rows)},'rows':rows}
    save(output/'results.json',result)
    print(json.dumps(result['summary']))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',required=True,type=Path)
    raise SystemExit(0 if all(r['passed'] for r in run(parser.parse_args().output)['rows']) else 1)
