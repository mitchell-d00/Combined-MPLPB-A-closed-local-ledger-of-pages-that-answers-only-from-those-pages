"""Observe one archived mapper and the unchanged Strict Ask runtime."""
import argparse
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch


ROOT = Path(__file__).resolve().parent
EVAL = ROOT / 'evaluation/archival-inspection'
PROJECTOR = EVAL / 'frus-correspondence-01/project.py'
MAPPER = EVAL / 'editorial-footnote-mapping-01/mapper.py'


def sha(data):
    return sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def load_mapper():
    spec = importlib.util.spec_from_file_location('transfer_mapper', MAPPER)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def projection_trace(mapper, body, marked):
    if not marked:
        return None
    traced, = marked
    clean = body.encode()
    stripped = mapper.TRACE.sub('', traced).encode()
    if clean == stripped:
        return {'exact': True}
    offset = next((i for i, pair in enumerate(zip(clean, stripped)) if pair[0] != pair[1]),
                  min(len(clean), len(stripped)))
    return {'exact': False, 'first_difference': offset,
            'expected_hex': clean[offset:offset + 1].hex(),
            'actual_hex': stripped[offset:offset + 1].hex(),
            'extra_bytes': len(stripped) - len(clean)}


def run(volume, operator):
    sys.path.insert(0, str(ROOT / 'dependencies'))
    from run_tier import BOUNDS, PROFILE, prepare
    from score_tier import citations, valid
    from mplpb_answers.editorial_annotations import PinnedAnnotationImport
    from mplpb_answers.pipeline import answer_query
    from mplpb_combined.ledger import withdraw

    stock = read(operator / 'source-map.json')
    assert sha(volume) == stock['volume_sha256']
    assert BOUNDS == {'max_passages': 12, 'max_chars': 8000} and PROFILE.name == 'internal'
    maps = {row['id']: row for row in stock['sources']}
    corpus = read(operator / 'corpus.json')['sources']
    assert set(maps) == {row['id'] for row in corpus}
    for row in corpus:
        source = maps[row['id']]
        lo, hi = source['volume_byte_start'], source['volume_byte_end']
        assert sha(volume[lo:hi]) == source['sha256']
        assert sha(row['text'].encode()) == source['projection_sha256']
    mapper = load_mapper()
    report = {}
    for case in read(operator / 'cases.json'):
        ident = case['source_id']
        chosen, = (row for row in corpus if row['id'] == ident)
        source = maps[ident]
        scenario = case['scenario']
        target_id = case.get('target_id')
        pin = mapper.SourcePin(source['url'].split('/')[-2], chosen['original_ref'], ident, source['url'],
                               stock['volume_url'], stock['volume_sha256'],
                               source['volume_byte_start'], source['volume_byte_end'],
                               source['sha256'], source['projection_sha256'], sha(PROJECTOR.read_bytes()))
        with TemporaryDirectory(prefix='lab-footnote-transfer-') as scratch:
            ledger = Path(scratch) / 'ledger'
            rows = deepcopy(corpus)
            if scenario == 'missing_target':
                rows = [r for r in rows if r['id'] != target_id]
            if scenario == 'duplicate_target':
                target, = (r for r in rows if r['id'] == target_id)
                rows.append(dict(target, id='duplicate-' + target_id))
            sources = prepare(ledger, rows, [])
            if scenario == 'withdraw_target':
                withdraw(ledger, target_id, when='2026-11-30T00:00Z')
            entry = {'mapper_stop': None, 'native_reached': False,
                     'live_source': {k: sources[ident][k] for k in ('path', 'revision', 'body_sha256')}}
            report[case['id']] = entry
            traced = []
            project = mapper.projection

            def observe(raw, pin, path):
                text = project(raw, pin, path)
                if mapper.TRACE.search(text):
                    traced.append(text)
                return text

            try:
                with patch.object(mapper, 'projection', observe):
                    receipt = mapper.make_receipt(volume, pin, PROJECTOR, chosen['text'], ledger,
                                                  case['question'], PROFILE)
                entry['receipt'] = receipt
            except mapper.Rejected as exc:
                entry['mapper_stop'] = str(exc)
            except Exception as exc:
                entry['error'] = {'stage': 'importer', 'detail': repr(exc)}
            entry['trace'] = projection_trace(mapper, chosen['text'], traced)
            if 'receipt' not in entry:
                continue

            approved = encode(receipt)
            payload = approved
            if scenario == 'swap_receipt':
                tampered = deepcopy(receipt)
                selected, = (note for note in tampered['notes'] if note['n'] == case['note'])
                other = next(note for note in tampered['notes'] if note['n'] != case['note'])
                for field in ('n', 'xml_id'):
                    selected[field], other[field] = other[field], selected[field]
                payload = encode(tampered)
                entry['swap_evidence'] = {
                    'approved_receipt_sha256': sha(approved), 'supplied_receipt_sha256': sha(payload),
                    'canonical_body_sha256': sha(chosen['text'].encode()),
                    'body_byte_identical': sources[ident]['body'].encode() == chosen['text'].encode(),
                }
            original = volume[pin.fragment_start:pin.fragment_end]
            entry['native_reached'] = True
            try:
                answer = answer_query(ledger, case['question'], PROFILE, **BOUNDS,
                                      editorial_import=PinnedAnnotationImport(payload, sha(approved), original)).contract
                entry['answer'] = answer
                entry['exact_citations'] = all(valid(c, sources) for c in citations(answer))
            except Exception as exc:
                entry['error'] = {'stage': 'native', 'detail': repr(exc)}
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('volume', type=Path)
    ap.add_argument('operator', type=Path)
    ap.add_argument('output', type=Path)
    args = ap.parse_args()
    assert not (args.operator / 'key.json').exists()
    result = run(args.volume.read_bytes(), args.operator)
    with args.output.open('x', encoding='utf8') as out:
        json.dump(result, out, indent=2, ensure_ascii=False)
        out.write('\n')


if __name__ == '__main__':
    main()
