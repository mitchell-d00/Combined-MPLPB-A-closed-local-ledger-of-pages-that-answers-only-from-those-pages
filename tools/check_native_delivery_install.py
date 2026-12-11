"""Verify compact downloads, then install and exercise them outside the checkout."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile

from tools.build_native_delivery import SOURCE, verify

ROOT = Path(__file__).resolve().parents[1]


def check(directory):
    directory = Path(directory).resolve()
    receipt = verify(directory)
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        wheels = folder / 'wheels'
        wheels.mkdir()
        with zipfile.ZipFile(directory / 'mplpb-native.zip') as z:
            z.extractall(wheels)
        # Build from the compact source, with no access to evaluation/ or tools/.
        source = folder / 'source'
        with zipfile.ZipFile(directory / SOURCE) as z:
            z.extractall(source)
        subprocess.run([sys.executable, '-m', 'pip', 'wheel', '--no-deps',
                        '--no-build-isolation', '--wheel-dir', str(folder / 'rebuilt'),
                        str(source / 'combined-mplpb-native')], cwd=folder, check=True)
        outcomes = []
        for label, wheel in [('downloaded', wheels / receipt['wheel']),
                             ('source_rebuilt', next((folder / 'rebuilt').glob('*.whl')))]:
            environment = folder / label
            subprocess.run([sys.executable, '-m', 'venv', str(environment)], check=True)
            python = environment / ('Scripts/python.exe' if sys.platform == 'win32' else 'bin/python')
            started = time.monotonic()
            subprocess.run([str(python), '-m', 'pip', 'install', '--no-index',
                            '--no-deps', str(wheel)], cwd=folder, check=True)
            seconds = time.monotonic() - started
            subprocess.run([str(python), '-I', str(ROOT / 'tools/check_native_minimum_install.py')],
                           cwd=folder, check=True)
            subprocess.run([str(python), '-I', str(ROOT / 'tools/check_candidate_workspace_install.py')],
                           cwd=folder, check=True)
            outcomes.append({'artifact': label, 'offline_install_seconds_observed': round(seconds, 3),
                             'isolated_runtime_and_workspace': 'PASS'})
    return {'source_commit': receipt['source_commit'], 'python': sys.version,
            'checks': outcomes, 'meaning': 'Synthetic software checks; timings are local observations, not a speed guarantee.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', required=True, type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--download-url', help='Fetch the live manifest and its three compact artifacts first')
    args = parser.parse_args()
    if args.download_url:
        args.directory.mkdir(parents=True, exist_ok=False)
        def download(name, limit):
            if Path(name).name != name:
                raise ValueError('Invalid download path')
            with urllib.request.urlopen(args.download_url.rstrip('/') + '/' + name, timeout=30) as response:
                data = response.read(limit + 1)
            if len(data) > limit:
                raise ValueError('Compact download exceeds limit')
            (args.directory / name).write_bytes(data)
            return data
        receipt = json.loads(download('native-delivery.json', 1024 * 1024))
        if len(receipt['artifacts']) != 3:
            raise ValueError('Unexpected download inventory')
        for artifact in receipt['artifacts']:
            download(artifact['name'], 8 * 1024 * 1024)
    result = check(args.directory)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
