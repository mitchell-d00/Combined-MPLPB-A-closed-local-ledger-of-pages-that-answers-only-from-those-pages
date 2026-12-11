"""Bind the current status summary to an explicitly reviewed product snapshot.

This detects changed inputs, not completeness or truth of the prose. No clock
expiry or automatic review-date stamping. Works in tracked ZIPs without Git.
"""
import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import subprocess

WATCH = ('mplpb_answers/', 'mplpb_combined/', 'mplpb_work/', 'browser/',
         'index.html', 'pyproject.toml', 'tools/ledger_ui.py',
         'tools/exploration_store.py', 'tools/collection_backup.py',
         'tools/chat_logic.py', 'tools/factual_chat.py', 'tools/factual_followup.py', 'tools/response_validation.py',
         'tools/switch_test.py',
         'docs/results.json')
ROOT = Path(__file__).resolve().parents[1]
SUMMARY = 'docs/CURRENT_STATUS.md'
RECORD = 'docs/current-status-review.json'


def names(root):
    if (root / '.git').exists():
        return subprocess.check_output(['git', 'ls-files'], cwd=root, text=True).splitlines()
    return list(json.loads((root / 'handoff/manifest.json').read_text())['files'])


def snapshot(root):
    rows = []
    for name in sorted(set(names(root))):
        path = Path(name)
        if path.is_absolute() or '..' in path.parts:
            raise ValueError('Unsafe tracked status input')
        if not any(name.startswith(p) if p.endswith('/') else name == p for p in WATCH):
            continue
        target = root / path
        target.resolve().relative_to(root.resolve())
        rows.append(name + '\0' + hashlib.sha256(target.read_bytes()).hexdigest())
    if not rows:
        raise ValueError('No product inputs in status snapshot')
    return {'files': len(rows), 'sha256': hashlib.sha256('\n'.join(rows).encode()).hexdigest()}


def reviewed(root, when):
    if date.fromisoformat(when).isoformat() != when:
        raise ValueError('Use an explicit ISO review date')
    text = (root / SUMMARY).read_text()
    if re.findall(r'^Last reviewed: (\d{4}-\d{2}-\d{2})\.', text, re.M) != [when]:
        raise ValueError('Status summary needs one matching explicit review date')
    return {'schema': 'current-status-review-v1', 'reviewed_on': when,
            'summary_sha256': hashlib.sha256((root / SUMMARY).read_bytes()).hexdigest(),
            'watched_paths': list(WATCH), 'product_snapshot': snapshot(root)}


def check(root=ROOT):
    root = Path(root)
    record = json.loads((root / RECORD).read_text())
    if record != reviewed(root, record['reviewed_on']):
        raise ValueError('Current status is out of sync: review CURRENT_STATUS.md against changed product inputs, then record that review')
    return record['product_snapshot']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--record-review', metavar='YYYY-MM-DD',
                        help='after reviewing the prose, explicitly record its date and input hashes')
    args = parser.parse_args()
    try:
        if args.record_review:
            record = reviewed(args.root, args.record_review)
            (args.root / RECORD).write_text(json.dumps(record, indent=2) + '\n')
        result = check(args.root)
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, str(exc) + '\n')
    print('PASS reviewed current-status snapshot: ' + json.dumps(result))


if __name__ == '__main__':
    main()
