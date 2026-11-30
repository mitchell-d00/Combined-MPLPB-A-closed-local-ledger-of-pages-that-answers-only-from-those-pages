"""Run frozen mapping checks on an isolated copy of the unchanged ledger import."""
import argparse
from copy import deepcopy
from dataclasses import replace
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter

from mplpb_combined.ledger import withdraw

from frozen_cases import CASES, alternatives
from mapper import Rejected, SourcePin, make_receipt, projection, sha, verified_note


def read(path):
    return json.loads(path.read_bytes())


def run(volume, packet, deps):
    here = Path(__file__).resolve().parent
    prior = here.parent / 'editorial-footnote-01'
    projector = here.parent / 'frus-correspondence-01/project.py'
    freeze = read(here / 'FREEZE.json')
    source_map = read(prior / 'source-map.json')
    source, = (row for row in source_map['sources'] if row['id'] == 'd21')
    body_bytes = (here / 'd21-imported.txt').read_bytes()
    raw = (prior / source['file']).read_bytes()
    corpus_path = packet / 'corpus.json'
    assert sha(corpus_path.read_bytes()) == freeze['comparison_inputs']['packets/corpus.json']
    assert sha(body_bytes) == freeze['frozen_body_sha256']
    assert sha(volume) == freeze['volume_sha256']
    assert sha((prior / 'source-map.json').read_bytes()) == freeze['source_map_sha256']
    assert sha(raw) == freeze['source_fragments']['d21']
    variants = alternatives(volume, raw, source['volume_byte_start'])
    assert {case: sha(value) for case, value in variants.items()} == freeze['frozen_variants']

    sys.path.insert(0, str(deps))
    from run_tier import PROFILE, prepare

    assert PROFILE.name == freeze['profile']
    pin = SourcePin('frus1964-68v03', freeze['publisher'], source['id'], source['url'],
                    source_map['volume_url'], freeze['volume_sha256'], source['volume_byte_start'],
                    source['volume_byte_end'], source['sha256'], freeze['frozen_body_sha256'],
                    freeze['projector_sha256'])
    body = body_bytes.decode()
    question = 'Inspect the original editorial annotations'
    corpus = read(corpus_path)['sources']
    returns = {}
    with TemporaryDirectory(prefix='ready-footnote-mapping-') as tmp:
        ledger = Path(tmp) / 'ledger'
        records = prepare(ledger, corpus, [])
        finished = perf_counter()
        receipt = make_receipt(volume, pin, projector, body, ledger, question, PROFILE)
        build_seconds = perf_counter() - finished
        swapped = deepcopy(receipt)
        second, third = (note for note in swapped['notes'] if note['n'] in ('2', '3'))
        second['n'], third['n'] = third['n'], second['n']
        second['xml_id'], third['xml_id'] = third['xml_id'], second['xml_id']

        parameters = {
            'N1': {'n': '1', 'xml_id': 'd21fn1'},
            'N2': {},
            'N3': {'n': '3', 'xml_id': 'd21fn3'},
            'MISSING': {'n': '4', 'xml_id': 'd21fn4'},
            'CONFLICT': {'xml_id': 'd21fn3'},
            'SWAP-XML': {'source_bytes': variants['SWAP-XML']},
            'SWAP-MAP': {'provided': swapped},
            'STALE-PROJECTION': {'imported': body + '\nChanged canonical text.'},
            'STALE-ORIGINAL': {'source_bytes': variants['STALE-ORIGINAL']},
            'WITHDRAWN': {},
        }
        for case in ('DUP-N', 'DUP-ID'):
            changed = variants[case]
            fragment = changed[pin.fragment_start:pin.fragment_end]
            variant_pin = replace(pin, volume_sha256=sha(changed), fragment_sha256=sha(fragment))
            parameters[case] = {'source_bytes': changed, 'source_pin': variant_pin}

        def check(n='2', xml_id='d21fn2', source_bytes=volume, source_pin=pin,
                  imported=body, provided=receipt):
            return verified_note(provided, source_bytes, source_pin, projector, imported,
                                 ledger, question, PROFILE, n=n, xml_id=xml_id)

        def projected_unchanged(case):
            return projection(variants[case], pin, projector).encode() == body_bytes

        intact = records['d21']['body'].encode() == body_bytes
        same_swap_body = projected_unchanged('SWAP-XML')
        same_revised_body = projected_unchanged('STALE-ORIGINAL')
        for case, _ in CASES:
            if case == 'WITHDRAWN':
                withdraw(ledger, 'd21', when='2026-11-30T00:00Z')
            began = perf_counter()
            try:
                note = check(**parameters[case])
                row = {'status': 'verified' if note['references'] else 'verified_no_pointer', 'note': note}
            except Rejected as exc:
                row = {'status': str(exc)}
            except Exception as exc:
                row = {'status': 'execution_failure', 'error': repr(exc)}
            row['seconds'] = perf_counter() - began
            returns[case] = row
        return {'cases': returns, 'receipt': receipt, 'receipt_seconds': build_seconds,
                'imported_projection_unchanged': intact and same_revised_body,
                'swap_projection_unchanged': same_swap_body,
                'withdrawal_recorded': returns['WITHDRAWN']['status'] == 'source_ineligible'}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ('volume', 'packet', 'deps', 'output'):
        ap.add_argument(name, type=Path)
    args = ap.parse_args()
    result = run(args.volume.read_bytes(), args.packet, args.deps)
    with args.output.open('x', encoding='utf8') as out:
        json.dump(result, out, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
