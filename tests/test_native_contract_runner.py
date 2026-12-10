"""The native runner must fail closed on bad matrices and missing executions."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from tools.native_contracts_34 import run


class NativeRunnerTests(unittest.TestCase):
    def setUp(self):
        folder=TemporaryDirectory();self.addCleanup(folder.cleanup)
        self.root=Path(folder.name);self.source=self.root/'source';self.source.mkdir()
        self.matrix=self.root/'contracts.json';self.output=self.root/'out'
        self.rows=[dict(id='T%02d'%i,title='Harness control',unittest=['tests.example'],original_research={'status':'NOT_RUN_BY_THIS_SUITE'}) for i in range(1,35)]
        self.save()

    def save(self):self.matrix.write_text(json.dumps({'contracts':self.rows}))

    def test_rejects_existing_or_nested_output(self):
        self.output.mkdir()
        for destination in (self.output,self.source/'out'):
            with self.assertRaises(ValueError):run(self.source,self.matrix,destination)

    def test_rejects_missing_duplicate_or_command_matrix(self):
        for mutation in ('missing','duplicate','command'):
            with self.subTest(mutation=mutation):
                original=json.loads(json.dumps(self.rows))
                if mutation=='missing':self.rows.pop()
                if mutation=='duplicate':self.rows[-1]['id']='T01'
                if mutation=='command':self.rows[0]['unittest']=['tests.example; touch surprise']
                self.save()
                with self.assertRaises(ValueError):run(self.source,self.matrix,self.output)
                self.assertFalse(self.output.exists());self.rows=original

    def test_zero_tests_and_skips_never_count_as_pass(self):
        from contextlib import redirect_stdout
        import io
        class Child:
            pid=123;returncode=0
            def communicate(self,timeout):return b'',b'Ran 0 tests in 0.0s\nOK\n'
        def git(command,**kwargs):return b'' if '-z' in command else 'HEAD' if 'rev-parse' in command else ''
        with patch('tools.native_contracts_34.subprocess.check_output',side_effect=git),patch('tools.native_contracts_34.subprocess.Popen',return_value=Child()),redirect_stdout(io.StringIO()):
            result=run(self.source,self.matrix,self.output)
        self.assertEqual(result['passed'],0);self.assertEqual(len(result['failures']),34)
        self.assertEqual(result['original_research_protocols_executed'],0)
        class Skipped(Child):
            def communicate(self,timeout):return b'',b'Ran 1 test in 0.0s\nOK (skipped=1)\n'
        with patch('tools.native_contracts_34.subprocess.check_output',side_effect=git),patch('tools.native_contracts_34.subprocess.Popen',return_value=Skipped()),redirect_stdout(io.StringIO()):
            result=run(self.source,self.matrix,self.root/'skipped')
        self.assertEqual(result['passed'],0);self.assertEqual(len(result['not_run']),34)

    def test_source_change_invalidates_an_otherwise_passing_run(self):
        from contextlib import redirect_stdout
        import io
        changed=[]
        class Child:
            pid=123;returncode=0
            def communicate(self,timeout):
                changed.append(True)
                return b'',b'Ran 1 test in 0.0s\nOK\n'
        def git(command,**kwargs):
            if '-z' in command:return b''
            if 'rev-parse' in command:return 'HEAD'
            return ' M source' if changed else ''
        with patch('tools.native_contracts_34.subprocess.check_output',side_effect=git),patch('tools.native_contracts_34.subprocess.Popen',return_value=Child()),redirect_stdout(io.StringIO()):
            result=run(self.source,self.matrix,self.output)
        self.assertEqual(result['passed'],34)
        self.assertFalse(result['source_stable_after_run'])
        self.assertEqual(result['qualifying_passed'],0)
