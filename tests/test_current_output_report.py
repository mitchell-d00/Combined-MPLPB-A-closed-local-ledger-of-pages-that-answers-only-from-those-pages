"""Fixed-state software checks of the native readiness operation."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

import mplpb_work
from mplpb_combined.record import upsert_meta
from mplpb_work import Denied, WorkError
from mplpb_work.api import request
from mplpb_work.local_artifacts import inspect
from mplpb_work.store import digest
from tests import test_specialist_continuity


class CurrentOutputTests(unittest.TestCase):
    fixture = test_specialist_continuity.ContinuityTests
    setUp = fixture.setUp
    adapter = fixture.adapter
    assign = fixture.assign
    task = fixture.task
    evidence = fixture.evidence
    claim = fixture.claim
    action = fixture.action
    put = fixture.put
    prepare = fixture.prepare
    execute = fixture.execute

    def saved_output(self):
        self.prepare()
        execution = self.execute()
        path = self.store.directory / 'artifacts' / 'answer.txt'
        path.parent.mkdir()
        path.write_bytes(b'Saved output for the readiness fixture.\n')
        stored = self.store_output(execution, path)
        return execution, stored, path

    def store_output(self, execution, path):
        return self.store.record_external_receipt(
            self.host, receipt=execution['receipt']['id'], kind='STORE',
            artifact='Host description of the stored output',
            local_artifact=path.name,
            expected_artifact_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            expected_head=self.store.head(self.host)['hash'])

    @staticmethod
    def parameters(execution, stored):
        return {'op': 'current_output_report', 'execution_receipt_id': execution['receipt']['id'],
                'storage_receipt_id': stored['id']}

    def report(self, execution, stored):
        return request(self.store, self.host, self.parameters(execution, stored), host_operations=True)

    def test_ready_reports_raw_file_and_transitive_support(self):
        execution, stored, path = self.saved_output()
        report = self.report(execution, stored)
        self.assertEqual(report['status'], 'ready')
        self.assertEqual(report['schema'], 'mnemosyne-current-output-v1')
        self.assertEqual(report['observed_at'], self.now[0])
        self.assertEqual(report['execution_receipt_id'], execution['receipt']['id'])
        self.assertEqual(report['storage_receipt_id'], stored['id'])
        self.assertEqual(report['workspace_id'], digest(self.store.audit(self.host)['events'][0]))
        self.assertEqual(report['profile'], 'internal')
        raw_pin = hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(report['output'], {'relative_path':path.name, 'expected_raw_sha256':raw_pin,
                                           'raw_sha256':raw_pin, 'bytes':len(path.read_bytes())})
        self.assertNotEqual(report['historical_execution']['artifact_hash'], raw_pin)
        self.assertEqual(report['historical_execution']['status'], 'passed')
        support = {row['record_id']: row for row in report['support']}
        self.assertEqual(set(support), {'C1', 'E1'})
        self.assertEqual(support['C1']['actual_revision'], support['C1']['expected_revision'])
        self.assertEqual(support['E1']['source']['source_hash'], self.source.hash)

    def test_unrelated_file_keeps_ready(self):
        execution, stored, path = self.saved_output()
        path.with_name('unrelated.txt').write_text('Unrelated shelf annotation')
        self.assertEqual(self.report(execution, stored)['status'], 'ready')

    def test_changed_output_preserves_original_execution_and_store(self):
        execution, stored, path = self.saved_output()
        before = self.store.path.read_bytes()
        path.write_bytes(b'Different output bytes')
        report = self.report(execution, stored)
        self.assertEqual(report['status'], 'withheld')
        self.assertEqual(report['reasons'], [{'code':'output_digest_mismatch'}])
        self.assertEqual(report['historical_execution']['status'], 'passed')
        self.assertEqual(report['output']['raw_sha256'], hashlib.sha256(path.read_bytes()).hexdigest())
        self.assertEqual(stored['local_storage']['raw_sha256'], report['output']['expected_raw_sha256'])
        self.assertEqual(self.store.path.read_bytes(), before)

    def test_required_record_revision_changes(self):
        execution, stored, _ = self.saved_output()
        self.put('finder', 'C1', 'claim', self.claim(revisit_when='After a revised date'), {'E1':1}, revision=1)
        report = self.report(execution, stored)
        self.assertEqual(report['status'], 'withheld')
        self.assertIn({'code':'support_revision_changed', 'record_id':'C1'}, report['reasons'])
        self.assertEqual(report['support'][0]['actual_revision'], 2)

    def test_required_source_bytes_change(self):
        execution, stored, _ = self.saved_output()
        source = self.corpus / self.source.path
        raw = source.read_bytes()
        changed = raw.replace(b'Component X remains available.', b'Component Z remains available.')
        self.assertNotEqual(changed, raw)
        source.write_bytes(changed)
        report = self.report(execution, stored)
        self.assertEqual(report['status'], 'withheld')
        self.assertIn({'code':'support_ineligible', 'record_id':'C1'}, report['reasons'])

    def test_required_source_is_withdrawn(self):
        execution, stored, _ = self.saved_output()
        source = self.corpus / self.source.path
        source.write_text(upsert_meta(source.read_text(), 'status', 'retired'))
        report = self.report(execution, stored)
        self.assertEqual(report['status'], 'withheld')
        self.assertIn({'code':'support_ineligible', 'record_id':'C1'}, report['reasons'])

    def test_other_execution_store_same_bytes_is_withheld(self):
        execution, stored, path = self.saved_output()
        self.put('builder', 'A2', 'action', self.action(), {'C1':1})
        other = self.store_output(self.execute('A2'), path)
        self.assertEqual(other['local_storage']['raw_sha256'], stored['local_storage']['raw_sha256'])
        report = self.report(execution, other)
        self.assertEqual(report['status'], 'withheld')
        self.assertEqual(report['reasons'], [{'code':'receipt_relationship_mismatch'}])
        self.assertIsNone(report['output'])

    def test_missing_store_is_withheld(self):
        execution, _, _ = self.saved_output()
        report = self.report(execution, {'id':'unknown'})
        self.assertEqual(report['status'], 'withheld')
        self.assertEqual(report['reasons'], [{'code':'storage_receipt_missing'}])

    def test_store_without_binding_remains_unverified(self):
        execution, _, _ = self.saved_output()
        legacy = self.store.record_external_receipt(
            self.host, receipt=execution['receipt']['id'], kind='STORE',
            artifact='A historical description survives independently',
            expected_head=self.store.head(self.host)['hash'])
        report = self.report(execution, legacy)
        self.assertEqual(report['status'], 'unverified')
        self.assertEqual(report['reasons'], [{'code':'readiness_binding_unavailable'}])
        self.assertEqual(report['historical_execution']['status'], 'passed')
        self.assertIsNone(report['output'])

    def test_caller_asserted_status_and_cached_response_are_rejected(self):
        execution, stored, _ = self.saved_output()
        data = self.parameters(execution, stored)
        cached = self.report(execution, stored)
        for attempt in (dict(data, status='ready'), dict(data, output=cached)):
            with self.subTest(extra=set(attempt)-set(data)):
                with self.assertRaisesRegex(WorkError, 'Invalid work request fields'):
                    request(self.store, self.host, attempt, host_operations=True)

    def test_seat_and_invalid_host_requests_are_rejected(self):
        execution, stored, _ = self.saved_output()
        data = self.parameters(execution, stored)
        with self.assertRaisesRegex(WorkError, 'Unknown or unavailable'):
            request(self.store, self.tokens['builder'], data)
        for wrong in (self.tokens['builder'], '0' * 48):
            with self.subTest(credential_class=('seat' if wrong == self.tokens['builder'] else 'invalid')):
                with self.assertRaisesRegex(Denied, 'Credential rejected'):
                    request(self.store, wrong, data, host_operations=True)

    def test_completion_transition_keeps_original_contract_ready(self):
        execution, stored, _ = self.saved_output()
        done = dict(self.task(), state='done', acceptance={execution['attempt']:1})
        self.put('reviewer', 'T1', 'task', done, revision=1)
        report = self.report(execution, stored)
        self.assertEqual(report['status'], 'ready')
        self.assertIn(execution['attempt'], {row['record_id'] for row in report['support']})

    def test_changed_task_goal_is_withheld(self):
        execution, stored, _ = self.saved_output()
        self.put('finder', 'T1', 'task', dict(self.task(), goal='Another goal'), revision=1)
        self.assertEqual(self.report(execution, stored)['reasons'], [{'code':'task_contract_changed'}])

    def test_changed_task_criteria_are_withheld(self):
        execution, stored, _ = self.saved_output()
        self.put('finder', 'T1', 'task', dict(self.task(), criteria=['Different check']), revision=1)
        self.assertEqual(self.report(execution, stored)['reasons'], [{'code':'task_contract_changed'}])

    def test_changed_task_input_set_is_withheld(self):
        execution, stored, _ = self.saved_output()
        self.put('finder', 'E2', 'evidence', self.evidence('Component X remains available.'))
        self.put('finder', 'T1', 'task', self.task(), deps={'E2':1}, revision=1)
        self.assertEqual(self.report(execution, stored)['reasons'], [{'code':'task_contract_changed'}])

    def test_repeated_report_reads_again_without_writes(self):
        execution, stored, path = self.saved_output()
        before = (self.store.path.read_bytes(), path.read_bytes(), path.stat().st_mtime_ns, len(self.calls))
        with patch('mplpb_work.mnemosyne.inspect', wraps=inspect) as inspector:
            first = self.report(execution, stored)
            self.now[0] += 2
            second = self.report(execution, stored)
            self.assertEqual(inspector.call_count, 2)
        self.assertEqual(first['status'], second['status'])
        self.assertEqual(second['status'], 'ready')
        self.assertGreater(second['observed_at'], first['observed_at'])
        self.assertEqual((self.store.path.read_bytes(), path.read_bytes(), path.stat().st_mtime_ns, len(self.calls)), before)

    def test_fresh_cli_ready_and_absent(self):
        execution, stored, path = self.saved_output()
        credential = self.base / 'credential.json'
        with open(credential, 'x', opener=lambda name, flags: os.open(name, flags, 0o600)) as target:
            json.dump({'authority_credential': self.host}, target)
        data = self.parameters(execution, stored)
        runtime = Path(mplpb_work.__file__).resolve()
        if os.environ.get('MPLPB_ACCEPTANCE_INSTALLED'):
            self.assertIn(Path(sys.prefix).resolve(), runtime.parents)
            cwd = self.base
        else:
            cwd = runtime.parent.parent
        call = [sys.executable, '-B', '-m', 'mplpb_work', 'request', str(self.store.directory),
                '--credential-file', str(credential)]
        before = self.store.path.read_bytes()
        for status in ('ready','withheld'):
            with self.subTest(status=status):
                if status == 'withheld':
                    path.unlink()
                received = subprocess.run(call, input=json.dumps(data), text=True, capture_output=True,
                                          cwd=cwd, check=True, timeout=20)
                report = json.loads(received.stdout)
                self.assertEqual(report['status'], status)
                self.assertEqual(report['execution_receipt_id'], execution['receipt']['id'])
                if status == 'withheld':
                    self.assertEqual(report['reasons'], [{'code':'output_unavailable'}])
        self.assertEqual(self.store.path.read_bytes(), before)
