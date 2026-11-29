"""Check frozen public facts without executing any reader or scorer."""
import gzip
from hashlib import sha256
import json
from pathlib import Path

spec=Path(__file__).resolve().parent
freeze=json.loads((spec/'FREEZE.json').read_bytes())
for name,check in freeze['files'].items():
    assert sha256((spec/name).read_bytes()).hexdigest()==check,name
core=json.loads((spec/'frus-core.json').read_bytes())['sources']
sources=json.loads(gzip.decompress((spec/'religious-pages.json.gz').read_bytes()))['sources']
page_map=json.loads((spec/'frus-source-map.json').read_bytes())
assert len(core)==7 and len(set(page_map['printed_pages']))==17
assert len(sources)==983 and len({p['id'] for p in sources})==983
assert len({(p['edition'],p['scan_leaf']) for p in sources})==983
assert len({p['projected_text_sha256'] for p in sources})==983
assert all(sha256(row['text'].encode()).hexdigest()==row['projected_text_sha256'] for row in sources)
for track,size in (('frus',77),('religious',16)):
    operator=json.loads((spec/f'{track}-operator.json').read_bytes())
    expected=json.loads((spec/f'{track}-expectations.json').read_bytes())
    assert len(operator)==len(expected)==size
    assert {row['id'] for row in operator}==set(expected)
print('Frozen hashes, real scan leaf identities, and both operator counts verified.')
