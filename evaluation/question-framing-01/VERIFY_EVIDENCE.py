"""Verify the retained component packet without executing its contents."""
import hashlib,json,sys,tarfile,zipfile,io
from pathlib import Path,PurePosixPath
def digest(data):return hashlib.sha256(data).hexdigest()
def safe(name):
 p=PurePosixPath(name)
 if p.is_absolute() or '..' in p.parts:raise ValueError('Unsafe member: '+name)
def check_zip(data,outer=False):
 with zipfile.ZipFile(io.BytesIO(data)) as z:
  assert z.testzip() is None
  names=z.namelist();assert len(names)==len(set(names))
  for name in names:safe(name)
  manifest=json.loads(z.read('SHA256.json'))
  assert set(manifest)==set(names)-{'SHA256.json'}
  for name,expected in manifest.items():assert digest(z.read(name))==expected,name
  if outer:
   raw=json.loads(z.read('raw-results-SHA256.json'))
   with tarfile.open(fileobj=io.BytesIO(z.read('raw-results.tar.xz')),mode='r:xz') as t:
    members=t.getmembers();assert len(members)==len(raw)
    for m in members:
     safe(m.name);assert m.isfile();assert digest(t.extractfile(m).read())==raw[m.name],m.name
   check_zip(z.read('baseline-expansion.zip'))
   print('PASS outer/member/CRC, '+str(len(raw))+' raw-result hashes and prior expansion manifest')
if __name__=='__main__':
 p=Path(sys.argv[1]);data=p.read_bytes()
 receipt=json.loads((Path(__file__).parent/'PACKET_RECEIPT.json').read_text())
 assert digest(data)==receipt['sha256'],'Outer ZIP hash mismatch'
 check_zip(data,True)
 print('SHA-256 '+digest(data))
