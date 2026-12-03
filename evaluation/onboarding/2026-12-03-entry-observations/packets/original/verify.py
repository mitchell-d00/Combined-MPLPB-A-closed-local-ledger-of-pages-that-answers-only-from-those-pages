"""Check packet integrity only. No model, host, network or semantic scoring."""
from pathlib import Path
import hashlib,json,sys

root=Path(__file__).resolve().parent
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    manifest=json.loads((root/'manifest.json').read_text())
    expected=manifest['files']
    actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and p.name not in {'manifest.json','SHA256SUMS'} and '__pycache__' not in p.parts}
    assert actual==set(expected), 'Missing or extra payload files'
    for name,m in expected.items():
        p=Path(name)
        assert not p.is_absolute() and '..' not in p.parts
        target=root/p
        assert target.stat().st_size==m['bytes'],name
        assert digest(target)==m['sha256'],name
    images=json.loads((root/'images.json').read_text())
    assert len(images)==30
    assert len({x['id'] for x in images})==len(images)
    pins=json.loads((root/'pins.json').read_text())
    for x in images:
        assert digest(root/x['file'])==x['sha256'],x['id']
        assert all(p in pins for p in x['pins']),x['id']
    assert (root/'google-repeat/prompt.txt').read_text().strip()=='be betty https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages'
    future=json.loads((root/'google-repeat/result-template.json').read_text())
    assert future['status']=='NOT_RUN' and future['result'] is None
    print(json.dumps({'status':'PASS','payload_files':len(expected),'original_images':len(images),'scope':'Packaging hashes and references only; no semantic score, model call, host execution or score replay.'},indent=2))

if __name__=='__main__': main()
