"""Switch validates actual replay and local API failure containment."""
import hashlib,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from tools.switch_test import run,ROOT

class SwitchTests(unittest.TestCase):
 def test_replay_preserves_original_oracle_and_separates_notice_contract(self):
  with tempfile.TemporaryDirectory() as tmp:
   out=Path(tmp)/'run';receipt=run(ROOT,out,'held-candidate-v2')
   self.assertEqual(receipt['original_v1'],{'passed':10,'failed':1,'cases':11})
   self.assertEqual((receipt['passed'],receipt['failed'],receipt['cases']),(11,0,11))
   freeze=json.loads((out/'FREEZE.json').read_text())
   for name in ['corpus.json','queries-and-oracle.json','run.py','work_host.py']:
    self.assertEqual(hashlib.sha256((out/name).read_bytes()).hexdigest(),freeze['files'][name])
   self.assertEqual(len(receipt['retained_harness_errors']),1)
 def test_reusing_output_and_output_inside_source_are_refused(self):
  with tempfile.TemporaryDirectory() as tmp:
   with self.assertRaises(ValueError):run(ROOT,tmp)
   with self.assertRaises(ValueError):run(ROOT,ROOT/'do-not-create-switch-output')
   self.assertFalse((ROOT/'do-not-create-switch-output').exists())
 def test_invalid_local_api_requests_return_errors_and_process_continues(self):
  payload='{"source":null,"output":null}\n{"source":"/missing","output":"/missing","extra":true}\n'
  p=subprocess.run([sys.executable,str(ROOT/'tools/switch_test.py'),'--stdio'],input=payload,text=True,capture_output=True,timeout=30)
  self.assertEqual(p.returncode,0);rows=[json.loads(line) for line in p.stdout.splitlines()];self.assertEqual(len(rows),2);self.assertTrue(all(r['ok'] is False for r in rows))
 def test_failed_original_contract_is_a_failing_cli_exit(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=subprocess.run([sys.executable,str(ROOT/'tools/switch_test.py'),'--source',str(ROOT),'--output',str(Path(tmp)/'run'),'--contract','original-v1'],text=True,capture_output=True,timeout=180)
   self.assertEqual(p.returncode,1);self.assertEqual(json.loads(p.stdout)['failed'],1)
