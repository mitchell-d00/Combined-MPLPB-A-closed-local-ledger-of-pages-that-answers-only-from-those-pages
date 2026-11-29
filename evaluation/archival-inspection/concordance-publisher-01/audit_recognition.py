"""Audit retained pointer returns against original XML without changing grades."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_bytes())


def audit(packet, returns):
    source_map = read(packet / 'source-map.json')
    sources = {row['id']: row for row in source_map['sources']}
    key = read(ROOT / 'recognition/expectations.json')
    focal = key['pointer']
    outcomes = {}
    extra = {}
    for scenario, row in returns['scenarios'].items():
        focus = []
        for pointer in row['pointers']:
            source = sources[pointer['source']]
            raw = (packet / source['file']).read_bytes()
            start, end = pointer['volume_span']
            assert source['volume_byte_start'] <= start < end <= source['volume_byte_end']
            assert sha256(raw).hexdigest() == source['sha256'] == pointer['source_sha256']
            assert source_map['volume_sha256'] == pointer['volume_sha256']
            ref = next(r for r in source['tei_refs'] if r['byte_start'] == start)
            span = raw[start-source['volume_byte_start']:end-source['volume_byte_start']]
            assert sha256(span).hexdigest() == pointer['tag_sha256']
            node = ElementTree.fromstring(span)
            assert node.tag == 'ref'
            assert node.attrib['target'] == ref['target'] == '#' + pointer['target']
            assert ' '.join(''.join(node.itertext()).split()) == pointer['label']
            assert pointer['attribution'] == 'publisher_markup'
            assert pointer['location'] == ('note_markup' if ref['editorial_note'] else 'body_markup')
            if all(pointer.get(k) == v for k, v in focal.items()):
                focus.append(pointer['disposition'])
                assert len(pointer['eligible_appearances']) == key['candidate_counts'][scenario]
            else:
                assert pointer['disposition'] != 'resolved'
                extra.setdefault((pointer['source'], pointer['target'], start), set()).add(pointer['disposition'])
        assert focus == [key['stages'][scenario]]
        outcomes[scenario] = dict(focal_disposition=focus[0], verified_tags=len(row['pointers']),
                                 usable_hints=row['usable'])
    return dict(focal_byte_and_stage_checks=outcomes, extra_verified_tags=[
        dict(source=source, target=target, volume_start=start, observed_states=sorted(states))
        for (source,target,start),states in sorted(extra.items())],
        cached_snapshot=returns['cached_snapshot'], original_frozen_grade_retained=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('packet', type=Path)
    cli.add_argument('first_returns', type=Path)
    cli.add_argument('report', type=Path)
    args = cli.parse_args()
    output = audit(args.packet, read(args.first_returns))
    with args.report.open('x') as stream:
        json.dump(output, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
