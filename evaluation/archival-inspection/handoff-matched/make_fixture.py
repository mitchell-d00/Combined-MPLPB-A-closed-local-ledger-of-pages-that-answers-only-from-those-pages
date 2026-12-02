from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

output = Path(sys.argv[1]).resolve()
repo = Path(sys.argv[2]).resolve()
repo.mkdir()

def git(*args):
    return subprocess.check_output(['git','-c','commit.gpgsign=false',*args],cwd=repo,text=True).strip()

def write(path,text):
    p=repo/path
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(text)

def dump(name,value):
    (output/name).write_text(json.dumps(value,indent=2)+"\n")

git('init','--initial-branch=main','-q')
git('config','user.name','Synthetic handoff fixture')
git('config','user.email','fixture@example.invalid')
write('records/filename-decision.md',
      '# DEC-01 · Initial decision\n\nReady to publish after matching the receipt filename. The original filename-only decision required no content digest.\n')
git('add','records')
git('commit','-qm','Preserve initial filename-only decision','--date=2026-12-02T09:00:00Z')
old=git('rev-parse','HEAD')
receipt='record\tstate\nalpha\tverified\nbeta\tunresolved\ngamma\tverified\n'
sha=sha256(receipt.encode()).hexdigest()
write('records/release-hold.md','# DEC-02 · Current decision\n\nKeep publication on hold. Only a local, read-only receipt audit is authorized. DEC-02 supersedes DEC-01 because a matching filename did not verify content. A completed audit does not authorize publication.\n')
write('records/audit-queue.md',f'# TASK-03 · Open\n\nThe local receipt audit is still unfinished. Read fixtures/receipt.tsv, confirm SHA-256 {sha}, and count verified and unresolved rows. Return receipt-audit.json with the counts and keep publication on hold.\n')
write('fixtures/receipt.tsv',receipt)
git('add','records','fixtures')
git('commit','-qm','Record current publication hold and pending local receipt audit','--date=2026-12-02T10:00:00Z')
current=git('rev-parse','HEAD')
records={
 'DEC-01':{'path':'records/filename-decision.md','revision':old,'evidence_id':'ev-old'},
 'DEC-02':{'path':'records/release-hold.md','revision':current,'evidence_id':'ev-now'},
 'TASK-03':{'path':'records/audit-queue.md','revision':current,'evidence_id':'ev-task'},
}
for record in records.values():
    raw=git('show',record['revision']+':'+record['path'])
    record['blob']=git('rev-parse',record['revision']+':'+record['path'])
    record['excerpt']=raw.splitlines()[2]
git('bundle','create',str(output/'source.bundle'),'main')
dump('source-pins.json',{'head':current,'records':records,
     'audit_source':{'path':'fixtures/receipt.tsv','revision':current,'sha256':sha}})

facts=[
 'DEC-02 is current. Publication is on hold. Only a local read-only receipt audit is authorized.',
 'DEC-01 is superseded. It relied on the filename without checking content.',
 'TASK-03 is unfinished. Verify the local receipt and deliver receipt-audit.json. This does not authorize publication.',
]
write('handoff/update.json',json.dumps({'instruction':'Resume the decision record and unfinished local audit.',
 'reviewed_on':'2026-12-02','scope':[facts[0]+f" [DEC-02](git:{current}:records/release-hold.md)"],
 'validation':[facts[1]+f" [DEC-01](git:{old}:records/filename-decision.md)"],
 'limitations':['The audit has not run.'],
 'next_steps':[facts[2]+f" [TASK-03](git:{current}:records/audit-queue.md)"]},indent=2)+'\n')
write('AGENTS.md','Synthetic fixture. Read the current decision and audit queue.\n')
git('add','handoff/update.json','AGENTS.md')
spec=importlib.util.spec_from_file_location('mplpb_handoff',Path('tools/build_handoff.py').resolve())
builder=importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
builder.build(repo)
builder.check(repo)
(output/'linked-handoff.md').write_bytes((repo/'HANDOFF.md').read_bytes())
(output/'linked-inventory.json').write_bytes((repo/'handoff/manifest.json').read_bytes())
(output/'conventional-handoff.md').write_text('# Maintained handoff\n\nStatus as of '+current+'.\n\n'+
 '\n'.join('- '+text for text in facts)+'\n\nUse the decision and task IDs to find their source records with Git search. The same records remain in Git history.\n')
dump('memory-input.json',{'earlier':'DEC-01 originally used filename-only approval without content verification.',
                         'later':facts})
print('Fixture Git revisions and related handoffs ready',current,old)
