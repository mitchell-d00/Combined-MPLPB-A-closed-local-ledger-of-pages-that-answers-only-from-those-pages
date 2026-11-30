"""Observe the mapper's first round-trip byte divergence on synthetic XML."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch


HERE = Path(__file__).resolve().parent
MAPPER = HERE.parent / 'editorial-footnote-mapping-01/mapper.py'
PROJECTOR = HERE.parent / 'frus-correspondence-01/project.py'


def load_mapper():
    spec = importlib.util.spec_from_file_location('layout_mapper', MAPPER)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def first_difference(expected, actual):
    offset = next((i for i, pair in enumerate(zip(expected, actual)) if pair[0] != pair[1]),
                  min(len(expected), len(actual)))
    if expected == actual:
        return None
    return {'offset': offset, 'expected_hex': expected[offset:offset + 1].hex(),
            'actual_hex': actual[offset:offset + 1].hex(), 'expected_length': len(expected),
            'actual_length': len(actual)}


def run(deps):
    sys.path.insert(0, str(deps))
    from run_tier import PROFILE, prepare
    from mplpb_combined.ledger import Ledger

    mapper = load_mapper()
    expected = json.loads((HERE / 'expectations.json').read_bytes())
    freeze = json.loads((HERE / 'FREEZE.json').read_bytes())
    for name, digest in freeze['frozen_files'].items():
        assert mapper.sha((HERE / name).read_bytes()) == digest, name
    raw = (HERE / 'layout.xml').read_bytes()
    report = {}
    for ident, fixture in expected.items():
        body = fixture['body']
        start, end = fixture['fragment']['volume_bytes']
        url = 'https://history.state.gov/historicaldocuments/frus2099-00v01/' + ident
        published = 'urn:synthetic:editorial-footnote-layout-01'
        original = raw[start:end]
        assert mapper.sha(original) == fixture['fragment']['sha256']
        pin = mapper.SourcePin('frus2099-00v01', freeze['publisher_revision'],
                               ident, url, published, mapper.sha(raw), start, end,
                               mapper.sha(original), mapper.sha(body.encode()),
                               freeze['projector_sha256'])
        with TemporaryDirectory(prefix='lab-footnote-layout-') as folder:
            ledger = Path(folder) / 'ledger'
            prepare(ledger, [{'id': ident, 'text': body, 'original_path': url}], [])
            record, = Ledger(ledger).servable()
            marked = []
            project = mapper.projection

            def witness(raw, pin, projector_path):
                result = project(raw, pin, projector_path)
                if mapper.TRACE.search(result):
                    marked.append(result)
                return result

            try:
                with patch.object(mapper, 'projection', witness):
                    receipt = mapper.make_receipt(raw, pin, PROJECTOR, body, ledger,
                                                  'Inspect the original annotations', PROFILE)
                row = {'status': 'verified', 'receipt': receipt}
            except mapper.Rejected as exc:
                row = {'status': str(exc)}
            except Exception as exc:
                row = {'status': 'execution_failure', 'error': repr(exc)}
            row['live_record'] = {'source_id': record.id, 'path': record.path,
                                  'revision': record.hash_actual, 'profile': PROFILE.name}
            if len(marked) == 1:
                (traced,) = marked
                row['first_difference'] = first_difference(body.encode(), mapper.TRACE.sub('', traced).encode())
            else:
                row['first_difference'] = None
            report[ident] = row
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('deps', type=Path)
    ap.add_argument('output', type=Path)
    args = ap.parse_args()
    with args.output.open('x', encoding='utf8') as out:
        json.dump(run(args.deps), out, indent=2, ensure_ascii=False)
        out.write('\n')


if __name__ == '__main__':
    main()
