"""Verify pinned public study files and ancestry without loading a reader or key."""
import hashlib
import json
from pathlib import Path
import subprocess

here = Path(__file__).resolve().parent
freeze = json.loads((here / 'FREEZE.json').read_bytes())
subprocess.run(['git', 'merge-base', '--is-ancestor', freeze['baseline'], 'HEAD'], check=True)
for name, sha in freeze['public_files'].items():
    assert hashlib.sha256((here / name).read_bytes()).hexdigest() == sha, name
for name, sha in freeze['preservation_files'].items():
    value = subprocess.check_output(['git', 'show', f"{freeze['baseline']}:{name}"])
    assert hashlib.sha256(value).hexdigest() == sha, name
print('Wampus adjunct freeze verified. Public files and reference receipts match their pins.')
