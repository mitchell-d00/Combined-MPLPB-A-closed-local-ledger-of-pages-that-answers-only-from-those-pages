"""Exercise exactly the committed ten codec controls and retain first bytes."""
from base64 import b64decode, b64encode
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'21-host-route-storage-baseline'))
from storage import budget, capacity


def snapshot(root):
    return {p.name:b64encode(p.read_bytes()).decode() for p in sorted(root.iterdir()) if p.is_file()}


packet = json.loads((here/'packet.json').read_bytes())
root = Path(os.environ['TMPDIR']).resolve(strict=True)
assert capacity(root)['device']==packet['device']
results = []
with TemporaryDirectory(prefix='0075-codec-first-',dir=root) as directory:
    temp=Path(directory)
    for case in packet['cases']:
        scope=temp/case['id'];scope.mkdir()
        if case['domain']=='native':
            (scope/'terminal-event.json').write_bytes(b64decode(case['envelope'],validate=True))
            (scope/'contract.json').write_bytes(b64decode(case['contract'],validate=True))
        before=snapshot(scope)
        command=[sys.executable,'-B',str(here/'probe.py'),str(scope),str(packet['device'])]
        stdin=json.dumps(case,separators=(',',':')).encode()
        try:
            run=subprocess.run(command,input=stdin,capture_output=True,timeout=packet['timeout'],env=dict(os.environ))
            exit,stdout,stderr,timeout=run.returncode,run.stdout,run.stderr,False
        except subprocess.TimeoutExpired as error:
            exit,stdout,stderr,timeout=None,error.stdout or b'',error.stderr or b'',True
        results.append({'id':case['id'],'command':command,'stdin':stdin.decode(),'exit':exit,'timeout':timeout,'stdout':stdout.decode(),
                        'stderr':stderr.decode(),'before':before,'after':snapshot(scope),
                        'unexpected_entries':sorted(p.name for p in scope.iterdir() if not p.is_file()),'allocated_bytes':budget(temp)})
with Path(sys.argv[1]).open('x') as output:
    json.dump({'runner_pid':os.getpid(),'cases':results},output,indent=2); output.write('\n')
