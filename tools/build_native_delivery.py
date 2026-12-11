"""Publish compact native artifacts, independent of the retained research archive."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

from tools.build_release_packages import build_native

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ('mplpb_answers', 'mplpb_combined', 'mplpb_work')
SOURCE = 'mplpb-native-source.zip'
MANIFEST = 'native-delivery.json'
MAX_BYTES = 8 * 1024 * 1024


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build(output, wheel_directory, commit, tree, root=ROOT):
    """Use a frozen checkout/extraction and a wheel built from those same bytes."""
    if not all(re.fullmatch(r'[0-9a-f]{40}', pin) for pin in (commit, tree)):
        raise ValueError('Full source commit and tree pins are required')
    output, root = Path(output), Path(root)
    if (root / '.git').exists():
        actual_commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
        actual_tree = subprocess.check_output(['git', 'rev-parse', 'HEAD^{tree}'], cwd=root, text=True).strip()
        if (commit, tree) != (actual_commit, actual_tree):
            raise ValueError('Delivery pins differ from the checked-out source')
        if subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--',
                           *PACKAGES, 'README.md', 'LICENSE', 'pyproject.toml'], cwd=root).returncode:
            raise ValueError('Freeze application inputs before packaging')
    modules = {str(p.relative_to(root)): p.read_bytes()
               for package in PACKAGES for p in sorted((root / package).glob('*.py'))}
    if any(not any(n.startswith(p + '/') for n in modules) for p in PACKAGES):
        raise ValueError('Missing runtime package')
    wheel, = Path(wheel_directory).glob('*.whl')
    with zipfile.ZipFile(wheel) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or z.testzip():
            raise ValueError('Invalid wheel inventory or CRC')
        actual = {n: z.read(n) for n in names if n.split('/')[0] in PACKAGES}
        if actual != modules:
            raise ValueError('Wheel runtime differs from frozen source')
        if sum(i.file_size for i in z.infolist()) > MAX_BYTES:
            raise ValueError('Native wheel exceeds the 8 MiB expanded budget')
    # Existing native allowlist rejects research files and unexpected metadata roots.
    build_native(output, wheel_directory)
    shutil.copyfile(wheel, output / wheel.name)
    source_files = dict(modules)
    for name in ('pyproject.toml', 'README.md', 'LICENSE'):
        source_files[name] = (root / name).read_bytes()
    if sum(map(len, source_files.values())) > MAX_BYTES:
        raise ValueError('Native source exceeds the 8 MiB expanded budget')
    with zipfile.ZipFile(output / SOURCE, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, data in sorted(source_files.items()):
            entry = zipfile.ZipInfo('combined-mplpb-native/' + name, (1980, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(entry, data)
    artifacts = []
    for name in ('mplpb-native.zip', wheel.name, SOURCE):
        data = (output / name).read_bytes()
        with zipfile.ZipFile(output / name) as z:
            artifacts.append({'name': name, 'bytes': len(data), 'sha256': digest(data),
                              'files': len(z.infolist()),
                              'expanded_bytes': sum(i.file_size for i in z.infolist())})
    result = {'schema': 'mplpb-native-delivery-v1', 'source_commit': commit,
              'source_tree': tree, 'artifacts': artifacts, 'wheel': wheel.name,
              'source_members': {n: digest(b) for n, b in sorted(source_files.items())},
              'runtime_dependencies': [], 'expanded_budget_per_artifact': MAX_BYTES,
              'excluded': ['evaluation', 'handoff', 'papers', 'tests', 'tools',
                           'resources', 'browser assets', 'Git history', 'user data'],
              'scope': 'Native CLI packages only; desktop host/MCP/browser and research replay are separate.',
              'provenance': 'Declared build pins plus SHA-256; not a signed attestation.'}
    (output / MANIFEST).write_text(json.dumps(result, indent=2) + '\n')
    return verify(output)


def verify(directory):
    """Check artifact bytes, CRC and source membership against the public receipt."""
    directory = Path(directory)
    result = json.loads((directory / MANIFEST).read_text())
    if Path(result['wheel']).name != result['wheel'] or not result['wheel'].endswith('.whl'):
        raise ValueError('Invalid wheel path')
    expected = {'mplpb-native.zip', SOURCE, result['wheel']}
    if len(result['artifacts']) != 3 or {a['name'] for a in result['artifacts']} != expected:
        raise ValueError('Unexpected delivery inventory')
    for artifact in result['artifacts']:
        name = artifact['name']
        if Path(name).name != name:
            raise ValueError('Invalid artifact path')
        data = (directory / name).read_bytes()
        if len(data) != artifact['bytes'] or digest(data) != artifact['sha256']:
            raise ValueError('Artifact checksum mismatch: ' + name)
        with zipfile.ZipFile(directory / name) as z:
            if sum(i.file_size for i in z.infolist()) > MAX_BYTES:
                raise ValueError('Expanded download exceeds budget')
            if len(z.namelist()) != len(set(z.namelist())) or z.testzip() or len(z.infolist()) != artifact['files']:
                raise ValueError('Artifact CRC/inventory mismatch')
            if sum(i.file_size for i in z.infolist()) != artifact['expanded_bytes']:
                raise ValueError('Artifact expanded size mismatch')
            if name == SOURCE:
                prefix = 'combined-mplpb-native/'
                if not all(n.startswith(prefix) for n in z.namelist()):
                    raise ValueError('Invalid source archive prefix')
                actual = {n[len(prefix):]: digest(z.read(n)) for n in z.namelist()}
                for member in actual:
                    path = Path(member)
                    if member not in ('README.md', 'LICENSE', 'pyproject.toml') and not (
                            len(path.parts) == 2 and path.parts[0] in PACKAGES
                            and path.suffix == '.py' and '..' not in path.parts):
                        raise ValueError('Unexpected source member')
                if actual != result['source_members']:
                    raise ValueError('Source member hash mismatch')
            elif name == 'mplpb-native.zip':
                if z.namelist() != [result['wheel']] or z.read(result['wheel']) != (directory / result['wheel']).read_bytes():
                    raise ValueError('Native ZIP differs from direct wheel')
            elif name == result['wheel']:
                for member in z.namelist():
                    path = Path(member)
                    if path.is_absolute() or '..' in path.parts or len(path.parts) < 2:
                        raise ValueError('Invalid wheel member')
                    if path.parts[0] in PACKAGES:
                        if len(path.parts) != 2 or result['source_members'].get(member) != digest(z.read(member)):
                            raise ValueError('Downloaded wheel differs from source')
                    elif not path.parts[0].endswith('.dist-info'):
                        raise ValueError('Unexpected wheel member')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--wheel-dir', type=Path)
    parser.add_argument('--source-commit')
    parser.add_argument('--source-tree')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = verify(args.output) if args.verify else build(
        args.output, args.wheel_dir, args.source_commit or '', args.source_tree or '')
    print(json.dumps({k: v for k, v in result.items() if k != 'source_members'}, indent=2))
