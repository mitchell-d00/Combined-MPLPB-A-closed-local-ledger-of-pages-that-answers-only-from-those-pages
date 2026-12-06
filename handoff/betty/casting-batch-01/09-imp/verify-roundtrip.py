import hashlib
import json
from pathlib import Path
import sys

p=Path(sys.argv[1])
def read(name):
    return json.loads((p/name).read_bytes())
data=read('fixture-feed.json')
first=read('open.json')
row,=data['events']
assert row['sequence']==1 and row['previous_sha256']=='0'*64
assert {k:row[k] for k in first}==first
meta={key:value for key,value in row.items() if key!='sha256'}
expected=hashlib.sha256(json.dumps(meta,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
assert row['sha256']==expected
assert read('duplicate.stdout')=={'changed':False,'events':1}
assert 'first receipt cannot be overwritten' in (p/'altered.stderr').read_text()
assert 'Held or blind content' in (p/'held.stderr').read_text()
assert (p/'first-feed.json').read_bytes()==(p/'fixture-feed.json').read_bytes()
print(json.dumps({'sequence':row['sequence'],'first_receipt_sha256':expected,
                  'duplicate_unchanged':True,'altered_rejected':True,'held_rejected':True},indent=2))
