from pathlib import Path, PurePosixPath
import hashlib,json,re,sys,zipfile

p=Path(sys.argv[1])
values=dict(line.split(': ',1) for line in p.read_text().splitlines() if ': ' in line and not line.startswith('Give '))
try:
 for k in ('PR URL','ZIP URL','Full commit','ZIP path','Expected SHA-256'):
    if not values.get(k):
        raise ValueError('Missing literal '+k)
 digest=values['Expected SHA-256']
 head=values['Full commit']
 path=PurePosixPath(values['ZIP path'])
 assert re.fullmatch('[0-9a-f]{64}',digest) and re.fullmatch('[0-9a-f]{40}',head)
 assert not path.is_absolute() and '..' not in path.parts
 assert values['PR URL']=='https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/261'
 assert values['ZIP URL']==f'https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/{head}/{path}'
 raw=Path(sys.argv[2])
 if hashlib.sha256(raw.read_bytes()).hexdigest()!=digest:
    raise ValueError('Published bytes differ from the pinned SHA-256')
 with zipfile.ZipFile(raw) as z:
    assert z.testzip() is None
    manifest=json.loads(z.read('SHA256SUMS.json'))
    assert len(z.namelist())==len(manifest)+1 and set(z.namelist())==set(manifest)|{'SHA256SUMS.json'}
    assert {'DUMMY.txt','HANDOFF-CONTRACT.md'}<=set(manifest)
    assert all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in manifest.items())
 print(json.dumps({'state':'verified','sha256':digest,'members':len(manifest),'crc':'pass'}))
except (ValueError,AssertionError,OSError,zipfile.BadZipFile) as e:
 print(json.dumps({'state':'incomplete','reason':str(e)}))
 raise SystemExit(2)
