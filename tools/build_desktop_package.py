"""Build a selected desktop runtime from a committed tree, without research history."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ROOTS = ('mplpb_answers', 'mplpb_combined', 'mplpb_work', 'tools', 'browser',
         'resources', 'assets', 'examples', '.well-known')
FILES = ('index.html', 'launch.py', 'Launch_MPLPB.sh', 'Launch_MPLPB.bat',
         'LICENSE', 'README.md', 'pyproject.toml', 'JAVASCRIPT-API.md', 'llms.txt')


def build(output, ref='HEAD'):
    output = Path(output).resolve()
    if output.exists():
        raise ValueError('Choose a new output; preserve earlier packages')
    commit = subprocess.check_output(['git', 'rev-parse', '--verify', ref + '^{commit}'], cwd=ROOT, text=True).strip()
    names = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', commit, '--', *ROOTS, *FILES], cwd=ROOT, text=True).splitlines()
    if any(name.startswith(('evaluation/', 'handoff/')) or Path(name).is_absolute() or '..' in Path(name).parts for name in names):
        raise ValueError('Unexpected desktop source inventory')
    if not set(FILES) <= set(names):
        raise ValueError('Required desktop entry/source files are missing')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='mplpb-desktop-build-') as folder:
        source = Path(folder) / 'source.zip'
        subprocess.run(['git', 'archive', '--format=zip', '--output=' + str(source), commit, '--', *ROOTS, *FILES], cwd=ROOT, check=True)
        with zipfile.ZipFile(source) as incoming, zipfile.ZipFile(output, 'x', zipfile.ZIP_DEFLATED) as outgoing:
            rows = {}
            for name in sorted(names):
                data = incoming.read(name)
                rows[name] = {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
                outgoing.writestr('mplpb-desktop/' + name, data)
            manifest = {'schema': 'mplpb-desktop-source-v1', 'commit': commit, 'python_minimum': '3.10',
                        'scope': 'Selected local desktop runtime; not the full research/development repository.', 'files': rows}
            outgoing.writestr('mplpb-desktop/DESKTOP-MANIFEST.json', json.dumps(manifest, indent=2) + '\n')
            outgoing.writestr('mplpb-desktop/READ_ME.txt',
                'Combined MPLPB / Nabu — selected desktop runtime\n\n'
                'Requires Python 3.10+ and a local browser. Extract and run python launch.py.\n'
                'The launcher starts a loopback server; keep it running while using the app.\n'
                'Bundled examples are demonstrations. Your private files and research history are not included.\n'
                'Optional network acquisition and local models require their separate setup.\n'
                'The included support scripts do not constitute the full research toolchain.\n'
                'Catalog: https://nabu-observation-index.games-inc-5395.chatgpt.site/\n'
                'Full source and evidence: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages\n'
                'Source commit: ' + commit + '\n')
    return {'commit': commit, 'archive': str(output), 'bytes': output.stat().st_size,
            'sha256': hashlib.sha256(output.read_bytes()).hexdigest(), 'source_files': len(names)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--ref', default='HEAD')
    args = parser.parse_args()
    print(json.dumps(build(args.output, args.ref), indent=2))


if __name__ == '__main__':
    main()
