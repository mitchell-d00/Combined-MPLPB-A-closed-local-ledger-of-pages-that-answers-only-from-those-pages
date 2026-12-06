from pathlib import Path
import hashlib
import json
import sys

r=Path(sys.argv[1])
def read(name):
    return json.loads((r/f'{name}.stdout').read_bytes())
positive=read('positive')
assert positive['base']=='97231bec37df2d40beaece2489015214c94009a7'
assert positive['head']=='6f2e493d3c04e60617f86d8f2e1e300251b3e606'
chunk, = positive['chunks']
relationship, = chunk['relationships']
assert (chunk['component'],relationship['kind'],relationship['to'])==('argus-pr-watch','depends_on','gremlin')
evidence, = relationship['evidence']
assert evidence['status']=='matches' and evidence['basis']=='source'
assert evidence['sha256']==evidence['head_sha256']==hashlib.sha256((r/'original.stdout').read_bytes()).hexdigest()
for name in ('stale','unavailable'):
    subject, = read(name)['chunks']
    edge, = subject['relationships']
    witness, = edge['evidence']
    assert (subject['component'],edge['to'],edge['status'],witness['status'])==('timer','schedule',name,name)
    if name=='stale':
        assert witness['head_sha256']==hashlib.sha256((r/'fixture-changed.txt').read_bytes()).hexdigest()
        assert witness['head_sha256']!=witness['sha256']
    else:
        assert witness['head_sha256'] is None
assert not (r/'fixture-status.stdout').read_bytes()
print(json.dumps({'source_relationship':['argus-pr-watch','depends_on','gremlin'],
                  'exact_head_witness':evidence,'fixture_contrast':['stale','unavailable']},indent=2))
