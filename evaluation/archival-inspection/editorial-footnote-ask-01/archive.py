"""Rebuild the exact candidate ZIP from the pinned Git source."""
import argparse
import hashlib
from pathlib import Path
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


PIN = 'c7c4f92c7e52c430551c2037381ff2374ec0c47a'
EVIDENCE = 'evaluation/archival-inspection/'
PATHS = ('mplpb_answers', 'mplpb_combined', 'mplpb_work',
         EVIDENCE + 'editorial-footnote-ask-01', EVIDENCE + 'editorial-footnote-01',
         EVIDENCE + 'editorial-footnote-mapping-01', EVIDENCE + 'frus-correspondence-01/project.py')
SHA256 = '8778095aacccd73bf3911c104c598a692473bc6caadeaf198f0a7c8aa6475a18'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    names = subprocess.check_output(
        ['git', 'ls-tree', '-r', '--name-only', PIN, '--', *PATHS], text=True).splitlines()
    with ZipFile(args.archive, 'x') as archive:
        for name in names:
            info = ZipInfo(name)
            info.compress_type = ZIP_DEFLATED
            raw = subprocess.check_output(['git', 'show', f'{PIN}:{name}'])
            archive.writestr(info, raw)
    with ZipFile(args.archive) as archive:
        if archive.testzip() is not None:
            raise ValueError('Invalid ZIP bytes')
    digest = hashlib.sha256(args.archive.read_bytes()).hexdigest()
    if digest != SHA256:
        raise ValueError(f'Candidate ZIP digest mismatch: {digest}')
    print(f'{digest}  {args.archive}')


if __name__ == '__main__':
    main()
