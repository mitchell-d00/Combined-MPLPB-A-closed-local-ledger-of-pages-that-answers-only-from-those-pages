"""Switch Test/API: replay a pinned native-compatible diagnostic with disk readback.

Local trusted-operator tool. Not a hosted service or arbitrary vendor adapter.
The original-v1 oracle is immutable. held-candidate-v2 is a separately versioned
owner-directed review-notice contract, not a retroactive pass on retirement.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT/'handoff/al/arachne-question-map-01'
ARCHIVE_SHA='f51b6796e9b04eb7944fbe29e3e26dba0f1c1bd02ba18897d21d7e1e792d2d44'
CONTRACTS=('original-v1','held-candidate-v2')


def run(source,output,contract='original-v1'):
    """Return a JSON receipt; write all first outcomes into a new directory."""
    if contract not in CONTRACTS:raise ValueError('Unknown Switch contract')
    source=Path(source).resolve();dest=Path(output).resolve()
    if dest.exists():raise ValueError('Choose a new output directory; retain earlier results')
    if source==dest or source in dest.parents:raise ValueError('Output must be outside source')
    for name in ['mplpb_answers','mplpb_combined','mplpb_work','resources','tools']:
        if not (source/name).is_dir():raise ValueError('Source lacks native-compatible interface: '+name)
    archive=EVIDENCE/'original-blackbox-evidence.zip'
    raw=archive.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=ARCHIVE_SHA:raise ValueError('Original diagnostic archive changed')
    dest.mkdir(parents=True)
    with zipfile.ZipFile(archive) as z:
        frozen=json.loads(z.read('FREEZE.json'))
        for name,pin in frozen['files'].items():
            if name.startswith('sut/'):continue
            if Path(name).is_absolute() or '..' in Path(name).parts:raise ValueError('Unsafe frozen path')
            data=z.read(name)
            if hashlib.sha256(data).hexdigest()!=pin:raise ValueError('Frozen test bytes changed: '+name)
            target=dest/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
        for name in ['FREEZE.json','continue-01.py','HARNESS-CORRECTION-01.json']:
            (dest/name).write_bytes(z.read(name))
    for name in ['mplpb_answers','mplpb_combined','mplpb_work','resources','tools']:
        shutil.copytree(source/name,dest/'sut'/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    inventory={str(p.relative_to(dest/'sut')):hashlib.sha256(p.read_bytes()).hexdigest() for p in (dest/'sut').rglob('*') if p.is_file()}
    (dest/'CANDIDATE-SOURCE.json').write_text(json.dumps({'source':str(source),'files':inventory},indent=2)+'\n')
    for script,console in [('run.py','first-console.json'),('continue-01.py','continuation-console.json')]:
        with (dest/console).open('w') as out,(dest/(console+'.stderr')).open('w') as err:
            subprocess.run([sys.executable,script],cwd=dest,stdout=out,stderr=err,check=True,timeout=180)
    raw_rows=[]
    for stage in ['first','continuation-01']:raw_rows+=json.loads((dest/stage/'results.json').read_text())
    rows=[r for r in raw_rows if r['outcome']!='ERROR']
    original={'passed':sum(r['outcome']=='PASS' for r in rows),'failed':sum(r['outcome']=='FAIL' for r in rows),'cases':len(rows)}
    if contract=='held-candidate-v2':
        root=dest/'continuation-01/g2-natural'
        before={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*.html')}
        request=[sys.executable,'-m','mplpb_answers','question-map',str(root),'--question','Check approved versus held for Project Kestrel','--profile','internal']
        completed=subprocess.run(request,cwd=dest/'sut',capture_output=True,text=True,timeout=30)
        (dest/'held-candidate-map.stdout.json').write_text(completed.stdout)
        (dest/'held-candidate-map.stderr').write_text(completed.stderr)
        mapping=json.loads(completed.stdout) if completed.returncode==0 else {}
        notices=mapping.get('review_notices',[]);checks={}
        checks['one_review_notice']=len(notices)==1
        if notices:
            n=notices[0];corpus=json.loads((dest/'corpus.json').read_text())
            checks.update(kind=n.get('kind')=='held_candidate',review_required=n.get('review_required') is True,
                no_authority=n.get('execution_authorized') is False and mapping.get('execution_authorized') is False,
                no_source_mutation_claim=n.get('source_status_changed') is False,
                later_decision_date=n.get('chronology',{}).get('relation')=='candidate_later',
                missing_reason_explicit=n.get('reason',{}).get('state')=='not_stated',
                attached_to_approval=n in mapping.get('annotations',{}).get(n.get('approval',{}).get('source_id'),[]))
            for role,status,key in [('approval','Approved','g2-old'),('candidate','Held','g2-new')]:
                field=n.get(role,{})
                path=root/field.get('path','')
                checks[role+'_raw_pin']=path.is_file() and path.resolve().parent==root.resolve() and hashlib.sha256(path.read_bytes()).hexdigest()==field.get('raw_file_sha256')
                proof=field.get('status_evidence',{})
                citations=proof.get('citations',[])
                checks[role+'_exact_status']=proof.get('value','').rstrip('.')==status and bool(citations) and all(c.get('quote') in corpus[key] and c.get('value','').rstrip('.')==status for c in citations)
        checks['disk_unchanged']=all(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==pin for p,pin in before.items())
        replacement={'case':'g2-held-candidate','outcome':'PASS' if checks and all(checks.values()) else 'FAIL','detail':checks,'replaces_for_v2_only':'g2-natural automatic-retirement requirement; original result retained unchanged'}
        rows=[replacement if r['case']=='g2-natural' else r for r in rows]
    receipt={'schema':'switch-test-receipt-v1','contract':contract,'original_v1':original,
        'passed':sum(r['outcome']=='PASS' for r in rows),'failed':sum(r['outcome']=='FAIL' for r in rows),'cases':len(rows),
        'outcomes':rows,'retained_harness_errors':[r for r in raw_rows if r['outcome']=='ERROR'],
        'limits':['Authored same-operator public fixtures; no independent blinding or air-gap attestation.','Source must implement the documented native CLI and local WorkStore interface; arbitrary REST vendor adapters are not supplied.','Version2 checks an attributed held-candidate notice, not automatic source retirement.']}
    (dest/'SWITCH-RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path);p.add_argument('--output',type=Path)
    p.add_argument('--contract',choices=CONTRACTS,default='original-v1')
    p.add_argument('--stdio',action='store_true',help='Local trusted-operator JSON-lines API; no network listener')
    a=p.parse_args()
    if a.stdio:
        for line in sys.stdin:
            try:
                req=json.loads(line)
                if set(req)-{'source','output','contract'}:raise ValueError('Unknown API property')
                value={'ok':True,'result':run(req['source'],req['output'],req.get('contract','original-v1'))}
            except (ValueError,KeyError,TypeError,OSError,subprocess.SubprocessError) as error:value={'ok':False,'error':str(error)}
            print(json.dumps(value),flush=True)
    else:
        if not a.source or not a.output:p.error('--source and --output are required')
        receipt=run(a.source,a.output,a.contract)
        print(json.dumps(receipt,indent=2))
        raise SystemExit(1 if receipt['failed'] else 0)

if __name__=='__main__':main()
