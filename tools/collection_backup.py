"""Portable one-collection snapshots. Hash consistency is not sender authentication."""
import base64
import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path
from tools import chat_logic as C
from mplpb_combined import ledger as L

SCHEMA = 'mplpb-source-collection-backup-v1'
LIMITS = dict(json_bytes=24_000_000, decoded_bytes=16_000_000, file_bytes=8_000_000, files=2048, path_characters=240)
EXCLUDED = ['global saved chats/session notes', 'credentials', 'specialist work databases', 'other collections', 'browser profiles', 'bundled corpora']
NOTICE = 'One source collection only; global chats and workspaces are excluded. Checksums detect inconsistency, not authorship or truth. Quiescent single-operation snapshot; no power-loss or external-writer guarantee.'
HEX = r'[0-9a-f]{64}'
KEY = r'mind-[0-9a-f]{32}'


def digest(raw): return hashlib.sha256(raw).hexdigest()


def exact(value, keys, label):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError('Invalid ' + label + ' fields')


def safe_path(value):
    if not isinstance(value, str) or not 1 <= len(value) <= LIMITS['path_characters'] or not re.fullmatch(r'[A-Za-z0-9_./-]+', value):
        raise ValueError('Unsafe backup path')
    if any(p in ('', '.', '..') for p in value.split('/')):
        raise ValueError('Unsafe backup path')
    # Source text and archived renderer are data: never loaded as Python code.
    page = r'(?:[A-Za-z0-9_-]+\.html|_log/ledger\.jsonl)'
    snapshot = r'(?:manifest\.json|response\.json|observation\.json|source/(?:renderer\.py|wiki-[0-9]+\.wiki)|corpus/' + page + ')'
    allowed = (r'pages/' + page + r'|captures/[0-9a-f]{32}/(?:manifest\.json|source\.bin)|crawl\.json|'
               r'topics/(?:head\.json|blocked\.json|(?:captures|archives)/[0-9TZ]+/' + snapshot + r'|bundles/[0-9TZ]+/(?:manifest\.json|corpus/' + page + '))')
    if not re.fullmatch(allowed, value):
        raise ValueError('Unsupported stored collection member: ' + value)
    return value


def entry_check(key, entry):
    if not isinstance(key, str) or not re.fullmatch(KEY, key): raise ValueError('Invalid collection identifier')
    if not isinstance(entry, dict) or set(entry) - {'name','created_at','captures','records','crawl_sha256'}:
        raise ValueError('Unsupported collection index entry')
    if not isinstance(entry.get('name'), str) or not 1 <= len(entry['name'].strip()) <= 80 or not isinstance(entry.get('created_at'), str):
        raise ValueError('Invalid collection metadata')
    captures = entry.get('captures', [])
    if not isinstance(captures, list): raise ValueError('Invalid capture inventory')
    ids = set()
    for c in captures:
        exact(c, ['id','manifest_sha256'], 'capture')
        if not isinstance(c['id'], str) or not re.fullmatch(r'[0-9a-f]{32}', c['id']) or c['id'] in ids or not isinstance(c['manifest_sha256'], str) or not re.fullmatch(HEX, c['manifest_sha256']): raise ValueError('Invalid capture pin')
        ids.add(c['id'])
    records = entry.get('records', [])
    if not isinstance(records, list) or any(not isinstance(r, (list,tuple)) or len(r)!=2 or not isinstance(r[0],str) or not isinstance(r[1],str) or not re.fullmatch(HEX,r[1]) for r in records): raise ValueError('Invalid record inventory')
    if 'crawl_sha256' in entry and (not isinstance(entry['crawl_sha256'], str) or not re.fullmatch(HEX,entry['crawl_sha256'])): raise ValueError('Invalid crawl pin')


def decode(backup):
    exact(backup, ['schema','content','sha256'], 'backup')
    if backup['schema'] != SCHEMA: raise ValueError('Unsupported collection backup schema')
    if len(json.dumps(backup, ensure_ascii=False).encode()) > LIMITS['json_bytes']: raise ValueError('Backup JSON size limit exceeded')
    content = backup['content']; exact(content, ['collection_id','entry','files'], 'backup content')
    if C.digest(content) != backup['sha256']: raise ValueError('Backup content checksum differs')
    entry_check(content['collection_id'], content['entry'])
    rows = content['files']
    if not isinstance(rows, list) or len(rows)>LIMITS['files']: raise ValueError('Backup member count limit exceeded')
    files = {}; total = 0
    for row in rows:
        exact(row, ['path','bytes','sha256','base64'], 'backup member')
        name = safe_path(row['path'])
        if name in files: raise ValueError('Duplicate backup member')
        n = row['bytes']
        if type(n) is not int or not 0 <= n <= LIMITS['file_bytes']: raise ValueError('Backup per-file size limit exceeded')
        total += n
        if total > LIMITS['decoded_bytes']: raise ValueError('Backup decoded-byte limit exceeded')
        encoded = row['base64']
        if not isinstance(encoded,str) or len(encoded) != 4*((n+2)//3): raise ValueError('Invalid base64 length')
        try: raw = base64.b64decode(encoded, validate=True)
        except (ValueError, UnicodeError) as exc: raise ValueError('Invalid base64 member') from exc
        if len(raw)!=n or digest(raw)!=row['sha256']: raise ValueError('Backup member checksum differs')
        files[name]=raw
    return content['collection_id'], content['entry'], files


def collect(base):
    files={}
    for p in sorted(base.rglob('*')):
        name=p.relative_to(base).as_posix()
        if p.is_symlink(): raise ValueError('Symlinks are not portable collection data')
        if name=='combined' or name.startswith('combined/'): continue
        if p.is_dir(): continue
        if not p.is_file(): raise ValueError('Unsupported collection filesystem member')
        safe_path(name)
        if len(files)>=LIMITS['files'] or p.stat().st_size>LIMITS['file_bytes']: raise ValueError('Backup resource limit exceeded')
        files[name]=p.read_bytes()
        if sum(map(len,files.values()))>LIMITS['decoded_bytes']: raise ValueError('Backup decoded-byte limit exceeded')
    return files


def validate_store(store, key, entry, files):
    """Only a staged, bounded tree is read; imported references cannot leave it."""
    from tools import wiki_live_eval as W
    base=store.base/key
    capture_names={p.split('/')[1] for p in files if p.startswith('captures/')}
    if capture_names != {c['id'] for c in entry.get('captures', [])}: raise ValueError('Capture inventory differs')
    for c in entry.get('captures', []):
        if set(p for p in files if p.startswith('captures/'+c['id']+'/')) != {'captures/'+c['id']+'/manifest.json','captures/'+c['id']+'/source.bin'}: raise ValueError('Missing capture member')
        manifest=json.loads(files['captures/'+c['id']+'/manifest.json'])
        if manifest.get('authorship')!='unknown': raise ValueError('Capture cannot grant authorship')
    if ('crawl.json' in files) != ('crawl_sha256' in entry): raise ValueError('Crawl inventory differs')
    if 'crawl.json' in files:
        crawl=json.loads(files['crawl.json'])
        exact(crawl,['content','sha256'],'crawl')
        if C.digest(crawl['content'])!=crawl['sha256']: raise ValueError('Crawl record checksum differs')
    def native(root):
        ledger=L.Ledger(root)
        if any(not r.intact for r in ledger.records) or L.verify_log(ledger): raise ValueError('Native page seal or revision log invalid')
        if {p.name for p in root.glob('*.html')} != {r.path for r in ledger.records}: raise ValueError('Native page inventory differs')
        for r in ledger.records:
            if r.origin!='machine' or r.fields.get('owner')!='unknown' or r.fields.get('source-authorship')!='unknown' or r.fields.get('external')!='no': raise ValueError('Captured source provenance/delivery restrictions differ')
        return ledger
    native(base/'pages')
    # Validate ALL retained topic observations/bundles, not only the active view.
    topics=base/'topics'
    def reference(value, suffix=None):
        if not isinstance(value,str): raise ValueError('Invalid topic reference')
        safe_path('topics/'+value+(suffix or ''))
        target=topics/value
        if not target.exists(): raise ValueError('Missing topic reference')
        return target
    observed_manifests = {}
    histories = []
    for group in ('captures','archives'):
        for folder in sorted((topics/group).glob('*')):
            mp=folder/'manifest.json'
            if not mp.exists():
                if group!='archives' or {p.name for p in folder.iterdir()}!={'response.json','observation.json'}: raise ValueError('Incomplete topic observation')
                json.loads((folder/'response.json').read_bytes()); json.loads((folder/'observation.json').read_bytes()); continue
            manifest=json.loads(mp.read_bytes())
            expected={'manifest.json','response.json','source/renderer.py','corpus/_log/ledger.jsonl'} | {p['wikitext_path'] for p in manifest.get('pages',[])} | {'corpus/'+p['path'] for p in manifest.get('pages',[])}
            if {p.relative_to(folder).as_posix() for p in folder.rglob('*') if p.is_file()} != expected: raise ValueError('Topic snapshot member inventory differs')
            observed_manifests[digest(mp.read_bytes())] = manifest
            if manifest.get('history'): histories.append(manifest['history'])
            errors=W.stored_errors(folder,manifest)
            if errors: raise ValueError('Topic capture invalid: '+'; '.join(errors))
            native(folder/'corpus')
    for history in histories:
        previous=observed_manifests.get(history.get('previous_manifest_sha256'))
        if not previous or previous['response_sha256']!=history.get('previous_response_sha256'): raise ValueError('Missing topic capture lineage')
    for folder in sorted((topics/'bundles').glob('*')):
        bundle=json.loads((folder/'manifest.json').read_bytes()); native(folder/'corpus')
        if {p.name for p in (folder/'corpus').glob('*.html')} != {r['path'] for r in bundle['sources']}: raise ValueError('Topic bundle inventory differs')
        for row in bundle['sources']:
            captured=reference(row['capture'], '/manifest.json')
            if digest((captured/'manifest.json').read_bytes())!=row['capture_manifest_sha256']: raise ValueError('Topic bundle capture pin differs')
            safe_path('topics/bundles/'+folder.name+'/corpus/'+row['path'])
            if digest((folder/'corpus'/row['path']).read_bytes())!=row['served_page_sha256']: raise ValueError('Topic bundle page pin differs')
        previous=bundle.get('previous')
        if previous:
            prior=reference(previous['bundle'],'/manifest.json')
            if digest((prior/'manifest.json').read_bytes())!=previous['manifest_sha256']: raise ValueError('Topic bundle lineage differs')
    if (topics/'head.json').exists():
        head=json.loads((topics/'head.json').read_bytes()); reference(head['bundle'],'/manifest.json')
    elif any(p.startswith('topics/') for p in files): raise ValueError('Topic data without a head is unsupported')
    store.root(key)  # Existing native manual inventory/capture and active topic checks, derived view only.


def staged(parent, key, entry, files):
    from tools.exploration_store import ExplorationStore
    store=ExplorationStore(parent)
    base=store.base/key; (base/'pages').mkdir(parents=True)
    for name,raw in files.items():
        p=base/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(raw)
    store.save({key:entry})
    validate_store(store,key,entry,files)
    return base


def export_collection(store, key):
    entries=store.entries()
    if key not in entries: raise ValueError('Select one saved source collection; bundled corpora are excluded')
    entry=entries[key]; entry_check(key,entry)
    files=collect(store.base/key)
    # Validation does not repair or rebuild the original collection.
    with tempfile.TemporaryDirectory(prefix='mplpb-backup-') as tmp: staged(Path(tmp),key,entry,files)
    if files!=collect(store.base/key) or entry!=store.entries().get(key): raise ValueError('Collection changed during snapshot; no backup issued')
    content={'collection_id':key,'entry':entry,'files':[{'path':n,'bytes':len(raw),'sha256':digest(raw),'base64':base64.b64encode(raw).decode()} for n,raw in files.items()]}
    backup={'schema':SCHEMA,'content':content,'sha256':C.digest(content)}
    decode(backup)
    return backup


def restore_collection(store, backup):
    key,entry,files=decode(backup)
    entries=store.entries()
    if len(entries)>=32: raise ValueError('32 collection limit; no collection overwritten')
    if key in entries or (store.base/key).exists() or any(e['name']==entry['name'] for e in entries.values()): raise ValueError('Collection ID or name collision; existing collection retained')
    store.base.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.restore-',dir=store.base) as tmp:
        stage=staged(Path(tmp),key,entry,files)
        target=store.base/key
        target.mkdir()  # Exclusive reservation: never replace another directory.
        try:
            for item in stage.iterdir(): shutil.move(str(item),str(target/item.name))
            store.save({**entries,key:entry})  # Atomic registry replacement is the activation point.
        except Exception:
            shutil.rmtree(target)
            raise
    return {'corpus':key,'name':entry['name'],'members':len(files),'sha256':backup['sha256'],'excluded':EXCLUDED,'notice':NOTICE}
