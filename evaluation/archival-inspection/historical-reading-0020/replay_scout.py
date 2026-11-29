"""Replay the unmodified Scout operations with a separately frozen engine pin."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

release, output = map(Path, sys.argv[1:])
freeze = json.loads(Path(__file__).with_name('FREEZE.json').read_bytes())
bundle = release / 'evaluation/d12/scout'
upstream = bundle / 'run.py'
source = upstream.read_bytes()
assert hashlib.sha256(source).hexdigest() == freeze['scout']['run.py']
assert subprocess.check_output(['git','rev-parse','HEAD'], text=True).strip() == freeze['release']
original = "if revision != (bundle / 'engine.txt').read_text().strip():"
assert source.decode().count(original) == 1
code = compile(source.decode().replace(original, f"if revision != {freeze['release']!r}:"), str(upstream), 'exec')
module = {'__name__': 'scout_release_replay', '__file__': str(upstream)}
exec(code, module)
result = module['scout'](bundle)
with output.open('x') as stream:
    json.dump(result, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
