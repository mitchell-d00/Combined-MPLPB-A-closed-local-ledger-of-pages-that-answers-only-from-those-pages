"""Check the public continuation pins without opening a packet or running a reader."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

here = Path(__file__).resolve().parent
receipt = json.loads((here/'pins.json').read_bytes())
base = receipt['baseline']
subprocess.run(['git','merge-base','--is-ancestor',base,'HEAD'],check=True)
for path, expected in receipt['public_artifacts'].items():
    raw = subprocess.check_output(['git','show',base+':'+path])
    if sha256(raw).hexdigest()!=expected:
        raise ValueError('Artifact pin changed: '+path)
print(json.dumps({'baseline':base,'verified':len(receipt['public_artifacts']),
                  'reader_executions':0,'effect_attempts':0,'evaluator_opened':False}))
