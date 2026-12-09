"""Verify a desktop archive and exercise its extracted local host without a browser."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile


def check(archive):
    with tempfile.TemporaryDirectory(prefix='mplpb-desktop-check-') as folder:
        with zipfile.ZipFile(archive) as z:
            if z.testzip() is not None:
                raise ValueError('Desktop CRC failure')
            entries = z.namelist()
            if len(entries) != len(set(entries)) or any(Path(n).is_absolute() or '..' in Path(n).parts or not n.startswith('mplpb-desktop/') for n in entries):
                raise ValueError('Invalid desktop inventory')
            manifest = json.loads(z.read('mplpb-desktop/DESKTOP-MANIFEST.json'))
            expected = {'mplpb-desktop/' + n for n in manifest['files']} | {'mplpb-desktop/DESKTOP-MANIFEST.json', 'mplpb-desktop/READ_ME.txt'}
            if set(entries) != expected:
                raise ValueError('Desktop inventory differs from manifest')
            for name, row in manifest['files'].items():
                data = z.read('mplpb-desktop/' + name)
                if hashlib.sha256(data).hexdigest() != row['sha256'] or len(data) != row['bytes']:
                    raise ValueError('Desktop source checksum mismatch: ' + name)
            if any(n.startswith(('evaluation/', 'handoff/', 'local/')) for n in manifest['files']):
                raise ValueError('Research/history or local state entered desktop package')
            z.extractall(folder)
        root = Path(folder) / 'mplpb-desktop'
        script = '''import json,tempfile,threading,urllib.request
from pathlib import Path
from http.server import ThreadingHTTPServer
from tools.ledger_ui import App,handler
from tools import reference_resources
with tempfile.TemporaryDirectory() as d:
 app=App(topic_base=Path(d)/'topics')
 from tools.system_review import protocol
 assert [p['id'] for p in protocol()['required_paths']]==['nabu','shamash','enki','nisaba']
 server=ThreadingHTTPServer(('127.0.0.1',0),handler(app))
 thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
 try:
  base='http://127.0.0.1:'+str(server.server_port)
  assert b'<html' in urllib.request.urlopen(base).read().lower()
  request=urllib.request.Request(base+'/api/query',data=json.dumps({'corpus':'logic','question':'What is Dungeons and Dragons?','profile':'internal'}).encode(),headers={'Content-Type':'application/json'})
  result=json.load(urllib.request.urlopen(request))
  assert result['reader']['answer_supported'],result
  request=urllib.request.Request(base+'/api/query',data=json.dumps({'corpus':'logic','question':'Who owns the moon?','profile':'internal'}).encode(),headers={'Content-Type':'application/json'})
  refused=json.load(urllib.request.urlopen(request))
  assert not refused['reader']['answer_supported'],refused
  assert reference_resources.encyclopedia_root().is_dir()
 finally:server.shutdown();server.server_close();thread.join()
print(json.dumps({'html':True,'native_supported_answer':True,'missing_fact_refused':True,'nabu_first':True,'reference_assets':True}))
'''
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); env.pop('PYTHONPATH', None)
        p = subprocess.run([sys.executable, '-B', '-c', script], cwd=root, env=env, text=True, capture_output=True, timeout=90)
        if p.returncode:
            raise RuntimeError('Extracted desktop qualification failed:\n' + p.stdout + p.stderr)
        return {'source_commit': manifest['commit'], 'python': sys.version, 'archive_sha256': hashlib.sha256(Path(archive).read_bytes()).hexdigest(),
                'verified_source_members': len(manifest['files']), 'host_checks': json.loads(p.stdout),
                'limit': 'Native extracted host/HTTP checks; no graphical browser or independent-user trial.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    print(json.dumps(check(args.archive), indent=2))
