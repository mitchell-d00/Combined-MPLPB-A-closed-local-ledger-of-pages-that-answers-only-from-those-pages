from pathlib import Path
import hashlib
import json
import sys

root = Path(sys.argv[1])
graph_bytes = (root/'compare.json').read_bytes()
g = json.loads(graph_bytes)
assert g['complete'] is True and len(g['sources']) == 2
assert g['assessment']['answer_supported'] is False
assert g['assessment']['source_support_established'] is False
by_path = {p['path']: (root/'input'/p['path']).read_bytes() for p in g['sources']}
for source in g['sources']:
    raw = by_path[source['path']]
    assert 'sha256:'+hashlib.sha256(raw).hexdigest()==source['raw_sha256']
spans = 0
for node in g['nodes']:
    span = node['span']
    if 'text' in span:
        raw = by_path[span['path']]
        assert raw[span['byte_start']:span['byte_end']].decode('utf-8') == span['text']
        spans += 1
assert spans > 0
assert json.loads((root/'verified.stdout').read_bytes())['status']=='source_fidelity_replayed'
assert json.loads((root/'contrast.stderr').read_bytes())['status']=='refused'
assert 'Source state' in json.loads((root/'contrast.stderr').read_bytes())['error']
assert (root/'contrast.exit').read_text().strip()=='2'
assert (root/'changed/dispatch.md').read_bytes()!=by_path['dispatch.md']
assert (root/'changed/receipt.txt').read_bytes()==by_path['receipt.txt']
assert hashlib.sha256(graph_bytes).hexdigest()==(root/'final-sha.stdout').read_text().split()[0]
print(json.dumps({'verified_sources':len(by_path),'verified_spans':spans,'edges':len(g['edges']),
    'comparison_proposals':sum(e.get('comparison_only',False) for e in g['edges']),
    'graph_sha256':g['graph_sha256'],'contrast':'refused'},indent=2))
