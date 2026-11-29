"""Reproduce the frozen discovery corpus from the pinned FRUS publisher volume."""
import argparse
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IDS = {f'd{number}' for number in range(1, 21)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location(
        'frus_project', ROOT.parent / 'frus-correspondence-01/project.py')
    projector = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(projector)
    projector.IDS = {f'd{number}' for number in range(1, 21)}
    projector.URL = projector.URL.replace('1969-76v03', '1961-63v02')
    projector.RECORD = projector.RECORD.replace('1969-76v03', '1961-63v02')
    projector.project(args.volume.read_bytes(), args.output)


if __name__ == '__main__':
    main()
