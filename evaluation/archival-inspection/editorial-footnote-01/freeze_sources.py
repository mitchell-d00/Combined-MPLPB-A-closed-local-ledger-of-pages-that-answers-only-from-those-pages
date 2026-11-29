"""Freeze exact publisher spans and the unchanged canonical projection."""
import argparse
import importlib.util
from pathlib import Path
import re
import sys
from xml.parsers import expat


def load_projector(path):
    spec = importlib.util.spec_from_file_location('frus_project', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def notes(raw, volume_start, text, sha):
    parser = expat.ParserCreate()
    current = None
    result = []

    def start(tag, attrs):
        nonlocal current
        offset = parser.CurrentByteIndex
        if tag == 'note':
            if current is not None:
                raise ValueError('Nested notes are outside the frozen packet')
            end = raw.index(b'>', offset) + 1
            current = {'n': attrs['n'], 'xml_id': attrs['xml:id'],
                       'start': offset, 'marker': [offset, end], 'refs': []}
        if tag == 'ref' and current is not None:
            current['refs'].append({'target': attrs['target'], 'start': offset})

    def end(tag):
        nonlocal current
        offset = parser.CurrentByteIndex
        if tag == 'ref' and current is not None:
            current['refs'][-1]['end'] = raw.index(b'>', offset) + 1
        if tag == 'note' and current is not None:
            current['end'] = raw.index(b'>', offset) + 1
            result.append(current)
            current = None

    def span(start, end):
        return {'volume_bytes': [volume_start + start, volume_start + end],
                'sha256': sha(raw[start:end])}

    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.Parse(raw, True)
    lines = list(re.finditer(r'^Editorial note: .+$', text, re.M))
    if len(lines) != len(result):
        raise ValueError('Unexpected original or projected note count')
    output = []
    for note, line in zip(result, lines, strict=True):
        output.append({'n': note['n'], 'xml_id': note['xml_id'],
                       'original_marker': span(*note['marker']),
                       'original_note': span(note['start'], note['end']),
                       'original_references': [
                           dict(span(ref['start'], ref['end']), target=ref['target'])
                           for ref in note['refs']
                       ],
                       'canonical_characters': list(line.span()),
                       'canonical_text': line[0]})
    assert [(row['n'], [ref['target'] for ref in row['original_references']])
            for row in output] == [('1', []), ('2', ['#d20']), ('3', ['#d22'])]
    assert output[1]['canonical_text'] == 'Editorial note: See Document 20.'
    assert output[2]['canonical_text'] == 'Editorial note: See Document 22.'
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', type=Path)
    parser.add_argument('license', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    lab = Path(__file__).resolve().parent
    project = load_projector(lab.parent / 'frus-correspondence-01/project.py')
    project.IDS = {'d20', 'd21', 'd22'}
    project.URL = ('https://raw.githubusercontent.com/HistoryAtState/frus/'
                   + project.PIN + '/volumes/frus1964-68v03.xml')
    project.RECORD = 'https://history.state.gov/historicaldocuments/frus1964-68v03/'
    raw = args.volume.read_bytes()
    project.project(raw, args.output)
    (args.output / 'sources/publisher-license.log').write_bytes(args.license.read_bytes())
    import json
    manifest = json.loads((args.output / 'source-map.json').read_bytes())
    corpus = json.loads((args.output / 'corpus.json').read_bytes())
    records = {row['id']: row for row in corpus['sources']}
    source = next(row for row in manifest['sources'] if row['id'] == 'd21')
    project.save(args.output / 'note-spans.json', {
        'method': 'Expat byte coordinates and manual audit of exact projected notes; evaluator sidecar only',
        'projector_sha256': project.sha(Path(project.__file__).read_bytes()),
        'source': source['id'], 'volume_sha256': manifest['volume_sha256'],
        'notes': notes((args.output / source['file']).read_bytes(),
                       source['volume_byte_start'], records['d21']['text'], project.sha),
        'canonical_headings': {ident: [0, len(row['text'].splitlines()[0]),
                                      row['text'].splitlines()[0]]
                               for ident, row in records.items()},
    })


if __name__ == '__main__':
    main()
