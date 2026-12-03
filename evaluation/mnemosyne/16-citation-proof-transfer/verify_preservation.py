"""Read retained Git object bytes without replaying the historical experiments."""
from hashlib import sha256
import json
import posixpath
import subprocess
import sys

base, candidate = sys.argv[1:]
root = 'evaluation/mnemosyne/'
host = ('bound_host.py', 'binding_lab.py', 'terminal_host.py', 'recovery.py', 'gate.py', 'fixture.py')
receipts = ('09-binding-candidate/EVIDENCE-SHA256SUMS', '10-binding-fresh/EVIDENCE-SHA256SUMS',
            '11-evidence-state/EVIDENCE-SHA256SUMS', '12-fresh-state/FREEZE-SHA256SUMS',
            '12-fresh-state/EVIDENCE-SHA256SUMS')


def read(revision, name):
    return subprocess.check_output(['git', 'show', revision + ':' + name])


for name in host:
    assert read(base, root + name) == read(candidate, root + name), name
entries = set()
for relative in receipts:
    path = root + relative
    manifest = read(base, path)
    assert manifest == read(candidate, path), path
    for row in manifest.decode().splitlines():
        digest, name = row.split('  ', 1)
        entry = posixpath.normpath(posixpath.join(posixpath.dirname(path), name))
        assert entry.startswith(root)
        original = read(base, entry)
        assert sha256(original).hexdigest() == digest, entry
        assert read(candidate, entry) == original, entry
        entries.add(entry)
print(json.dumps({'untouched_native_host_files': len(host), 'retained_manifests': len(receipts),
                  'distinct_entries_read_back': len(entries), 'old_experiments_reexecuted': 0}, indent=2))
