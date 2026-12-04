"""Publish explicit open turn receipts. No session monitoring or authority inference."""
import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path
import re
import subprocess
import tempfile

REPOSITORY = 'mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages'
REMOTE = 'https://github.com/' + REPOSITORY + '.git'
BRANCH = 'imp/public-turn-feed'
SCHEMA = 'imp-public-turns-v1'
FIELDS = {'id', 'turn', 'actor', 'phase', 'observed_at', 'summary', 'evidence', 'visibility'}
PHASES = {'assigned', 'acknowledged', 'working', 'returned', 'reviewed', 'blocked', 'stopped', 'closed', 'awaiting_decision'}
ACTORS = {'Mitchell', 'Al', 'Betty', 'Outside', 'Eleos', 'Imp', 'Charon', 'Gremlin', 'Chronos', 'Clio', 'Argus', 'Janus', 'Nabu', 'Nisaba', 'Tartarus'}
PUBLIC_PIN = re.compile(r'https://github\.com/' + re.escape(REPOSITORY) + r'/(?:blob/[a-f0-9]{40}/[A-Za-z0-9_./-]+|commit/[a-f0-9]{40})(?:#[A-Za-z0-9_.-]+)?\Z')

def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()

def digest(value):
    return hashlib.sha256(encoded(value)).hexdigest()

def check_event(event):
    if not isinstance(event, dict) or set(event) != FIELDS:
        raise ValueError('Only the neutral public receipt fields are accepted')
    for key in ('id', 'turn'):
        if not isinstance(event[key], str) or not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,95}', event[key]):
            raise ValueError('Invalid event or turn ID')
    if event['actor'] not in ACTORS or event['phase'] not in PHASES:
        raise ValueError('Unknown actor or phase')
    if event['visibility'] != 'open':
        raise ValueError('Held or blind content must not enter the public ticker')
    if not isinstance(event['observed_at'], str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z', event['observed_at']):
        raise ValueError('Use an explicit UTC observation time')
    datetime.fromisoformat(event['observed_at'].replace('Z', '+00:00'))
    if not isinstance(event['summary'], str) or not 1 <= len(event['summary']) <= 500 or any(ord(c) < 32 for c in event['summary']):
        raise ValueError('Use one short public summary')
    links = event['evidence']
    if not isinstance(links, list) or not 1 <= len(links) <= 4 or any(not isinstance(u, str) or not PUBLIC_PIN.fullmatch(u) or '/..' in u for u in links):
        raise ValueError('Evidence needs immutable public source pins in this repository')

def empty():
    return {'schema': SCHEMA, 'repository': REPOSITORY, 'events': []}

def validate(feed):
    if not isinstance(feed, dict) or set(feed) != {'schema', 'repository', 'events'} or feed['schema'] != SCHEMA or feed['repository'] != REPOSITORY:
        raise ValueError('Unknown public feed')
    if not isinstance(feed['events'], list) or len(feed['events']) > 10000:
        raise ValueError('Invalid event inventory')
    previous, ids = '0' * 64, set()
    for seq, row in enumerate(feed['events'], 1):
        if not isinstance(row, dict) or set(row) != FIELDS | {'sequence', 'previous_sha256', 'sha256'}:
            raise ValueError('Unexpected receipt fields')
        event = {k: row[k] for k in FIELDS}
        check_event(event)
        if row['id'] in ids or row['sequence'] != seq or row['previous_sha256'] != previous:
            raise ValueError('Duplicate or changed receipt sequence')
        body = {k: v for k, v in row.items() if k != 'sha256'}
        if digest(body) != row['sha256']:
            raise ValueError('Receipt hash mismatch')
        ids.add(row['id']); previous = row['sha256']
    return feed

def append(feed, event):
    validate(feed); check_event(event)
    for row in feed['events']:
        if row['id'] == event['id']:
            if {k: row[k] for k in FIELDS} == event:
                return False
            raise ValueError('An existing first receipt cannot be overwritten; append a new correction')
    row = dict(event, sequence=len(feed['events']) + 1,
               previous_sha256=feed['events'][-1]['sha256'] if feed['events'] else '0' * 64)
    row['sha256'] = digest(row)
    feed['events'].append(row)
    validate(feed)
    return True

def save(path, feed):
    validate(feed)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as f:
        json.dump(feed, f, ensure_ascii=False, indent=2); f.write('\n')
        staged = Path(f.name)
    staged.replace(path)

def publish(event):
    """Normal fast-forward Git push; concurrent writes stop rather than overwrite."""
    check_event(event)
    with tempfile.TemporaryDirectory(prefix='imp-public-') as scratch:
        root = Path(scratch)
        def git(*args):
            return subprocess.run(['git', *args], cwd=root, check=True, capture_output=True, text=True, timeout=90).stdout.strip()
        git('clone', '--quiet', '--depth=1', '--single-branch', '--branch', BRANCH, REMOTE, '.')
        path = root / 'events.json'
        feed = validate(json.loads(path.read_text()))
        if not append(feed, event):
            return {'changed': False, 'commit': git('rev-parse', 'HEAD'), 'event': event['id']}
        save(path, feed)
        git('add', 'events.json')
        git('commit', '--quiet', '-m', 'Imp: ' + event['id'])
        head = git('rev-parse', 'HEAD')
        git('push', '--quiet', 'origin', 'HEAD:refs/heads/' + BRANCH)
        actual = git('ls-remote', 'origin', 'refs/heads/' + BRANCH).split()[0]
        if actual != head:
            raise ValueError('Remote feed head changed; publication readback unverified')
        return {'changed': True, 'commit': head, 'event': event['id'], 'sequence': len(feed['events'])}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['check', 'append', 'publish'])
    parser.add_argument('--feed', type=Path, default=Path('handoff/IMP_TICKER.json'))
    parser.add_argument('--event', type=Path)
    args = parser.parse_args()
    if args.command == 'check':
        feed = validate(json.loads(args.feed.read_text()))
        result = {'valid': True, 'events': len(feed['events']), 'scope': 'Public receipt integrity, not session execution or authority'}
    else:
        if args.event is None:
            parser.error('--event is required')
        if args.event.stat().st_size > 16000:
            parser.error('Event exceeds neutral-receipt budget')
        event = json.loads(args.event.read_text())
        check_event(event)
        if args.command == 'publish':
            result = publish(event)
        else:
            feed = validate(json.loads(args.feed.read_text())) if args.feed.exists() else empty()
            changed = append(feed, event)
            if changed: save(args.feed, feed)
            result = {'changed': changed, 'events': len(feed['events'])}
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
