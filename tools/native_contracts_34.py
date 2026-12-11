"""Run the 34 declared Combined MPLPB/Nabu native contracts, not human studies.

python -m research_lab.mplpb_native_34 --source /path/to/combined --output NEW_DIR
Use --contracts to replay a separately frozen neutral matrix. No model calls.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import subprocess
import sys
import time


def sha(data):return hashlib.sha256(data).hexdigest()


def run(source, contracts, output, timeout=180):
    source, contracts, output = map(Path, (source, contracts, output))
    source = source.resolve(); output = output.resolve()
    # Never overwrite a first outcome or let unittest write logs into the tested tree.
    if output.exists():raise ValueError('Output must be a new directory')
    if source == output or source in output.parents:raise ValueError('Output must be outside source')
    if timeout<=0:raise ValueError('Timeout must be positive')
    raw = contracts.read_bytes(); matrix = json.loads(raw)
    rows = matrix['contracts']
    if [r['id'] for r in rows] != ['T%02d'%i for i in range(1,35)]:raise ValueError('Expected ordered T01 through T34')
    for row in rows:
        if not row['unittest'] or any(not re.fullmatch(r'tests\.[A-Za-z0-9_.]+',t) for t in row['unittest']):
            raise ValueError('Invalid unittest identifiers')
    output.mkdir(parents=True)
    output.joinpath('contracts.json').write_bytes(raw)
    git = lambda *args: subprocess.check_output(['git','-C',str(source),*args],text=True).strip()
    files = subprocess.check_output(['git','-C',str(source),'ls-files','-z','--cached','--others','--exclude-standard']).split(b'\0')
    inventory = {}
    for name in sorted(set(files)):
        if not name:continue
        path=source/os.fsdecode(name)
        if path.is_file() and not path.is_symlink():inventory[os.fsdecode(name)] = sha(path.read_bytes())
    frozen = dict(schema='native34-source-freeze-v1',head=git('rev-parse','HEAD'),tree=git('rev-parse','HEAD^{tree}'),dirty=bool(git('status','--porcelain')),
                  python=sys.version,executable=sys.executable,matrix_sha256=sha(raw),runner_sha256=sha(Path(__file__).read_bytes()),
                  source_inventory_sha256=sha(json.dumps(inventory,sort_keys=True).encode()),source_inventory=inventory,
                  mode='Authored native contracts only; original research protocols not executed.')
    output.joinpath('freeze.json').write_text(json.dumps(frozen,indent=2)+'\n')
    results=[]
    for row in rows:
        before = resource.getrusage(resource.RUSAGE_CHILDREN); start=time.monotonic()
        command=[sys.executable,'-m','unittest',*row['unittest'],'-v']
        try:
            process=subprocess.Popen(command,cwd=source,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            pid=process.pid
            try:stdout,stderr=process.communicate(timeout=timeout); timed_out=False
            except subprocess.TimeoutExpired:
                process.kill();stdout,stderr=process.communicate();timed_out=True
            code=process.returncode
        except OSError as exc:
            stdout=b'';stderr=str(exc).encode();code=-1;pid=None;timed_out=False
        after=resource.getrusage(resource.RUSAGE_CHILDREN)
        log=stderr.decode('utf-8','replace')
        match=re.search(r'Ran (\d+) tests?',log); count=int(match[1]) if match else 0
        skipped=re.search(r'skipped=(\d+)',log); skipped=int(skipped[1]) if skipped else 0
        status='PASS' if code==0 and count and not skipped else 'NOT_RUN' if code==0 and skipped else 'FAIL'
        for suffix,data in [('stdout',stdout),('stderr',stderr)]:output.joinpath(row['id']+'.'+suffix+'.log').write_bytes(data)
        result=dict(id=row['id'],title=row['title'],status=status,returncode=code,test_count=count,skipped=skipped,pid=pid,timed_out=timed_out,
                    wall_seconds=time.monotonic()-start,cpu_seconds=after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime,
                    children_peak_rss=after.ru_maxrss,peak_rss_units='KiB on Linux; bytes on macOS',
                    peak_rss_scope='cumulative_children_high_water_not_per_family_increment',
                    human_seconds=None,money=None,model_tokens=None,command=command,
                    stdout_sha256=sha(stdout),stderr_sha256=sha(stderr),original_research=row['original_research'])
        results.append(result)
        output.joinpath('progress.json').write_text(json.dumps(results,indent=2)+'\n')
        print(row['id'],status,count,'native tests',flush=True)
    # A passing transcript from changed source is not a qualifying replay.
    ending_files = subprocess.check_output(['git','-C',str(source),'ls-files','-z','--cached','--others','--exclude-standard']).split(b'\0')
    ending_inventory = {}
    for name in sorted(set(ending_files)):
        if not name:continue
        path=source/os.fsdecode(name)
        if path.is_file() and not path.is_symlink():ending_inventory[os.fsdecode(name)] = sha(path.read_bytes())
    ending_head=git('rev-parse','HEAD'); ending_dirty=bool(git('status','--porcelain'))
    stable=(ending_inventory==inventory and ending_head==frozen['head'] and ending_dirty==frozen['dirty']
            and sha(contracts.read_bytes())==frozen['matrix_sha256'] and sha(Path(__file__).read_bytes())==frozen['runner_sha256'])
    native_passes=sum(r['status']=='PASS' for r in results)
    summary=dict(schema='mplpb-nabu-native34-result-v1',native_contracts=len(rows),passed=native_passes,
                 source_stable_after_run=stable,qualifying_passed=native_passes if stable else 0,
                 ending_head=ending_head,ending_dirty=ending_dirty,
                 failures=[r['id'] for r in results if r['status']=='FAIL'],not_run=[r['id'] for r in results if r['status']=='NOT_RUN'],
                 original_research_protocols_executed=0,independent_qualification=False,results=results)
    output.joinpath('summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    return summary


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',required=True,type=Path);parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--contracts',type=Path,default=next((p for p in (Path(__file__).resolve().parents[1]/'research'/'mplpb_nabu_tests_34_v1.json', Path(__file__).resolve().parents[1]/'evaluation'/'native-contracts-34'/'contracts.json') if p.is_file()), None))
    parser.add_argument('--timeout',type=float,default=180)
    args=parser.parse_args()
    if args.contracts is None:parser.error('Supply --contracts with a frozen native matrix')
    result=run(args.source,args.contracts,args.output,args.timeout)
    return int(result['qualifying_passed']!=34)


if __name__=='__main__':raise SystemExit(main())
