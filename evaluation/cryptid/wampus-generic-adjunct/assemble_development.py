"""Assemble the executable packet following the pinned fixture correction."""
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
operator = json.loads((here / 'development-operator.json').read_bytes())
key = json.loads((here / 'development-key.json').read_bytes())
old, replacement = 'DEV-WITHDRAWN', 'DEV-WITHDRAWN-VALID'
row = next(row for row in operator if row['id'] == old)
assert [source['id'] for source in row['sources']] == ['Q-A', 'Q-A']
row['id'] = replacement
row['sources'][1]['id'] = 'Q-B'
for path, value in zip(sys.argv[1:], (operator, {replacement if k == old else k: v for k, v in key.items()}), strict=True):
    with Path(path).open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
