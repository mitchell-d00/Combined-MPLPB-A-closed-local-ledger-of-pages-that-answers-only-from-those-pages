from pathlib import Path
import hashlib,json,shutil,subprocess,sys,zipfile
here=Path(__file__).resolve().parent
r=Path(sys.argv[1]);r.mkdir()
members={'DUMMY.txt':(here/'dummy.txt').read_bytes(),'HANDOFF-CONTRACT.md':Path('docs/FROZEN_TARTARUS_HANDOFF.md').read_bytes()}
zipfile_path=r/'local-dummy.zip'
with zipfile.ZipFile(zipfile_path,'x') as z:
    for n,b in members.items():z.writestr(n,b)
    z.writestr('SHA256SUMS.json',json.dumps({n:hashlib.sha256(b).hexdigest() for n,b in members.items()}))
sha=hashlib.sha256(zipfile_path.read_bytes()).hexdigest()
card='''Give this to Al — local syntax fixture only
Run: Local dummy, no published artifact is implied.
PR URL: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/261
ZIP URL: https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/e888354637e948a0581ecd2a42a79babd0caecfd/synthetic/dummy.zip
Full commit: e888354637e948a0581ecd2a42a79babd0caecfd
ZIP path: synthetic/dummy.zip
Expected SHA-256: '''+sha+'\n'
(r/'card.txt').write_text(card)
(r/'missing.txt').write_text(card.rsplit('Expected SHA-256:',1)[0])
shutil.copyfile(zipfile_path,r/'changed.zip')
with (r/'changed.zip').open('ab') as f:f.write(b'explicitly changed copy')
for name,in_card,in_zip,expected in [('positive','card.txt','local-dummy.zip',0),('missing','missing.txt','local-dummy.zip',2),('changed','card.txt','changed.zip',2)]:
    cmd=[sys.executable,str(here/'verify-card.py'),str(r/in_card),str(r/in_zip)]
    x=subprocess.run(cmd,capture_output=True)
    (r/(name+'.stdout')).write_bytes(x.stdout)
    (r/(name+'.stderr')).write_bytes(x.stderr)
    (r/(name+'.exit')).write_text(str(x.returncode)+'\n')
    assert x.returncode==expected
(r/'staged-worksheet.json').write_text(json.dumps({'mode':'synthetic documentary only','sequence':['prepare dummy','verify public release scope','retain first receipt','hold later keys pending separate authorization'],'disclosed':False,'participants':0},indent=2)+'\n')
