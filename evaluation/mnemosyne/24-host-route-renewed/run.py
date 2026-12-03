"""Bind the same frozen nine-case route packet to the separately frozen codec adapter."""
import json
from pathlib import Path
import runpy
import sys

here = Path(__file__).resolve().parent
old = here.parent / '22-host-mandatory-gate'
plan = json.loads((here/'packet.json').read_bytes())
plan['adapter'] = '../23-native-codec-controls/host.py'
runner = runpy.run_path(str(old/'runner.py'))['run']
runner(plan, Path(sys.argv[1]))
