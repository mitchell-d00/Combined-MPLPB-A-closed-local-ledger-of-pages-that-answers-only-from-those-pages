import hashlib
import json
from pathlib import Path
import sys

r=Path(sys.argv[1])
guide=Path('docs/JANUS.md').read_text()
comfort=Path('docs/USER_COMFORT_MAP.md').read_text().split('### Janus',1)[1].split('### Argus',1)[0]
manifest=json.loads(Path('.well-known/mplpb.json').read_bytes())
assert '(JANUS.md)' in comfort and manifest['discovery']['janus']=='docs/JANUS.md'
assert manifest['janus']['dispatches_work'] is False
assert 'Disposition | Proposed' in guide and 'Betty, after the user authorizes' in guide
assert 'Revisit when' in guide and 'pinned public collection' in guide
for name in ['original','note']:
    status, url=(r/f'{name}.stdout').read_text().splitlines()
    assert status=='200'
    assert url.replace('raw.githubusercontent.com','github.com').split('/')[-1] in guide
original=(r/'original.body').read_bytes()
assert hashlib.sha256(original).hexdigest()=='f8b05e028f15eb63d192507365ef006e56397c610130bea1e4ceac65f59fe25a'
assert b'prototype does not qualify for promotion' in original
result={'local_guide':'docs/JANUS.md','historical_evidence_sha256':hashlib.sha256(original).hexdigest(),
        'historical_disposition':'prototype did not qualify for promotion','alternative':'proposed',
        'owner':'Betty following separate authorization','dispatches_work':False}
print(json.dumps(result,indent=2))
