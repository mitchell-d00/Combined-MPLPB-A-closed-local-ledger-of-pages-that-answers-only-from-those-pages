"""Fail-closed scratch preflight and explicit-root checks for Note 0074."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

MIN_BYTES = 512 * 1024 * 1024
MIN_INODES = 4096
FIXTURE_BUDGET = 64 * 1024 * 1024


def capacity(root):
    root = root.resolve(strict=True)
    stats = os.statvfs(root)
    mounts = [line.split() for line in Path('/proc/self/mountinfo').read_text().splitlines()]
    candidates = [row for row in mounts if root.is_relative_to(Path(row[4]))]
    mount = max(candidates, key=lambda row: len(row[4]))
    actual = {'root': str(root), 'device': root.stat().st_dev, 'mount_id': mount[0],
              'mount_device': mount[2], 'mount_point': mount[4], 'filesystem': mount[mount.index('-') + 1],
              'available_bytes': stats.f_bavail * stats.f_frsize, 'available_inodes': stats.f_favail,
              'fixture_budget_bytes': FIXTURE_BUDGET}
    assert actual['mount_point'] == '/dev/shm' and actual['filesystem'] == 'tmpfs', actual
    assert actual['available_bytes'] >= MIN_BYTES and actual['available_inodes'] >= MIN_INODES, actual
    assert os.environ.get('TMPDIR') == str(root), 'TMPDIR must be selected before Python starts'
    return actual


def verify_scope(root, path, device):
    path = path.resolve(strict=True)
    assert path.is_relative_to(root.resolve(strict=True)) and path.stat().st_dev == device, path
    return {'path': str(path), 'device': device}


def budget(path):
    allocated = sum(node.stat().st_blocks * 512 for node in path.rglob('*') if not node.is_symlink())
    assert allocated <= FIXTURE_BUDGET, allocated
    return allocated


def smoke(root):
    measured = capacity(root)
    env = dict(os.environ, GIT_AUTHOR_NAME='Lab fixture', GIT_COMMITTER_NAME='Lab fixture',
               GIT_AUTHOR_EMAIL='fixture@example.invalid', GIT_COMMITTER_EMAIL='fixture@example.invalid',
               GIT_AUTHOR_DATE='2026-12-02T10:00:00Z', GIT_COMMITTER_DATE='2026-12-02T10:00:00Z')
    with tempfile.TemporaryDirectory(prefix='0074-smoke-', dir=root) as directory:
        fixture = Path(directory)
        verify_scope(root, fixture, measured['device'])
        file = fixture / 'storage-check.txt'
        file.write_bytes(b'unrelated synthetic scratch marker\n')
        assert file.read_bytes() == b'unrelated synthetic scratch marker\n'
        logs = []
        def git(*args):
            return subprocess.check_output(['git', '-C', directory, '-c', 'commit.gpgsign=false', *args],
                                           env=env, text=True, timeout=20).strip()
        git('init', '-q', '-b', 'main')
        git('add', 'storage-check.txt')
        git('commit', '-qm', 'Storage-only preflight')
        ref = git('rev-parse', 'refs/heads/main')
        reflog = git('reflog', 'show', '--format=%H', 'main')
        assert ref == reflog and (fixture / '.git/logs/refs/heads/main').is_file()
        logs = ['git init -q -b main', 'git add storage-check.txt', 'git -c commit.gpgsign=false commit -qm Storage-only preflight',
                'git rev-parse refs/heads/main', 'git reflog show --format=%H main']
        child_script = 'import json,os,pathlib,tempfile; p=pathlib.Path(tempfile.gettempdir()).resolve(); print(json.dumps({"root":str(p),"device":p.stat().st_dev,"TMPDIR":os.environ.get("TMPDIR")}))'
        child = json.loads(subprocess.check_output([sys.executable, '-B', '-c', child_script], env=env, timeout=20))
        assert child == {'root': str(root), 'device': measured['device'], 'TMPDIR': str(root)}
        allocated = budget(fixture)
    return {'capacity': measured, 'tiny_file_readback': True, 'git_commands': logs,
            'ref': ref, 'reflog': reflog, 'python_child': child, 'actual_allocated_bytes': allocated,
            'smoke_removed': not fixture.exists(), 'qualified': True}


if __name__ == '__main__':
    root = Path(sys.argv[1]).resolve(strict=True)
    print(json.dumps(smoke(root) if len(sys.argv) == 2 else capacity(root), indent=2))
