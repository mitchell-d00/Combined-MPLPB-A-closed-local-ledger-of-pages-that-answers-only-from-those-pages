"""Read-only ZIP integrity/coverage checks; never runs a native experiment."""
import hashlib,json,sys,zipfile
from pathlib import PurePosixPath

def verify(path):
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None,'ZIP CRC failure'
  assert len(z.namelist())==len(set(z.namelist())),'Duplicate ZIP member'
  names={i.filename for i in z.infolist() if not i.is_dir()}
  manifest=json.loads(z.read('SHA256.json'))
  assert set(manifest)==names-{'SHA256.json'},'Manifest membership mismatch'
  for name,expected in manifest.items():
   p=PurePosixPath(name);assert not p.is_absolute() and '..' not in p.parts
   assert 'private-custody' not in p.parts and '.git' not in p.parts
   assert p.name not in {'key.json','custodian-key.json','dice.json'},name
   assert hashlib.sha256(z.read(name)).hexdigest()==expected,name
  s=json.loads(z.read('summary/summary.json'))
  assert s['cryptid']['memberships_per_reader']==941
  assert s['cryptid']['same_contracts']+s['cryptid']['changed_contracts']==941
  assert s['public832']['reused_core_memberships_each']+s['public832']['additional_executions_each']==832
  return {'outer_sha256':hashlib.sha256(open(path,'rb').read()).hexdigest(),'members_verified':len(manifest),'zip_crc':'PASS','scope':'Integrity and recorded denominator identities only; not a new execution, semantic grade or publication receipt.'}
if __name__=='__main__':print(json.dumps(verify(sys.argv[1]),indent=2))
