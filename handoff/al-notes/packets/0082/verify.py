"""Verify extracted Casting batch 02 assignment; execute no checkpoint."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent;m=json.loads((p/'SHA256SUMS.json').read_text())
assert {f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file() and f.name!='SHA256SUMS.json'}==set(m)
for n,d in m.items():assert hashlib.sha256((p/n).read_bytes()).hexdigest()==d,n
v=json.loads((p/'MEMBERS.json').read_text());rows=v['members']
assert len(rows)==10 and [r['position'] for r in rows]==list(range(1,11))
assert len({r['task_id'] for r in rows})==10 and all(r['status']=='NOT_RUN' and r['first_result'] is None for r in rows)
assert sum(r['unit_kind']=='remaining cast card' for r in rows)==7
assert sum(r['unit_kind'].startswith('additional shipped') for r in rows)==2
assert sum(r['unit_kind'].startswith('cross-cast seam') for r in rows)==1
print(f'Verified {len(m)} payload hashes and ten unstarted tasks: 7 cards + 2 shipped functions/methods + 1 seam. No task executed.')
