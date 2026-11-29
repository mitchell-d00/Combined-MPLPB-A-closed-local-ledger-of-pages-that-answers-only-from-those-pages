"""Apply the existing public FRUS projection to a different pinned volume."""
import argparse
import importlib.util
from pathlib import Path

BASE = Path(__file__).resolve().parent
IDS = {'d106', 'd110', 'd111', 'd113', 'd114', 'd115'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location(
        'frus_project', BASE.parent / 'frus-correspondence-01/project.py')
    frus = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(frus)
    frus.IDS = IDS
    frus.URL = frus.URL.replace('1969-76v03', '1961-63v01')
    frus.RECORD = frus.RECORD.replace('1969-76v03', '1961-63v01')
    frus.project(args.volume.read_bytes(), args.output)


if __name__ == '__main__':
    main()
