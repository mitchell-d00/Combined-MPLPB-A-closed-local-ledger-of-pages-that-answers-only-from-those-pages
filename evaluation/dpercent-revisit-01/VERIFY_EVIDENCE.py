"""Verify the component packet and its two source/result member manifests."""
import hashlib,io,json,sys,tarfile,zipfile
from pathlib import Path,PurePosixPath
sha=lambda data:hashlib.sha256(data).hexdigest()
def safe(n):
 p=PurePosixPath(n)
 if p.is_absolute() or '..' in p.parts:raise ValueError('Unsafe member '+n)
def verify(path):
 data=Path(path).read_bytes();receipt=json.loads((Path(__file__).parent/'PACKET_RECEIPT.json').read_text())
 assert sha(data)==receipt['sha256'],'Outer hash mismatch'
 with zipfile.ZipFile(io.BytesIO(data)) as z:
  assert z.testzip() is None
  names=z.namelist();assert len(names)==len(set(names))
  manifest=json.loads(z.read('SHA256.json'));assert set(manifest)==set(names)-{'SHA256.json'}
  for n,h in manifest.items():safe(n);assert sha(z.read(n))==h,n
  counts={}
  for stem in ['raw-results','public-inputs']:
   expected=json.loads(z.read(stem+'-SHA256.json'))
   with tarfile.open(fileobj=io.BytesIO(z.read(stem+'.tar.xz')),mode='r:xz') as t:
    members=t.getmembers();assert len(members)==len(expected)
    for m in members:
     safe(m.name);assert m.isfile();assert sha(t.extractfile(m).read())==expected[m.name],m.name
   counts[stem]=len(expected)
 print(json.dumps({'sha256':sha(data),'outer_members':len(manifest),'nested_files':counts,'scope':'Integrity only, not a semantic or deployment verdict.'}))
if __name__=='__main__':verify(sys.argv[1])
