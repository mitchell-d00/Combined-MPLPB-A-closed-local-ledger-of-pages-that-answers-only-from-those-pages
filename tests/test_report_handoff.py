"""Cross-process output recovery must not promote old execution into readiness."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from mplpb_work import Denied
from tools.portable_handoff_fixtures import build, prepare
from tools.report_handoff import inspect_report, report_handoff
from mplpb_work.store import digest


class ReportHandoffTests(unittest.TestCase):
    def test_eight_native_families_reopen_without_dispatch_or_history_edits(self):
        expected={
            'intact': ('passed','intact',True,'ready',False),
            'failed': ('failed','unavailable',True,'withheld',False),
            'missing': ('passed','unavailable',True,'withheld',False),
            'interrupted': ('indeterminate','present_unverified',True,'withheld',False),
            'changed': ('passed','changed',True,'withheld',False),
            'retired': ('passed','intact',False,'withheld',False),
            'pending': ('not_run','unavailable',True,'withheld',True)}
        with TemporaryDirectory() as tmp:
            rows=build(Path(tmp)/'new')
            for row in rows:
                with self.subTest(family=row['family']):
                    self.assertTrue(row['native_reopened'])
                    self.assertTrue(row['audit_unchanged'])
                    if row['family']=='unapproved':
                        self.assertEqual(row['outputs'],[])
                    else:
                        output,=row['outputs']
                        got=tuple(output[k] for k in ('historical_execution','current_artifact',
                            'current_source_eligible','current_readiness','dispatch_permitted'))
                        self.assertEqual(got,expected[row['family']])
                        self.assertFalse(output['delivery_verified'])
                        self.assertFalse(output['deployment_verified'])

    def test_current_warning_recomputed_after_a_later_deletion(self):
        with TemporaryDirectory() as tmp:
            gate,_,calls=prepare(Path(tmp),'intact')
            prior=gate.store.audit(gate.host)
            self.assertEqual(report_handoff(gate.store,gate.host,gate.credential,gate.output)['current_outputs'][0]['current_readiness'],'ready')
            (gate.output/'opening-report.json').unlink()
            observed=report_handoff(gate.store,gate.host,gate.credential,gate.output)['current_outputs'][0]
            self.assertEqual(observed['current_readiness'],'withheld')
            self.assertEqual(observed['historical_action_state'],'completed')
            self.assertEqual(observed['historical_execution'],'passed')
            self.assertEqual(prior,gate.store.audit(gate.host))
            self.assertEqual(len(calls),1)

    def test_model_input_is_not_host_authority(self):
        with TemporaryDirectory() as tmp:
            gate,_,_=prepare(Path(tmp),'intact')
            with self.assertRaises(Denied):
                report_handoff(gate.store,gate.credential,gate.credential,gate.output)

    def test_historical_hash_uses_the_native_text_encoding(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp); text='Purr — ☀\n'; (root/'report.json').write_text(text)
            self.assertEqual(inspect_report(root,'report.json',digest(text)),'intact')
            self.assertEqual(inspect_report(root,'report.json',None),'present_unverified')
            self.assertEqual(inspect_report(root,'../report.json',digest(text)),'unsafe')
            (root/'link.json').symlink_to(root/'report.json')
            self.assertEqual(inspect_report(root,'link.json',digest(text)),'unsafe')
            os.mkfifo(root/'pipe.json')
            self.assertEqual(inspect_report(root,'pipe.json',digest(text)),'unsafe')


if __name__=='__main__':
    unittest.main()
