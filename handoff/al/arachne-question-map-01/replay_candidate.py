"""Replay frozen diagnostic against supplied source; never replace earlier outputs."""
import argparse, hashlib, json, shutil, subprocess, sys, zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--source',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
a=p.parse_args();source=a.source.resolve();dest=a.output.resolve()
if dest.exists():p.error('Choose a new output directory; preserve previous runs')
dest.mkdir(parents=True)
with zipfile.ZipFile(HERE/'original-blackbox-evidence.zip') as z:
    frozen=json.loads(z.read('FREEZE.json'))
    for name,pin in frozen['files'].items():
        if name.startswith('sut/'):continue
        if '..' in Path(name).parts or Path(name).is_absolute():raise ValueError('Unsafe frozen path')
        data=z.read(name)
        if hashlib.sha256(data).hexdigest()!=pin:raise ValueError('Frozen hash mismatch: '+name)
        target=dest/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    for name in ['FREEZE.json','continue-01.py','HARNESS-CORRECTION-01.json']:
        (dest/name).write_bytes(z.read(name))
for name in ['mplpb_answers','mplpb_combined','mplpb_work','resources','tools']:
    shutil.copytree(source/name,dest/'sut'/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
files={str(x.relative_to(dest/'sut')):hashlib.sha256(x.read_bytes()).hexdigest() for x in (dest/'sut').rglob('*') if x.is_file()}
(dest/'CANDIDATE-SOURCE.json').write_text(json.dumps({'source':str(source),'files':files},indent=2)+'\n')
for script,output in [('run.py','first-console.json'),('continue-01.py','continuation-console.json')]:
    with (dest/output).open('w') as out,(dest/(output+'.stderr')).open('w') as err:
        subprocess.run([sys.executable,script],cwd=dest,stdout=out,stderr=err,check=True,timeout=180)
rows=[]
for stage in ['first','continuation-01']:rows+=json.loads((dest/stage/'results.json').read_text())
cases=[r for r in rows if r['outcome']!='ERROR']
summary={'passed':sum(r['outcome']=='PASS' for r in cases),'failed':sum(r['outcome']=='FAIL' for r in cases),'cases':len(cases),'outcomes':[{k:r[k] for k in ['case','outcome']} for r in cases],'retained_harness_errors':[r for r in rows if r['outcome']=='ERROR']}
(dest/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
