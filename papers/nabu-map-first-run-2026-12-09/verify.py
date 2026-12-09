"""Verify this paper archive and the retained stage evidence without network."""
from pathlib import Path
import hashlib
import io
import json
import zipfile

root=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
manifest=json.loads((root/'manifest.json').read_text())
for n,row in manifest['files'].items():
 p=root/n;assert p.is_file() and p.stat().st_size==row['bytes'] and sha(p.read_bytes())==row['sha256'],n
def archive(name):
 z=zipfile.ZipFile(root/name);assert z.testzip() is None
 assert len(set(z.namelist()))==len(z.namelist())
 for n in z.namelist():assert not Path(n).is_absolute() and '..' not in Path(n).parts
 return z
original=archive('history/public-recovery-report.zip')
later=archive('history/public-recovery-report-with-t3-follow-up.zip')
assert sha((root/'history/public-recovery-report.zip').read_bytes())=='46021243fb5c3b5f36dc4435957c52ccb00629e49ffe390dcf0ce6dbe7afdf32'
assert sha((root/'history/public-recovery-report-with-t3-follow-up.zip').read_bytes())=='2e22ad63ffbbe8f513d0a81885810c375516f1afa1bebd9e8291a90087b851ac'
for n in original.namelist():assert original.read(n)==later.read(n)==(root/'history'/n).read_bytes()
native=archive('history/operator-published-native.zip')
assert sha((root/'history/operator-published-native.zip').read_bytes())=='e5c088547c3ac15cd010228aefd5838af73b0a408fa3e377f807d06c5c0a315c'
wheels=[n for n in native.namelist() if n.endswith('.whl')];assert len(wheels)==1
assert sha(native.read(wheels[0]))=='85abb03b4403551d1d42e7568410f3cbf2f6f1fe7fac061f410d338c9e062f06'
raw=json.loads(later.read('t3-fresh-cli-results.json'));assert len(raw)==6
assert [r['output']['answer_contract']['answer_supported'] for r in raw]==[True,True,False,False,False,False]
for row in raw[2:]:
 c=row['output']['answer_contract'];assert not c['claims'] and c['diagnostic']['code']=='exact_field_missing'
with archive('t3-status-sandbox-evidence.zip') as z:
 lines=z.read('SHA256SUMS').decode().splitlines();names=[]
 for line in lines:
  digest,n=line.split('  ',1);assert sha(z.read(n))==digest,n;names.append(n)
 assert set(z.namelist())==set(names)|{'SHA256SUMS'}
 freeze=json.loads(z.read('PREIMPLEMENTATION-FREEZE.json'))
 for n,h in freeze['files'].items():assert sha(z.read(n))==h,n
 candidate=json.loads(z.read('candidate-first.json'));assert candidate['passed']==candidate['total']==20
 baseline=json.loads(z.read('baseline.json'));assert baseline['passed']==16 and baseline['total']==20
 for name in ['baseline-benchmark/results.json','candidate-benchmark/results.json']:
  r=json.loads(z.read(name));assert r['exact_supported']==150 and r['paraphrase_supported']==750
  for key in ['nonexistent','missing_field','external','identity']:assert r['counts'][key+'_rejected']==r['counts'][key+'_tested']==50
 score=json.loads(z.read('candidate-exact-score/report.json'))['counts'];assert score['exact_field_value_matches']==900 and score['incorrect_supported']==score['errors']==0
 assert b'Ran 103 tests' in z.read('focused-unit-retest.log') and b'\nOK\n' in z.read('focused-unit-retest.log')
 assert b'FAILED (errors=1)' in z.read('focused-unit-first.log')
 assert b'PASS:' in z.read('replay-clean-01.log')
text=(root/'Nabu_Is_a_Map_Not_a_Courtroom.md').read_text();prompt=(root/'operator-prompt.txt').read_text().strip();assert prompt in text
assert '{{SHIP_RECEIPT}}' not in text and '{{EXACT_PROMPT}}' not in text
ship=json.loads((root/'SHIPPING.json').read_text());checks=json.loads((root/'integration/exact-head-checks.json').read_text())
assert ship['fix_merged'] and ship['merged_tree_equals_tested_head'] and ship['all_checks_passed']==checks['total_count']==13
assert all(c['head_sha']==ship['tested_head'] and c['conclusion']=='success' for c in checks['check_runs'])
for name in ship['integration_logs']:assert (root/name).is_file()
assert 'Ran 2022 tests' in (root/'integration/regression.log').read_text()
assert 'OK (skipped=1)' in (root/'integration/regression.log').read_text()
print('PASS: all paper payload hashes, original stage preservation, diagnostic contracts, sandbox inventory and saved results. This verifies saved evidence; replay.py separately reruns the native experiment.')
