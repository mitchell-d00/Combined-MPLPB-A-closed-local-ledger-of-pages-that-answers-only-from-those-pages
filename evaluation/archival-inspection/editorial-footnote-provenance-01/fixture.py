"""Regenerate the frozen public synthetic provenance controls."""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECTOR = 'evaluation/archival-inspection/frus-correspondence-01/project.py'
EDITION = 'frus2089v01'
URL = 'urn:synthetic:editorial-footnote-provenance-01'
RECORD = 'https://history.state.gov/historicaldocuments/' + EDITION + '/'


def digest(raw):
    return sha256(raw).hexdigest()


def build(runtime, output):
    raw = (HERE / 'volume.xml').read_bytes()
    changed = raw.replace(b'control label A', b'control label B')
    assert sum(a != b for a, b in zip(raw, changed)) == 1 and len(raw) == len(changed)
    output.mkdir(parents=True)
    (output/'changed-volume.xml').write_bytes(changed)
    answers = {}
    for arm in ('matching', 'wrong-revision'):
        spec = importlib.util.spec_from_file_location('fixture_stock', runtime / PROJECTOR)
        projector = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(projector)
        projector.IDS, projector.URL, projector.RECORD = {'d821', 'd823'}, URL, RECORD
        if arm == 'wrong-revision':
            # Deliberately model the old preparation error in a new public fixture.
            projector.PIN = 'fixture-revision:' + digest(raw)
        folder = output / arm
        projector.project(raw, folder)
        projector.save(folder/'cases.json', [{'id':'P-MATCH','source_id':'d821','note':'1',
                       'question':'Which document does Footnote 1 in Document 821 point to?',
                       'scenario':'normal'}])
        answers[arm] = {row['id']:row['text'] for row in
                        json.loads((folder/'corpus.json').read_bytes())['sources']}
    assert answers['matching'] == answers['wrong-revision']
    canonical = '821. Synthetic provenance source\nThe register closes here.\nEditorial note: See Document 823.'
    assert answers['matching']['d821'] == canonical

    def witness(piece):
        start = raw.index(piece)
        assert raw.count(piece) == 1
        return {'volume_bytes':[start,start+len(piece)],'sha256':digest(piece)}

    marker = b'<note n="1" xml:id="d821fn1">'
    ref = b'<ref target="#d823">Document 823</ref>'
    note = marker + b'See ' + ref + b'.</note>'
    label = 'Editorial note: See Document 823.'
    pointer = 'Document 823'
    a, b = canonical.index(label), canonical.index(pointer)
    heading = '823. Synthetic provenance target'
    key = {'P-MATCH': {'binding': {'n':'1','xml_id':'d821fn1',
                   'original_marker':witness(marker),'original_note':witness(note),
                   'canonical_characters':[a,a+len(label)],'canonical_text':label,'references':[
                       {'target':'#d823','original_reference':witness(ref),
                        'canonical_characters':[b,b+len(pointer)],'canonical_text':pointer}]},
                   'native':{'note':'1','target':'d823','spans':[
                      ['d821',b,b+len(pointer),pointer],['d823',0,len(heading),heading]]},
                   'boundary':False}}
    (output/'key.json').write_text(json.dumps(key,indent=2)+'\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('runtime', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    build(args.runtime, args.output)
