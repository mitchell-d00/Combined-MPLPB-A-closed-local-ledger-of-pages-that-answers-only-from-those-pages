"""Run the casting-01 documentary walkthrough on a checked repository tree."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile

LABEL = 'Charon — Orient a new session / recover role and working state'
GUIDE = 'docs/CHARON.md'
REPOSITORY = 'mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read(root, name):
    return (root / name).read_text(encoding='utf-8')


def check_archive(guide, facts, scratch):
    """Exercise the guide's actual bounded HTTP and ZIP inspection commands."""
    explicit = facts['explicit']
    raw_url = f"https://raw.githubusercontent.com/{REPOSITORY}/{explicit['active_head']}/{explicit['path']}"
    commands = [
        f"curl -fsSL --max-time 30 '{raw_url}' -o charon-example.zip",
        "printf '%s  %s\\n' '" + explicit['sha256'] + "' 'charon-example.zip' | sha256sum -c -",
        "python3 -m zipfile -t charon-example.zip",
        "python3 -m zipfile -l charon-example.zip",
    ]
    blocks = re.findall(r'^\x60{3}sh\n(.*?)^\x60{3}$', guide, flags=re.S | re.M)
    assert any(block.strip().splitlines() == commands for block in blocks), 'Documented commands differ from the frozen example'
    with tempfile.TemporaryDirectory(dir=scratch, prefix='charon-example-') as directory:
        proc = subprocess.run(['bash','-e','-o','pipefail','-c','\n'.join(commands)],
                              cwd=directory,capture_output=True,text=True,timeout=50)
        raw = {'command':commands, 'exit':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr}
        if proc.returncode:
            return False, raw
        with zipfile.ZipFile(Path(directory) / 'charon-example.zip') as z:
            assert z.testzip() is None
            manifest = {name:digest for digest,name in
                        (row.split() for row in z.read('SHA256SUMS').decode().splitlines())}
            names = z.namelist()
            assert len(names)==len(set(names)) and set(manifest)==set(names)-{'SHA256SUMS'}
            assert all(sha(z.read(name))==digest for name,digest in manifest.items())
            result = json.loads(z.read('AL-CLOSEOUT-REVIEW.json'))
            assert result['native_cases_rerun']==0
            dispositions={row['turn']:row for row in result['dispositions']}
            for turn in explicit['expected']['stopped_turns']:
                assert 'NOT_RUN' in json.dumps(dispositions[turn])
            raw.update({'archive_sha256':explicit['sha256'],'member_checks':len(manifest),
                        'review_record':'AL-CLOSEOUT-REVIEW.json','needed_source_record':'SOURCE-REVIEW.json',
                        'dispositions':dispositions})
            return (Path(directory) / 'charon-example.zip').is_file(), raw


def walk(root, facts, original_guide, base_methods, baseline, scratch):
    readme=read(root,'README.md')
    comfort=read(root,'docs/USER_COMFORT_MAP.md')
    manifest=json.loads(read(root,'.well-known/mplpb.json'))
    guide_path=root/GUIDE
    direct=guide_path.is_file() and f']({GUIDE})' in readme
    fallback=re.search(r'\[Description and guide\]\(([^)]+/docs/CHARON\.md)\)',comfort)
    guide=read(root,GUIDE) if guide_path.is_file() else original_guide if fallback else ''
    route_source=GUIDE if guide_path.is_file() else fallback.group(1) if fallback else None
    results=[]
    def record(case, ok, detail):
        results.append({'case':case,'status':'PASS' if ok is True else 'MISS' if ok is False else 'NOT_RUN',
                        'observation':detail})

    record('entry', direct and LABEL in readme and LABEL in comfort, {
        'entry':'README.md', 'links_followed':['README.md',GUIDE] if direct else ['README.md','docs/USER_COMFORT_MAP.md',route_source],
        'main_guide_exists':guide_path.is_file(), 'guide_read':route_source})
    explicit=facts['explicit']
    prefer=('Start with the explicit public task' in guide or 'Prefer an explicit PR' in guide)
    record('explicit-assignment', prefer and explicit['pr']!=facts['competing'][1]['pr'],
           {'selected_pr':explicit['pr'] if prefer else None,'report_head':explicit['active_head'],
            'newer_decoy':facts['competing'][1]['pr'],'applied_record':'Al review receipt · 7418732989'})
    open_selection=('leave selection' in guide or 'keep task selection open' in guide)
    record('competing-tracks',open_selection and len(facts['competing'])==2,
           {'tracks':facts['competing'],'selection':None,'authority_owner':'M'})
    record('role-and-owner',all(fragment in guide for fragment in ('| Al |','| Betty |','| Outside |','segment','round','Outside → Al')),
           {'roles':['Al','Betty','Outside'],'decision_owner':'M','guide_read':route_source})
    record('freshness',explicit['active_head']!=explicit['earlier_head'] and 'If they differ' in guide and 'unresolved' in guide,
           {'earlier_report_head':explicit['earlier_head'],'current_review_head':explicit['active_head'],'read_pending_status_at_its_pin':True})
    record('limited-access','lack browsing' in guide and 'specific blocker' in guide and 'approved packet' in guide,
           {'prepared_condition':'required source or authorized write capability unavailable','guide_read':route_source})
    if baseline and not direct:
        record('bounded-use',None,{'reason':'No tested-main Charon guide; #163 proposes a callable outside current main.'})
    else:
        try:
            ok, detail=check_archive(guide,facts,scratch)
        except (AssertionError,OSError,ValueError,subprocess.SubprocessError) as error:
            record('bounded-use',False,{'error':str(error)})
        else:
            record('bounded-use',ok,detail)
    charon=manifest.get('charon',{})
    record('discovery-parity',
           guide_path.is_file() and charon.get('guide')==GUIDE and charon.get('label')==LABEL
           and charon.get('artifact_type')=='static_repository_guide' and charon.get('dispatches_work') is False
           and manifest['methods']==base_methods and manifest['discovery'].get('charon')==GUIDE,
           {'static_metadata':charon,'existing_callable_methods_unchanged':manifest['methods']==base_methods})
    return results


def main():
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--root',type=Path,required=True)
    arg.add_argument('--scratch',type=Path,required=True)
    arg.add_argument('--base-methods',type=Path,required=True)
    arg.add_argument('--proposal-guide',type=Path,required=True)
    arg.add_argument('--revision',required=True)
    arg.add_argument('--baseline',action='store_true')
    args=arg.parse_args()
    facts=json.loads(Path(__file__).with_name('INPUTS.json').read_bytes())
    results=walk(args.root,facts,args.proposal_guide.read_text(),json.loads(args.base_methods.read_bytes()),
                 args.baseline,args.scratch)
    counts={state:sum(result['status']==state for result in results) for state in ('PASS','MISS','NOT_RUN')}
    print(json.dumps({'run':'casting-01','tested_revision':args.revision,'baseline':args.baseline,
                      'counts':counts,'checks':results},indent=2,ensure_ascii=False))
    return 0 if counts['PASS']==len(results) else 1


if __name__=='__main__':
    raise SystemExit(main())
