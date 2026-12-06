"""Freeze and verify a scoped archive against the committed Git blob inventory."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import zipfile

root = Path(sys.argv[1])
root.mkdir(mode=0o700)
selected = [
    'README.md','AGENTS.md','llms.txt','HANDOFF.md','index.html','.well-known','.github',
    'docs/CHARON.md','docs/TEAMBUILDING.md','docs/USER_COMFORT_MAP.md','docs/OPEN_WORK.md','docs/TEST_INDEX.md',
    'docs/gremlin/README.md','docs/chronos/README.md','docs/imp/README.md','docs/patch-canned/supplied',
    'handoff/al-notes/README.md','handoff/update.json','handoff/manifest.json','handoff/IMP_TICKER.json',
    'handoff/CHATGITTY_CAST_HANGOUT.md','handoff/betty/casting-01','mplpb_work','mplpb_answers','mplpb_combined',
    'tools','test_tools','tests','resources','examples','browser','evaluation/report-pins/2026-11-25','evaluation/wiki'
]
def git(*args):
    return subprocess.check_output(['git',*args],timeout=120)

commit=git('rev-parse','HEAD').decode().strip()
tree=git('rev-parse','HEAD^{tree}').decode().strip()
archive=root/'candidate.zip'
git('archive','--format=zip','-o',str(archive),commit,'--',*selected)
inventory={}
for item in git('ls-tree','-rz','--full-tree',commit,'--',*selected).split(b'\x00'):
    if not item:
        continue
    header,name=item.split(b'\t')
    mode,kind,oid=header.decode().split()
    assert mode in {'100644','100755'} and kind=='blob',name
    inventory[name.decode()]=oid
with zipfile.ZipFile(archive) as z:
    assert z.comment.decode()==commit and z.testzip() is None
    names=[n for n in z.namelist() if not n.endswith('/')]
    assert set(names)==set(inventory) and len(set(names))==len(names)
    sums={}
    for name in names:
        path=PurePosixPath(name)
        assert not path.is_absolute() and '..' not in path.parts
        raw=z.read(name)
        assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==inventory[name], name
        sums[name]=hashlib.sha256(raw).hexdigest()
    z.extractall(root/'extracted')
assert all(hashlib.sha256((root/'extracted'/n).read_bytes()).hexdigest()==sha for n,sha in sums.items())
manifest=''.join(f'{sha}  {n}\n' for n,sha in sorted(sums.items()))
(root/'SOURCE-SHA256SUMS').write_text(manifest)
pin={'scope':'Scoped candidate archive and local tests; hosted CI tests the full repository separately.',
     'tested_commit':commit,'tested_tree':tree,'archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),
     'member_count':len(names),'source_manifest_sha256':hashlib.sha256(manifest.encode()).hexdigest(),
     'selected_paths':selected}
(root/'CANDIDATE.json').write_text(json.dumps(pin,indent=2)+'\n')
print(json.dumps(pin,indent=2))
