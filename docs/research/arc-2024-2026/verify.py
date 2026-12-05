"""Offline byte/provenance inventory check; no scientific or model rerun."""
from pathlib import Path, PurePosixPath
import base64, hashlib, json, zipfile
from scholar_parser import parse

ROOT=Path(__file__).resolve().parent
def sha(raw):return hashlib.sha256(raw).hexdigest()
def load(name):return json.loads((ROOT/name).read_text())
def main():
    manifest=load('SHA256SUMS.json')
    names={str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()
           and p!=ROOT/'SHA256SUMS.json' and '__pycache__' not in p.parts}
    if names!=set(manifest):raise ValueError('Missing or extra files: '+str(names^set(manifest)))
    for name,want in manifest.items():
        if sha((ROOT/name).read_bytes())!=want:raise ValueError('Changed bytes: '+name)
    sources=load('sources.json');ids={r['id'] for r in sources}
    assert len(ids)==len(sources)
    events=load('timeline.json');assert len({r['id'] for r in events})==len(events)
    for row in events:
        assert set(row['source_ids'])<=ids and row['date_role'] and row['precision']
    for row in load('claims.json'):assert set(row['source_ids'])<=ids
    count=0
    for row in load('source-snapshots.json'):
        assert row['source_id'] in ids
        raw=(ROOT/row['archive']).read_bytes();assert sha(raw)==row['sha256']
        with zipfile.ZipFile(ROOT/row['archive']) as z:
            assert z.testzip() is None
            files={i.filename:i for i in z.infolist() if not i.is_dir()}
            assert len(files)==sum(not i.is_dir() for i in z.infolist()),'Duplicate ZIP path'
            for name in files:
                p=PurePosixPath(name);assert not p.is_absolute() and '..' not in p.parts
            assert {name:sha(z.read(item)) for name,item in files.items()}==row['members']
            count+=len(files)
        raw=(ROOT/row['commit_object']).read_bytes()
        assert hashlib.sha1(b'commit '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==row['commit'], 'Commit proof mismatch: '+row['source_id']+' '+row['commit']
    rows=[]
    for page in load('bibliography/scholar-pages.json'):
        raw=(ROOT/'bibliography'/page['path']).read_bytes()
        assert sha(raw)==page['sha256']
        parsed,encoding=parse(raw);assert encoding==page['encoding'] and len(parsed)==page['rows']
        rows+=parsed
    assert rows==load('bibliography/scholar-entries.json') and len(rows)==193
    assert len({r['scholar_detail_url'] for r in rows})==len(rows)
    inventory=load('acquisitions/public-repository-inventory.json')
    assert inventory['pagination_complete'] and len(inventory['repositories'])==53
    print(json.dumps({'package_files':len(manifest),'source_archive_members':count,
       'source_records':len(sources),'dated_events':len(events),'scholar_entries':len(rows),
       'public_repositories':len(inventory['repositories']),'new_model_trials':0,
       'new_physics_trials':0,'old_results_regraded':0,
       'scope':'Byte identity, parser replay and linked inventory; no scientific validation, priority theorem or universal regression guarantee.'},indent=2))

if __name__=='__main__':main()
