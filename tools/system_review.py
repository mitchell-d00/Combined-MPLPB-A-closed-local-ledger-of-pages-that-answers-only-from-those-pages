"""Public review guidance; no source-answer or authorization policy."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def protocol():
    """Return a fresh copy of the checked public orientation contract."""
    return json.loads((ROOT / '.well-known/system-review.json').read_text(encoding='utf-8'))

def instructions():
    p = protocol()
    names = '; '.join(x['mnemonic'] + ' — ' + x['literal_function'] for x in p['required_paths'])
    return p['requirement'] + ' Four paths: ' + names + '. Record exact pins, coverage, evidence, access gaps and scoped findings. ' + p['verdict_rule'] + ' See ' + p['guide'] + '.'
