import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import sys

class Links(HTMLParser):
    def __init__(self, document):
        super().__init__()
        self.hrefs = []
        self.feed(document)
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and 'href' in attrs:
            self.hrefs.append(attrs['href'])

root = Path(sys.argv[1])
def load(name):
    return json.loads((root/f'{name}.body').read_bytes())
def text(name, suffix='body'):
    return (root/f'{name}.{suffix}').read_text()
catalog = load('catalog')
project_document = load('project')
project = project_document['project']
entry, = [p for p in catalog['projects'] if p['slug']=='shamash']
homepage = root/'root.html'
if not homepage.exists():
    homepage = root/'root.body'
assert '/projects/shamash/' in Links(homepage.read_text()).hrefs
assert entry['functional_name']==project['functional_name'] and 'Read the Ledger' in entry['functional_name']
assert entry['links'][0]==project['links'][0] and project['links'][0]['url'] in Links(text('shamash')).hrefs
assert '/blob/main/docs/MPLPB.md' in project['links'][0]['url']
assert 'shipped modular' in text('guide').lower() and 'Python and pip' in text('prerequisites') and 'venv' in text('quickstart')
assert 'released-verification/verification.json' in text('original')
assert isinstance(load('original-receipt'),dict) and load('original-receipt')
assert load('released-contract')['runtime']['remote_http_query'] is False
assert 'public project record' in project_document['capability_scope']
dated = load('dated')
assert dated['written_at']=='2026-12-04T19:54:33Z' and 'pending' in dated['publication_state']
assert '74 project pages' in dated['validation'][0]
for key in ('root','catalog','shamash','project','guide','prerequisites','quickstart','original','released-contract','dated','original-receipt'):
    assert text(key,'stdout').splitlines()[0]=='200', key
print(json.dumps({'catalog_as_of':catalog['as_of'],'catalog_project_count':len(catalog['projects']),
   'dated_note_utc':dated['written_at'],'dated_note_build_count':74,'project':entry['dual_label'],
   'remote_http_query':False,'guide_url_uses_moving_main':True,
   'trace_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in root.iterdir() if p.suffix=='.body' or p==homepage}},indent=2))
