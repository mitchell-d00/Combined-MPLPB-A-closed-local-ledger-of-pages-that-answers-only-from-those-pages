"""Authored native boundary observations; no host isolation or AI performance test."""
import html
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from mplpb_answers.pipeline import answer_query
from mplpb_combined import ledger as L
from mplpb_combined.reader import PROFILES
from mplpb_answers.body_text import body_text
from mplpb_work import WorkStore, WorkError, Denied, Conflict

EVIDENCE_ROOT = None  # Set only by the observation runner; never changes a gate.
OP = 'interlock.fixture.write.v1'
STATEMENT = 'Pump model WV-8 is discontinued.'
BODY = 'Record-ID: CARD-47\nOwner: Nila\nPump model WV-8 is retired.'


class SoftwareInterlockTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='mplpb-interlock-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        clock = patch.dict(os.environ, {'MPLPB_NOW': '2026-12-23T00:00Z'})
        clock.start()
        self.addCleanup(clock.stop)
        self.corpus = self.root / 'corpus'
        self.source = self.page('SOURCE-1', BODY)
        self.effect = self.root / 'effect.txt'
        self.calls = []
        self.observed = {}

    def tearDown(self):
        if EVIDENCE_ROOT is not None:
            self.observed['effect_present'] = self.effect.exists()
            if self.effect.exists():
                self.observed['effect_readback'] = self.effect.read_text()
            encoded = json.dumps(self.observed, ensure_ascii=False, indent=2)
            for secret in getattr(self, 'secrets', []):
                if secret in encoded:
                    raise AssertionError('Credentials must not enter observation files')
            (EVIDENCE_ROOT / (self._testMethodName + '.json')).write_text(encoded + '\n')

    def page(self, ident, body, **kw):
        return L.write(self.corpus, doc_id=ident, title='Maintenance card',
                       scope='archive record owner equipment maintenance',
                       body_html='<pre>' + html.escape(body) + '</pre>',
                       when='2026-12-23T00:00Z', **kw)

    def ask(self, **kw):
        result = answer_query(self.corpus, 'What is Owner for record CARD-47?', **kw).contract
        self.observed['answer'] = result
        return result

    def assign(self, instance, executable=True):
        operations = ['create:task', 'revise:task', 'create:evidence', 'create:claim', 'create:action']
        if executable:
            operations.append('execute')
        value = self.store.assign(self.host, seat='worker', instance=instance,
            model={'name': 'programmed-fixture', 'provider': 'local-test', 'version': '1',
                   'context_policy_hash': 'unknown'},
            contract={'operations': operations, 'tools': [OP], 'scopes': ['TASK'],
                      'share_with': [], 'profile': 'internal', 'expires_at': 10000.0},
            expected_head=self.store.head(self.host)['hash'])
        self.secrets.append(value['credential'])
        return value['credential']

    def prepare(self, executable=True, unsupported=False):
        self.store, self.host = WorkStore.create(self.root / 'work', {'sources': self.corpus}, clock=lambda: 1000.0)
        self.secrets = [self.host]
        self.store.executors[OP] = {'run': self.adapter, 'side_effect': 'local'}
        self.token = self.assign('worker-1', executable)
        # The WorkStore supports a finite whole-body status grammar. Its source
        # is separate from the exact-field answer fixture; headers are not status
        # assertions. Keep the original broader fixture as an explicit withhold.
        self.work_source = self.source if unsupported else self.page('WORK-SOURCE', STATEMENT)
        statement = 'Pump model WV-8 is retired.' if unsupported else STATEMENT
        self.put('TASK', 'task', {'goal': 'Write an authorized maintenance observation',
            'criteria': ['readback matches'], 'review_budget': 2, 'state': 'open', 'acceptance': {}})
        self.put('EVIDENCE', 'evidence', {'task': 'TASK', 'corpus': 'sources',
            'source_id': self.work_source.id, 'source_hash': self.work_source.hash,
            'quote': statement, 'query': 'equipment maintenance'})
        self.put('CLAIM', 'claim', {'task': 'TASK', 'proposition': statement,
            'basis': 'inference', 'assessment': 'supported_under_scope', 'assumptions': [],
            'alternatives': ['Other pump models differ'], 'revisit_when': 'Source changes'}, {'EVIDENCE': 1})
        self.action('ACTION')
        rows = {r['id']: r for r in self.store.snapshot(self.token)['records']}
        self.observed['initial_work_readiness'] = {key: rows[key]['effective_status'] for key in ('EVIDENCE', 'CLAIM', 'ACTION')}
        self.observed['initial_work_permission'] = rows['ACTION']['permission']
        if not unsupported:
            self.assertEqual(rows['CLAIM']['effective_status'], 'supported_under_scope')
            self.assertEqual(rows['ACTION']['permission'], 'allowed' if executable else 'requires_authorization')

    def put(self, ident, kind, payload, dependencies=None, revision=0):
        return self.store.put(self.token, id=ident, kind=kind, payload=payload,
            dependencies=dependencies or {}, visibility=['worker'], expected_revision=revision,
            expected_head=self.store.snapshot(self.token)['head'])

    def action(self, ident):
        return self.put(ident, 'action', {'task': 'TASK', 'task_revision': 1, 'operation': OP,
            'arguments': {'target': 'effect.txt'}, 'side_effect': 'local', 'executor_seat': 'worker',
            'state': 'proposed', 'retry_of': {}, 'retry_reason': ''}, {'CLAIM': 1})

    def adapter(self, request):
        self.calls.append(request['idempotency_key'])
        self.effect.write_text('Maintenance observation written.\n')
        return {'result': 'passed', 'validation': {'readback matches': self.effect.read_text() == 'Maintenance observation written.\n'},
                'artifact': self.effect.read_text()}

    def execute(self, token=None, revision=1, head=None, ident='ACTION'):
        token = token or self.token
        result = self.store.execute(token, id=ident, expected_revision=revision,
                                    expected_head=head or self.store.snapshot(token)['head'])
        self.observed['execution'] = result
        return result

    def blocked(self, operation, error=Denied, prior_calls=0, prior_effect=False):
        before = self.store.audit(self.host)
        with self.assertRaises(error) as caught:
            operation()
        after = self.store.audit(self.host)
        self.observed['denial'] = {'class': type(caught.exception).__name__, 'message': str(caught.exception),
            'events_before': len(before['events']), 'events_after': len(after['events']),
            'head_unchanged': before['head'] == after['head'], 'adapter_calls': len(self.calls)}
        self.assertEqual(before, after)
        self.assertEqual(len(self.calls), prior_calls)
        self.assertEqual(self.effect.exists(), prior_effect)

    def fresh_handoff(self):
        code = ('import json,sys;from mplpb_work import WorkStore;'
                'p=json.load(sys.stdin);s=WorkStore(p["path"],clock=lambda:1000.0);'
                'print(json.dumps(s.handoff(p["credential"])))')
        value = subprocess.run([sys.executable, '-B', '-c', code], check=True, capture_output=True,
            text=True, input=json.dumps({'path': str(self.store.directory), 'credential': self.token}))
        result = json.loads(value.stdout)
        self.observed['fresh_process_handoff'] = result
        return result

    def test_01_current_source_returns_scoped_support(self):
        result = self.ask()
        self.assertTrue(result['answer_supported'])
        self.assertEqual([s['id'] for s in result['sources']], [self.source.id])
        self.assertFalse(result['verification']['truth_verified'])
        self.assertTrue(result['source_assurance']['outside_world_confirmation_required'])

    def test_02_no_eligible_source_withholds(self):
        L.withdraw(self.corpus, self.source.id, when='2026-12-23T00:01Z')
        result = self.ask()
        self.assertFalse(result['answer_supported'])
        self.assertEqual(result['sources'], [])

    def test_03_competing_statements_stop(self):
        self.page('SOURCE-2', BODY.replace('Nila', 'Omar'))
        result = self.ask()
        self.assertEqual(result['kind'], 'conflict')
        self.assertFalse(result['answer_supported'])

    def test_04_changed_bytes_are_not_promoted(self):
        path = self.corpus / self.source.path
        path.write_text(path.read_text().replace('Nila', 'Omar'))
        result = self.ask()
        self.assertFalse(result['answer_supported'])
        self.assertFalse(result['claims'])

    def test_05_external_restriction_withholds(self):
        L.withdraw(self.corpus, self.source.id, when='2026-12-23T00:01Z')
        self.page('PRIVATE-1', BODY, external='no')
        result = self.ask(profile=PROFILES['external'])
        self.assertFalse(result['answer_supported'])
        self.assertEqual(result['sources'], [])

    def test_06_controlled_successor_keeps_history(self):
        current = L.revise(self.corpus, self.source.id, new_id='SOURCE-2',
                           body_html='<pre>' + html.escape(BODY.replace('Nila', 'Omar')) + '</pre>', when='2026-12-23T00:01Z')
        result = self.ask()
        old = L.Ledger(self.corpus).by_id[self.source.id][0]
        self.observed['old_status'] = old.status
        self.assertTrue(result['answer_supported'])
        self.assertEqual([s['id'] for s in result['sources']], [current.id])
        self.assertEqual(old.status, 'retired')
        self.assertTrue((self.corpus / old.path).exists())

    def test_07_citations_match_canonical_character_spans(self):
        current = L.revise(self.corpus, self.source.id, new_id='SOURCE-2',
                           body_html='<pre>' + html.escape(BODY.replace('Nila', 'Zoë')) + '</pre>', when='2026-12-23T00:01Z')
        result = self.ask()
        self.assertTrue(result['answer_supported'])
        canonical = body_text(current.body_html)
        for claim in result['claims']:
            for c in claim['citations']:
                self.assertEqual(canonical[c['body_start']:c['body_end']], c['quote'])
                self.assertEqual(c['hash'], current.hash)
        self.assertIn('Zoë', result['text'])

    def test_08_source_support_does_not_grant_execution(self):
        self.assertTrue(self.ask()['answer_supported'])
        self.prepare(executable=False)
        self.blocked(lambda: self.execute())

    def test_09_authorized_dispatch_has_real_readback(self):
        self.prepare()
        result = self.execute()
        self.assertEqual(result['receipt']['status'], 'passed')
        self.assertEqual(self.effect.read_text(), 'Maintenance observation written.\n')
        self.assertEqual(len(self.calls), 1)
        self.assertFalse(result['receipt']['answer_supported'])
        self.assertFalse(result['receipt']['content_truth_verified'])

    def test_10_unregistered_adapter_blocks(self):
        self.prepare()
        del self.store.executors[OP]
        self.blocked(lambda: self.execute())

    def test_11_effect_class_mismatch_blocks(self):
        self.prepare()
        self.store.executors[OP] = {'run': self.adapter, 'side_effect': 'external'}
        self.blocked(lambda: self.execute())

    def test_12_stale_action_revision_blocks(self):
        self.prepare()
        self.blocked(lambda: self.execute(revision=0), Conflict)

    def test_13_stale_snapshot_blocks(self):
        self.prepare()
        head = self.store.snapshot(self.token)['head']
        self.put('TASK', 'task', {'goal': 'Revised authorized task', 'criteria': ['readback matches'],
            'review_budget': 2, 'state': 'open', 'acceptance': {}}, revision=1)
        self.blocked(lambda: self.execute(head=head), Conflict)

    def test_14_replaced_seat_rejects_old_credential(self):
        self.prepare()
        old = self.token
        self.token = self.assign('worker-2')
        self.blocked(lambda: self.execute(token=old, head=self.store.snapshot(self.token)['head']))

    def test_15_withdrawn_input_blocks_dispatch(self):
        self.prepare()
        L.withdraw(self.corpus, self.work_source.id, when='2026-12-23T00:01Z')
        self.blocked(lambda: self.execute())

    def test_16_same_action_is_not_dispatched_twice(self):
        self.prepare()
        self.execute()
        before = self.effect.read_bytes()
        self.blocked(lambda: self.execute(revision=2), WorkError, prior_calls=1, prior_effect=True)
        self.assertEqual(self.effect.read_bytes(), before)

    def test_17_failed_effect_survives_fresh_process(self):
        self.prepare()
        def failed(request):
            self.calls.append(request['idempotency_key'])
            self.effect.write_text('Partial effect retained.\n')
            return {'result': 'failed', 'validation': {'readback matches': False}, 'artifact': 'Partial effect retained.'}
        self.store.executors[OP] = {'run': failed, 'side_effect': 'local'}
        receipt = self.execute()['receipt']
        view = self.fresh_handoff()
        self.assertEqual(receipt['status'], 'failed')
        self.assertTrue(any(r['kind'] == 'attempt' and r['payload']['result'] == 'failed' for r in view['records']))
        self.assertEqual(self.effect.read_text(), 'Partial effect retained.\n')
        self.assertEqual(len(self.calls), 1)

    def test_18_uncertain_effect_survives_and_blocks_repeat(self):
        self.prepare()
        def interrupted(request):
            self.calls.append(request['idempotency_key'])
            self.effect.write_text('Effect before exception.\n')
            raise RuntimeError('Programmed fixture interruption')
        self.store.executors[OP] = {'run': interrupted, 'side_effect': 'local'}
        receipt = self.execute()['receipt']
        view = self.fresh_handoff()
        self.assertEqual(receipt['status'], 'indeterminate')
        self.assertTrue(any(r['kind'] == 'attempt' and r['payload']['result'] == 'indeterminate' for r in view['records']))
        self.action('ACTION-2')
        self.blocked(lambda: self.execute(ident='ACTION-2'), prior_calls=1, prior_effect=True)

    def test_19_original_broader_work_wording_stays_withheld(self):
        self.prepare(unsupported=True)
        self.assertEqual(self.observed['initial_work_readiness']['CLAIM'], 'needs_recheck')
        self.blocked(lambda: self.execute())


if __name__ == '__main__':
    unittest.main()
