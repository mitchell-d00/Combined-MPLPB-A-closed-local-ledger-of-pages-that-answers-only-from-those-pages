"""Compare first mapper receipts and native outcomes to a detached oracle."""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parent
XML_ID = '{http://www.w3.org/XML/1998/namespace}id'
READER_SCORE = ROOT / 'evaluation/archival-inspection/editorial-footnote-ask-01/score.py'


def read(path):
    return json.loads(path.read_bytes())


def digest(raw):
    return sha256(raw).hexdigest()


def span(raw, witness):
    a, b = witness['volume_bytes']
    assert 0 <= a < b <= len(raw)
    selected = raw[a:b]
    assert digest(selected) == witness['sha256']
    return selected


def readback(receipt, case, expected, raw, source, text, live):
    selected, = (note for note in receipt['notes'] if note['n'] == case['note'])
    assert selected == expected
    fragment = {'volume_bytes': [source['volume_byte_start'], source['volume_byte_end']],
                'sha256': source['sha256']}
    assert receipt['original_fragment'] == fragment
    original = span(raw, fragment)
    assert receipt['projection_sha256'] == live['body_sha256'] == digest(text.encode())
    assert receipt['ledger'] == {'source_id': case['source_id'], 'path': live['path'],
                                 'revision': live['revision'], 'profile': 'internal'}
    assert receipt['volume_sha256'] == digest(raw) and receipt['source_url'] == source['url']
    projector = ROOT / 'evaluation/archival-inspection/frus-correspondence-01/project.py'
    assert receipt['projector_sha256'] == digest(projector.read_bytes())
    assert receipt['edition'] == source['url'].split('/')[-2]
    archival = span(raw, selected['original_note'])
    marker = span(raw, selected['original_marker'])
    assert archival in original and archival.startswith(marker)
    node = ElementTree.fromstring(archival)
    assert node.tag == 'note' and node.attrib['n'] == case['note'] and node.attrib[XML_ID] == selected['xml_id']
    a, b = selected['canonical_characters']
    assert text[a:b] == selected['canonical_text']
    assert len(list(node.iter('ref'))) == len(selected['references'])
    for ref in selected['references']:
        original_ref = span(raw, ref['original_reference'])
        assert original_ref in archival and ElementTree.fromstring(original_ref).attrib['target'] == ref['target']
        start, end = ref['canonical_characters']
        assert a <= start < end <= b and text[start:end] == ref['canonical_text']


def summarize(output, key, operator, volume):
    spec = importlib.util.spec_from_file_location('published_reader_score', READER_SCORE)
    prior = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prior)
    source_map = {r['id']: r for r in read(operator / 'source-map.json')['sources']}
    bodies = {r['id']: r['text'] for r in read(operator / 'corpus.json')['sources']}
    cases = {c['id']: c for c in read(operator / 'cases.json')}
    assert set(output) == set(key) == set(cases)
    report = {}
    for ident, row in output.items():
        case, expected = cases[ident], key[ident]
        acceptable = None
        if 'receipt' in row:
            try:
                source = case['source_id']
                readback(row['receipt'], case, expected['binding'], volume,
                         source_map[source], bodies[source], row['live_source'])
                assert row['trace'] == {'exact': True}
                acceptable = True
            except (AssertionError, KeyError, ValueError, ElementTree.ParseError):
                acceptable = False
        stage = row.get('mapper_stop')
        classification = 'stage_not_reached'
        answer = row.get('answer')
        claims = len(answer.get('claims', [])) if answer else 0
        positive = 'target' in expected['native']
        if row.get('error'):
            stage = row['error']['stage']
            classification = 'execution_failure'
        elif answer:
            native = prior.assess({ident: row}, {ident: expected['native']})['cases'][ident]
            stage = native['stage']
            scenario = case['scenario']
            support = answer.get('documentary_support', {})
            if scenario == 'swap_receipt':
                swap = row['swap_evidence']
                control = (swap['body_byte_identical']
                           and swap['canonical_body_sha256'] == row['live_source']['body_sha256']
                           and swap['approved_receipt_sha256'] != swap['supplied_receipt_sha256'])
            elif scenario in ('missing_target', 'withdraw_target', 'duplicate_target'):
                control = support.get('eligible_target_count') == (2 if scenario == 'duplicate_target' else 0)
            else:
                control = True
            if not native['passed'] or acceptable is not True or not control:
                classification = 'unsupported_claim' if claims else ('positive_miss' if positive else 'wrong_withhold')
            else:
                classification = 'exact_positive' if positive else 'expected_withhold'
        elif positive:
            classification = 'positive_miss'
        report[ident] = {'verified_receipt': acceptable, 'mapper_stop': row.get('mapper_stop'),
                         'native_reached': row['native_reached'], 'classification': classification,
                         'stop_stage': stage, 'claims': claims, 'declared_boundary': expected['boundary'],
                         'trace': row.get('trace')}
    counts = {name: sum(row['classification'] == name for row in report.values()) for name in
              ('exact_positive', 'expected_withhold', 'positive_miss', 'unsupported_claim',
               'wrong_withhold', 'stage_not_reached', 'execution_failure')}
    return {'cases': report, 'totals': counts,
            'verified_receipts': sum(row['verified_receipt'] is True for row in report.values()),
            'incorrect_accepted_bindings': sum(row['verified_receipt'] is False for row in report.values()),
            'native_reached': sum(row['native_reached'] for row in report.values())}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for field in ('returns', 'key', 'operator', 'volume', 'score'):
        ap.add_argument(field, type=Path)
    args = ap.parse_args()
    report = summarize(read(args.returns), read(args.key), args.operator, args.volume.read_bytes())
    with args.score.open('x', encoding='utf8') as out:
        json.dump(report, out, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
