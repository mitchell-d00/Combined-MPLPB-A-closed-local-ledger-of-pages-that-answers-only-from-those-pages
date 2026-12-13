"""Capture a bounded public GitHub PR snapshot via the read-only gh API."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess

from tools.themis_acceptance import complete_snapshot, evaluate_all, standalone_issue


def sha(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def api(repository, path):
    return json.loads(subprocess.check_output(['gh', 'api', 'repos/' + repository + '/' + path],
                                              timeout=60))


def main_ref(repository):
    result = subprocess.check_output(['git', 'ls-remote', 'https://github.com/' + repository + '.git',
                                      'refs/heads/main'], text=True, timeout=60).split()
    if len(result) != 2 or result[1] != 'refs/heads/main' or not re.fullmatch('[a-f0-9]{40}', result[0]):
        raise ValueError('Unable to pin actual remote main')
    return result[0]


def pr_row(item):
    return {
        'number': item['number'],
        'url': item['html_url'],
        'title': item['title'],
        'state': item['state'],
        'draft': item['draft'],
        'created_at': item['created_at'],
        'updated_at': item['updated_at'],
        'closed_at': item['closed_at'],
        'merged_at': item['merged_at'],
        'head': item['head']['sha'],
        'head_ref': item['head']['ref'],
        'base': item['base']['sha'],
        'base_ref': item['base']['ref'],
        'merge_sha': item['merge_commit_sha'],
        'body_sha256': hashlib.sha256((item.get('body') or '').encode()).hexdigest(),
        'report_provenance': item['html_url'],
    }


def capture(repository):
    opened, main = now(), main_ref(repository)
    records, pages = [], []
    for page in range(1, 1001):
        rows = api(repository, 'pulls?state=all&per_page=100&sort=created&direction=asc&page=' + str(page))
        pages.append(len(rows))
        records.extend(pr_row(item) for item in rows)
        if len(rows) < 100:
            break
    else:
        raise ValueError('Pagination exceeded the declared capture limit')
    numbers = {pr['number'] for pr in records}
    if not numbers or len(numbers) != len(records):
        raise ValueError('Missing or duplicate PR inventory')
    boundary = max(numbers)
    gaps = {}
    for number in sorted(set(range(1, boundary + 1)) - numbers):
        issue = api(repository, 'issues/' + str(number))
        if issue['number'] != number or 'pull_request' in issue:
            raise ValueError('Unresolved issue-number gap %s' % number)
        key = str(number)
        proof = {'kind': 'standalone_issue', 'number': issue['number'],
                 'provider_id': issue.get('id'), 'url': issue['html_url']}
        if not standalone_issue(proof, repository, key):
            raise ValueError('Invalid standalone-issue observation %s' % number)
        gaps[key] = proof
    records.sort(key=lambda row: row['number'])
    verdicts = evaluate_all([
        {'id': str(row['number']), 'kind': 'pr', 'scope': row['title'],
         'pins': {'pr': row['url']}, 'facts': row} for row in records
    ])
    if any(row['disposition'] == 'unknown' for row in verdicts):
        raise ValueError('Inconsistent provider classifications require investigation')
    snapshot = {'repository': repository, 'start': 1, 'main': main, 'boundary': boundary,
                'prs': {str(row['number']): sha(row) for row in records}, 'issues': gaps}
    if not complete_snapshot(snapshot):
        raise ValueError('Incomplete bounded PR and standalone-issue inventory')
    main_after = main_ref(repository)
    return {
        'repository': repository, 'visibility': 'public repository PR metadata, body digests only',
        'started_utc': opened, 'finished_utc': now(), 'observed_main_after': main_after,
        'inventory': {key: snapshot[key] for key in ('repository', 'start', 'boundary')},
        'snapshot': snapshot,
        'page_sizes': pages, 'issues': gaps, 'records': records, 'verdicts': verdicts,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', args.repository):
        parser.error('Use owner/repository')
    report = capture(args.repository)
    with args.output.open('x') as stream:
        json.dump(report, stream, indent=2)
        stream.write('\n')
    return int(report['snapshot']['main'] != report['observed_main_after'])


if __name__ == '__main__':
    raise SystemExit(main())
