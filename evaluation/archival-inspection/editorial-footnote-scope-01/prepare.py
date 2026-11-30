"""Seal the new synthetic scope contrasts with an external witness key."""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
PROJECTOR = HERE.parent / 'frus-correspondence-01/project.py'
CASES = (('S-SEPARATE', 'd701'), ('S-GOVERNING', 'd702'), ('S-QUOTED', 'd703'),
         ('S-REPORTED', 'd704'), ('S-AMBIGUOUS', 'd705'), ('S-OPEN-QUOTE', 'd706'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('packet', type=Path)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location('stock_projection', PROJECTOR)
    projector = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(projector)
    projector.IDS = {doc for _, doc in CASES} | {'d720'}
    projector.URL = 'urn:synthetic:editorial-footnote-scope-01'
    projector.RECORD = 'https://history.state.gov/historicaldocuments/frus2088v01/'
    operator = args.packet / 'operator'
    grade = args.packet / 'grade'
    grade.mkdir(parents=True)
    volume = (HERE / 'synthetic.xml').read_bytes()
    projector.project(volume, operator)
    docs = {row['id']: row for row in json.loads((operator / 'source-map.json').read_bytes())['sources']}
    bodies = {row['id']: row['text'] for row in json.loads((operator / 'corpus.json').read_bytes())['sources']}
    heading = '720. Synthetic target source'
    assert bodies['d720'].splitlines()[0] == heading

    def raw(coords):
        a, b = coords
        return {'volume_bytes': [a, b], 'sha256': sha256(volume[a:b]).hexdigest()}

    cases, key = [], {}
    for ident, source in CASES:
        a, b = (docs[source][field] for field in ('volume_byte_start', 'volume_byte_end'))
        marker = f'<note n="1" xml:id="{source}fn1">'.encode()
        match, = re.finditer(re.escape(marker) + rb'(?s:.*?)</note>', volume[a:b])
        start, end = (x + a for x in match.span())
        reference, = re.finditer(rb'<ref target="#d720">Document 720</ref>', volume[start:end])
        lo, hi = (x + start for x in reference.span())
        canonical = 'Editorial note: See Document 720.'
        assert bodies[source].count(canonical) == 1
        first = bodies[source].index(canonical)
        text = 'Document 720'
        offset = first + canonical.index(text)
        binding = {'n': '1', 'xml_id': source+'fn1',
                   'original_marker': raw((start, start + len(marker))),
                   'original_note': raw((start, end)), 'canonical_characters': [first, first+len(canonical)],
                   'canonical_text': canonical, 'references': [
                   {'target': '#d720', 'original_reference': raw((lo,hi)),
                    'canonical_characters': [offset, offset+len(text)], 'canonical_text': text}]}
        if ident == 'S-SEPARATE':
            native = {'note': '1', 'target': 'd720',
                      'spans': [[source, offset, offset+len(text), text], ['d720', 0, len(heading), heading]]}
        else:
            native = {'note': '1', 'stage': 'pointer_verification', 'code': 'editorial_pointer_unverified'}
        cases.append({'id': ident, 'source_id': source, 'note': '1',
                      'question': f'Which document does Footnote 1 in Document {source[1:]} point to?',
                      'scenario': 'normal'})
        key[ident] = {'binding': binding, 'native': native, 'boundary': False}
    projector.save(operator / 'cases.json', cases)
    projector.save(grade / 'key.json', key)


if __name__ == '__main__':
    main()
