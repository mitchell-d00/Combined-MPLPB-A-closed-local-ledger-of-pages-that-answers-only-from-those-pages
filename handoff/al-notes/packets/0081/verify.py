"""Verify the extracted batch assignment; executes no member."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
m=json.loads((p/'SHA256SUMS.json').read_text())
assert {f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file() and f.name!='SHA256SUMS.json'}==set(m)
for name,digest in m.items():assert hashlib.sha256((p/name).read_bytes()).hexdigest()==digest,name
members=json.loads((p/'MEMBERS.json').read_text())['members']
assert len(members)==10 and [x['position'] for x in members]==list(range(1,11))
assert len({x['task_id'] for x in members})==10
assert all(x['status']=='NOT_RUN' and x['first_result'] is None for x in members)
print(f'Verified {len(m)} assignment member hashes and ten unstarted sequential tasks; no member executed.')
