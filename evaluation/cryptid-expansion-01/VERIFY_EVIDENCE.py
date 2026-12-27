"""Verify public expansion packet bytes, nested members and pinned native kits.

Read-only integrity check; runs no native answer experiment or semantic grading.
"""
import hashlib,io,json,sys,tarfile,zipfile
from pathlib import PurePosixPath

def digest(raw):return hashlib.sha256(raw).hexdigest()
def safe(name):
 p=PurePosixPath(name);assert not p.is_absolute() and '..' not in p.parts
 assert '.git' not in p.parts and 'private-custody' not in p.parts
 assert p.name not in {'key.json','custodian-key.json','dice.json'},name

def zip_manifest(z):
 assert z.testzip() is None,'ZIP CRC failure';names=[v.filename for v in z.infolist() if not v.is_dir()];assert len(names)==len(set(names))
 m=json.loads(z.read('SHA256.json'));assert set(m)==set(names)-{'SHA256.json'}
 for n,h in m.items():safe(n);assert digest(z.read(n))==h,n
 return m

def verify(path,expected=None):
 raw=open(path,'rb').read();outer=digest(raw)
 if expected:assert outer==expected,'Outer SHA-256 mismatch'
 with zipfile.ZipFile(io.BytesIO(raw)) as z:
  manifest=zip_manifest(z);freeze=json.loads(z.read('ROUND_FREEZE.json'));plan=json.loads(z.read('EXECUTION_PLAN.json'));summary=json.loads(z.read('summary/summary.json'))
  assert digest(z.read('ROUND_FREEZE.json'))==plan['freeze_sha256'];assert plan['pre_run_commit']==summary['pre_run_commit']
  with zipfile.ZipFile(io.BytesIO(z.read('public-inputs.zip'))) as inputs:public=zip_manifest(inputs)
  assert {'evaluation/cryptid-expansion-01/'+n:h for n,h in freeze['public_files'].items()}==public
  correction=json.loads(z.read('repair01/CORRECTION_FREEZE.json'))
  correction_plan=json.loads(z.read('repair01/EXECUTION_PLAN.json'))
  assert digest(z.read('repair01/CORRECTION_FREEZE.json'))==correction_plan['correction_freeze_sha256']
  with zipfile.ZipFile(io.BytesIO(z.read('repair01/public-inputs.zip'))) as inputs:corrected=zip_manifest(inputs)
  assert {'evaluation/cryptid-expansion-01-repair01/'+n:h for n,h in correction['public_files'].items()}==corrected
  with tarfile.open(fileobj=io.BytesIO(z.read('raw-results.tar.xz')),mode='r:xz') as tar:
   actual={};expected_raw=None
   for member in tar.getmembers():
    assert member.isfile(),member.name;safe(member.name);payload=tar.extractfile(member).read()
    if member.name=='RAW_SHA256.json':expected_raw=json.loads(payload)
    else:assert member.name not in actual;actual[member.name]=digest(payload)
   assert actual==expected_raw,'Raw result manifest mismatch'
  native={}
  with zipfile.ZipFile(io.BytesIO(z.read('native-kits/runtime-archived.zip'))) as kit:native['archived']={n:digest(kit.read(n)) for n in kit.namelist() if n.endswith('.py')}
  with tarfile.open(fileobj=io.BytesIO(z.read('native-kits/runtime-current-source.tar')),mode='r:') as kit:native['current']={m.name:digest(kit.extractfile(m).read()) for m in kit.getmembers() if m.isfile() and m.name.endswith('.py')}
  for role,files in native.items():assert files==freeze['reader_runtime'][role]['files'],role
  assert summary['all_frozen_inputs_native_unchanged'] is True
 return {'outer_sha256':outer,'outer_member_hashes':len(manifest),'public_input_hashes':len(public),'corrected_input_hashes':len(corrected),'raw_result_hashes':len(actual),'native_files':{r:len(v) for r,v in native.items()},'zip_crc':'PASS','scope':'Integrity and pinned native identities; no new execution, semantic assessment or independent validation.'}
if __name__=='__main__':print(json.dumps(verify(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None),indent=2))
