"""Verify continuation pins without opening a key or executing the reader."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

here=Path(__file__).resolve().parent
frozen=json.loads((here/'FREEZE.json').read_bytes())
subprocess.run(['git','merge-base','--is-ancestor',frozen['baseline'],'HEAD'],check=True)
for name,digest in frozen['public_hashes'].items():
    assert sha256((here/name).read_bytes()).hexdigest()==digest, name
print('Verified frozen public inputs and baseline ancestry. No reader or evaluator opened.')
