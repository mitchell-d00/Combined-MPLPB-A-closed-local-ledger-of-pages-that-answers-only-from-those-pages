"""Read saved browser evidence separately from the export/restore implementation."""
import base64
import hashlib
import html
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
browser=root/'browser'
b=json.loads((browser/'downloaded-backup.json').read_bytes())
canonical=json.dumps(b['content'],sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
assert hashlib.sha256(canonical).hexdigest()==b['sha256']
raw={}
for row in b['content']['files']:
    assert row['path'] not in raw
    payload=base64.b64decode(row['base64'],validate=True)
    assert len(payload)==row['bytes'] and hashlib.sha256(payload).hexdigest()==row['sha256']
    raw[row['path']]=payload
source=json.loads((browser/'source.json').read_bytes())
assert source['backup']==b
for name in ('restored.json','reopened.json'):
    result=json.loads((browser/name).read_bytes())
    assert result['backup']['ok'] and result['backup']['data']==b
    assert result['query']['ok'] and result['query']['data']['reader']['kind']=='return'
    claims=result['query']['data']['reader']['answer_contract']['claims']
    assert claims==source['query']['reader']['answer_contract']['claims']
    for claim in claims:
        for cite in claim['citations']:
            original=raw['pages/'+cite['path']].decode()
            assert cite['quote'] in html.unescape(original)
            assert cite['hash'] in original and cite['source_id'] in original
    assert result['absent']['data']['reader']['kind']=='not_in_corpus'
    assert result['external']['data']['reader']['kind']=='not_in_corpus'
assert source['ordinary']['reader']['kind']=='not_in_corpus'
report=json.loads((browser/'browser-report.json').read_bytes())
assert report['passed']
assert not [r for r in report['network'] if r['url'].startswith(('http:','https:')) and not r['url'].startswith('http://127.0.0.1:8767/')]
assert len(b['content']['entry']['records'])==3 and len(b['content']['entry']['captures'])==3
print(json.dumps({'verified':True,'members':len(raw),'records':3,'captures':3,'original_bytes_equal_after_restore_and_reopen':True,'exact_citations_preserved':True,'ordinary_color_question_still_unsupported':True,'no_external_network_observed':True,'scope':'Saved synthetic receipts; no independent user or truth certification'},indent=2))
