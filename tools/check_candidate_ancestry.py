"""Reject stale-base candidates before qualification; this is not a release pass."""
import argparse
import json
import re
import subprocess

SHA = re.compile(r'[a-f0-9]{40}\Z')


def assess(base, head, comparison):
    if not SHA.fullmatch(base) or not SHA.fullmatch(head):
        raise ValueError('Use full base and candidate commit SHA values')
    if not isinstance(comparison, dict):
        raise ValueError('Missing GitHub comparison metadata')
    merge_base = comparison.get('merge_base_commit')
    ancestor = merge_base.get('sha') if isinstance(merge_base, dict) else None
    verified = (comparison.get('status') in {'ahead', 'identical'}
                and type(comparison.get('behind_by')) is int
                and comparison['behind_by'] == 0 and ancestor == base)
    return {'schema': 'candidate-ancestry-preflight-v1', 'integration_base': base,
            'candidate_head': head, 'merge_base': ancestor,
            'status': comparison.get('status'), 'behind_by': comparison.get('behind_by'),
            'ancestry_verified': verified,
            'meaning': 'Ancestry consistency only; runtime/archive/browser qualification is still required.'}


def api(path):
    result = subprocess.run(['gh', 'api', path], check=True, capture_output=True,
                            text=True, timeout=60)
    return json.loads(result.stdout)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', required=True)
    p.add_argument('--head', required=True)
    p.add_argument('--base', help='Full frozen base pin; otherwise resolve current main at the preflight')
    a = p.parse_args()
    try:
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', a.repo):
            raise ValueError('Use an owner/repository name')
        if not SHA.fullmatch(a.head):
            raise ValueError('Use a full candidate commit SHA')
        base = a.base or api('repos/'+a.repo+'/commits/main')['sha']
        if not SHA.fullmatch(base):
            raise ValueError('Missing full integration base pin')
        result = assess(base, a.head, api('repos/'+a.repo+'/compare/'+base+'...'+a.head))
        print(json.dumps(result, indent=2))
        return 0 if result['ancestry_verified'] else 1
    except (ValueError, KeyError, subprocess.SubprocessError) as e:
        print(json.dumps({'ancestry_verified': False, 'blocker': str(e)}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
