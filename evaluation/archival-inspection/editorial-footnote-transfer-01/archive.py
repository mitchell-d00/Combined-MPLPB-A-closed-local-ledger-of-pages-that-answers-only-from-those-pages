"""Reconstruct and compare the two exact runtime archives."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


HERE = Path(__file__).resolve().parent
EVAL = 'evaluation/archival-inspection/'
NATIVE = 'e1a533806c39efd21ecaa291934c88f76c71cd20'
MAPPERS = {'old': 'cf4364a0e7fbb5f2007582cfaa6e579128e79166',
           'repaired': '91c0901d1ee24ea4a1571e25767166b57ac5a0a7'}
MAPPER = EVAL + 'editorial-footnote-mapping-01/mapper.py'
PATHS = ('mplpb_answers', 'mplpb_combined', 'mplpb_work',
         EVAL + 'editorial-footnote-01', EVAL + 'editorial-footnote-mapping-01',
         EVAL + 'editorial-footnote-ask-01', EVAL + 'frus-correspondence-01/project.py')
HELPERS = ('run_tier.py', 'score_tier.py', 'frus-core.json', 'frus-operator.json')
HELPER_PIN = 'b48bae0313d76e83cc9cf8aa946cc7eca6453cb5'


def git(*args):
    return subprocess.check_output(['git', *args])


def digest(data):
    return sha256(data).hexdigest()


def build(deps, output):
    names = git('ls-tree', '-r', '--name-only', NATIVE, '--', *PATHS).decode().splitlines()
    shared = {name: git('show', f'{NATIVE}:{name}') for name in names}
    for source, name in (('run.py', 'transfer_run.py'), ('score.py', 'transfer_score.py')):
        shared[name] = (HERE / source).read_bytes()
    for name in HELPERS:
        shared['dependencies/' + name] = (deps / name).read_bytes()
    manifest = {'native_pin': NATIVE, 'helper_pin': HELPER_PIN,
                'helpers': {name: digest(shared['dependencies/' + name]) for name in HELPERS},
                'arms': {}}
    output.mkdir(parents=True, exist_ok=True)
    for arm, revision in MAPPERS.items():
        files = dict(shared, **{MAPPER: git('show', f'{revision}:{MAPPER}')})
        path = output / (arm + '.zip')
        with ZipFile(path, 'x') as archive:
            for name, raw in sorted(files.items()):
                info = ZipInfo(name)
                info.compress_type = ZIP_DEFLATED
                archive.writestr(info, raw)
        with ZipFile(path) as archive:
            assert archive.testzip() is None
            assert all(archive.read(name) == raw for name, raw in files.items())
        manifest['arms'][arm] = {
            'mapper_pin': revision, 'zip_sha256': digest(path.read_bytes()),
            'files': {name: digest(data) for name, data in sorted(files.items())},
        }
    left, right = (manifest['arms'][arm]['files'] for arm in MAPPERS)
    assert set(left) == set(right)
    assert [name for name in left if left[name] != right[name]] == [MAPPER]
    return manifest


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('deps', type=Path)
    ap.add_argument('output', type=Path)
    args = ap.parse_args()
    result = build(args.deps, args.output)
    with (args.output / 'ARCHIVES.json').open('x', encoding='utf8') as out:
        json.dump(result, out, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
