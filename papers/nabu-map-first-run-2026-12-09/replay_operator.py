"""Replay the guided operator's published-wheel benchmark and six CLI probes offline."""
from pathlib import Path
import argparse
import hashlib
import io
import json
import os
import subprocess
import sys
import zipfile

packet=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);args=p.parse_args()
out=args.output.resolve();out.mkdir(parents=True,exist_ok=False)
data=(packet/'history/operator-published-native.zip').read_bytes()
assert hashlib.sha256(data).hexdigest()=='e5c088547c3ac15cd010228aefd5838af73b0a408fa3e377f807d06c5c0a315c'
with zipfile.ZipFile(io.BytesIO(data)) as z:
 assert z.testzip() is None;names=[n for n in z.namelist() if n.endswith('.whl')];assert len(names)==1;wheel=z.read(names[0])
assert hashlib.sha256(wheel).hexdigest()=='85abb03b4403551d1d42e7568410f3cbf2f6f1fe7fac061f410d338c9e062f06'
def extract(data,dest):
 with zipfile.ZipFile(io.BytesIO(data)) as z:
  assert z.testzip() is None
  for n in z.namelist():assert not Path(n).is_absolute() and '..' not in Path(n).parts
  z.extractall(dest)
source=out/'wheel-source';extract(wheel,source)
with zipfile.ZipFile(packet/'t3-status-sandbox-evidence.zip') as z:benchmark_zip=z.read('public-reproduction.zip')
assert hashlib.sha256(benchmark_zip).hexdigest()=='f4d1c8263dbb8dcf9f7ddbc9fc85be5d005864db4c74fce1a93cda1bb4865718'
benchmark=out/'benchmark';extract(benchmark_zip,benchmark)
env=dict(os.environ,PYTHONPATH=str(source),PYTHONDONTWRITEBYTECODE='1')
def run(*cmd):return subprocess.run([sys.executable,*map(str,cmd)],cwd=out,env=env,capture_output=True,text=True)
known=run(benchmark/'reproduce.py','--output',out/'known');(out/'benchmark.log').write_text(known.stdout+known.stderr);assert known.returncode==0
r=json.loads((out/'known/results.json').read_text());assert r['exact_supported']==150 and r['paraphrase_supported']==750
for key in ['nonexistent','missing_field','external','identity']:assert r['counts'][key+'_rejected']==r['counts'][key+'_tested']==50
ledger=out/'fresh-ledger'
created=run('-m','mplpb_combined','write',ledger,'--title','T3 synthetic status','--scope','Disposable reader probe','--body','Current Status: Pending review.')
(out/'create.log').write_text(created.stdout+created.stderr);assert created.returncode==0
original=json.loads((packet/'history/t3-fresh-cli-results.json').read_text());rows=[]
for row in original:
 result=run('-m','mplpb_answers','ask',ledger,row['question'],'--profile','internal','--json');raw=json.loads(result.stdout)
 contract=raw['answer_contract'];expected=row['output']['answer_contract']
 assert result.returncode==row['exit_code']
 assert contract['answer_supported']==expected['answer_supported'] and contract['diagnostic']['code']==expected['diagnostic']['code']
 assert contract['text']==expected['text']
 if not contract['answer_supported']:assert contract['claims']==[]
 rows.append({'question':row['question'],'exit_code':result.returncode,'output':raw})
(out/'fresh-cli-results.json').write_text(json.dumps(rows,indent=2)+'\n')
summary={'scope':'Later Al replay of exact reported wheel contents; not the original operator run or a complete current-main build. Fresh record hashes can vary.','python':sys.version,'canonical':150,'paraphrases':750,'negative_withholds':200,'fresh_cli_cases_matched':6,'status':'PASS'}
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary))
