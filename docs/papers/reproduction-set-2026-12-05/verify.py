"""Verify the file set, replay public records, and optionally test fixed code.

Python 3.10+, standard library. No network, model request, or private key.
Original records are verified and only temporary extracted copies are used.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def members(archive):
    names = set()
    for item in archive.infolist():
        path = PurePosixPath(item.filename)
        if path.is_absolute() or '..' in path.parts or '\\' in item.filename:
            raise ValueError('Unsafe archive member: ' + item.filename)
        if item.filename in names:
            raise ValueError('Duplicate archive member: ' + item.filename)
        names.add(item.filename)
        if (item.external_attr >> 16) & 0o170000 == 0o120000:
            raise ValueError('Symbolic link in archive: ' + item.filename)
    assert archive.testzip() is None, 'ZIP CRC failed'


def extract(source, dest):
    dest.mkdir(parents=True, exist_ok=False)
    with zipfile.ZipFile(source) as archive:
        members(archive)
        archive.extractall(dest)
    return dest


def verify():
    manifest = json.loads((ROOT / 'SHA256SUMS.json').read_text())
    actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*')
              if p.is_file() and p.name != 'SHA256SUMS.json'
              and '__pycache__' not in p.parts}
    assert actual == set(manifest), 'Unexpected/missing files: ' + str(actual ^ set(manifest))
    for name, expected in manifest.items():
        assert digest((ROOT / name).read_bytes()) == expected, name
    count = 0
    for source in json.loads((ROOT / 'source-manifest.json').read_text()):
        if 'archive' not in source:
            continue
        path = ROOT / source['archive']
        assert digest(path.read_bytes()) == source['sha256'], str(path)
        with zipfile.ZipFile(path) as z:
            members(z)
            inventory = {i.filename: digest(z.read(i)) for i in z.infolist() if not i.is_dir()}
        assert inventory == source['members'], source['archive']
        count += len(inventory)
    return {'top_level_files': len(manifest), 'source_archive_members': count}


def run(command, cwd, results, label):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=str(cwd))
    p = subprocess.run([sys.executable, '-B', *command], cwd=cwd, env=env,
                       capture_output=True, text=True, timeout=180)
    row = {'check': label, 'exit_code': p.returncode,
           'stdout_sha256': digest(p.stdout.encode()), 'stderr_sha256': digest(p.stderr.encode())}
    results.append(row)
    if p.returncode:
        raise RuntimeError(label + '\n' + p.stdout[-3000:] + p.stderr[-3000:])
    return p.stdout


def replay(work, results):
    b = extract(ROOT / 'evidence/b-tests-paper-sources.zip', work / 'b-tests')
    for module, arguments in [
        ('agent_replay', ['--bundle', 'evaluation/agent-pilot-1/records.json']),
        ('critical_bench', ['replay', '--root', 'evaluation/critical-bench-1']),
        ('discovery_bench', ['replay', '--root', 'evaluation/discovery-1']),
        ('propagation_bench', ['replay', '--root', 'evaluation/propagation-1']),
        ('human_export_bench', ['replay', '--root', 'evaluation/human-export-1']),
        ('native_evidence', ['--root', 'evaluation/mplpb-native']),
    ]:
        run(['-m', 'research_lab.' + module, *arguments], b, results, 'retained-' + module)
    ppc = b / 'evaluation/ppc-live/2026-11-24'
    run(['score.py', '--package', 'original/v02/ppc_package', '--frozen', 'live/frozen.json',
         '--traces', 'live/trials.jsonl.gz', '--out', 'rescored-new'], ppc, results, 'retained-PPC-score')
    for name in ('summary.json', 'correction-texts.json'):
        assert (ppc / 'rescored-new' / name).read_bytes() == (ppc / 'scored' / name).read_bytes(), name
    rwe = extract(ROOT / 'evidence/Rejection_Without_Erasure_Reproduction.zip', work / 'rwe')
    original = (rwe / 'AUDIT-RESULT.json').read_bytes()
    run(['audit.py'], rwe, results, 'RWE-public-artifact-audit')
    assert (rwe / 'AUDIT-RESULT.json').read_bytes() == original, 'RWE audit differs from retained result'
    m = extract(ROOT / 'evidence/mnemosyne-public-continuation.zip', work / 'mnemosyne')
    case = m / 'evaluation/mnemosyne/16-citation-proof-transfer'
    run(['score.py', 'evidence'], case, results, 'retained-citation-proof-transfer')


def software(work, results):
    m = extract(ROOT / 'evidence/shamash-long-paragraph-code.zip', work / 'shamash')
    run(['-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_sorter*.py', '-v'],
        m, results, 'pinned-sorter-regression-tests')
    run([str(ROOT / 'software_probe.py')], m, results, 'new-8001-byte-code-probe')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--replay', action='store_true', help='Replay saved outputs and the public RWE artifact audit')
    p.add_argument('--software', action='store_true', help='Run fresh pinned sorter software tests')
    p.add_argument('--all', action='store_true', help='Run verification, saved replays and software tests')
    a = p.parse_args()
    report = {'verification': verify(), 'checks': [], 'new_model_requests': 0,
              'scope': 'Saved-output replay and optional new fixed-code tests; no new blind or hosted model study.'}
    with tempfile.TemporaryDirectory(prefix='paper-evidence-') as temporary:
        work = Path(temporary)
        if a.replay or a.all:
            replay(work, report['checks'])
        if a.software or a.all:
            software(work, report['checks'])
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
