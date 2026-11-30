"""Freeze the public-source packet and its separate coordinate oracle."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from selection import NOTE, REF, select


HERE = Path(__file__).resolve().parent
PROJECTOR = HERE.parent / 'frus-correspondence-01/project.py'


def load(path):
    return json.loads(path.read_bytes())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('volumes', type=Path)
    ap.add_argument('packet', type=Path)
    args = ap.parse_args()
    chosen, raw, wrapped, compact = select(args.volumes)
    wrap_id, wrapped_note, pointerless = wrapped
    compact_id, compact_note = compact
    spec = importlib.util.spec_from_file_location('frozen_public_projection', PROJECTOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    volume = chosen.stem
    module.IDS = {wrap_id, wrapped_note['target'], compact_id, compact_note['target']}
    module.URL = (f'https://raw.githubusercontent.com/HistoryAtState/frus/{module.PIN}'
                  f'/volumes/{chosen.name}')
    module.RECORD = f'https://history.state.gov/historicaldocuments/{volume}/'
    operator = args.packet / 'operator'
    grade = args.packet / 'grade'
    grade.mkdir(parents=True)
    module.project(raw, operator)
    source_map = {row['id']: row for row in load(operator / 'source-map.json')['sources']}
    bodies = {row['id']: row['text'] for row in load(operator / 'corpus.json')['sources']}

    def witness(first, last):
        return {'volume_bytes': [first, last], 'sha256': sha256(raw[first:last]).hexdigest()}

    def binding(ident, row):
        origin = source_map[ident]
        offset = origin['volume_byte_start']
        fragment = raw[offset:origin['volume_byte_end']]
        marker_id = f'xml:id="{row["id"]}"'.encode()
        selected, = (m for m in NOTE.finditer(fragment)
                     if marker_id in m[0][:m[0].index(b'>') + 1])
        original_first = offset + selected.start()
        marker_end = original_first + selected[0].index(b'>') + 1
        first = bodies[ident].index(row['display'])
        assert bodies[ident].count(row['display']) == 1
        end = first + len(row['display'])
        references = []
        if row['target']:
            ref, = REF.finditer(selected[1])
            target = row['target']
            pointer = 'Document ' + target[1:]
            at = first + row['display'].index(pointer)
            assert row['display'].count(pointer) == 1
            ref_offset = offset + selected.start(1)
            references.append({
                'target': '#' + target,
                'original_reference': witness(ref_offset + ref.start(), ref_offset + ref.end()),
                'canonical_characters': [at, at + len(pointer)], 'canonical_text': pointer
            })
        return {'n': row['number'], 'xml_id': row['id'],
                'original_marker': witness(original_first, marker_end),
                'original_note': witness(original_first, offset + selected.end()),
                'canonical_characters': [first, end], 'canonical_text': row['display'],
                'references': references}

    cases, expected = [], {}

    def case(ident, source, row, scenario='normal', stage=None, code=None):
        verified = binding(source, row)
        number = row['number']
        query = f'Which document does Footnote {number} in Document {source[1:]} point to?'
        cases.append({'id': ident, 'source_id': source, 'note': number,
                      'question': query, 'scenario': scenario,
                      'target_id': row['target'] if scenario in
                      ('missing_target', 'withdraw_target', 'duplicate_target') else None})
        if stage:
            native = {'note': number, 'stage': stage, 'code': code}
        else:
            ref, = verified['references']
            target = row['target']
            heading = bodies[target].splitlines()[0]
            assert heading.startswith(target[1:] + '. ') and len(heading) <= 260
            native = {'note': number, 'target': target, 'spans': [
                [source, *ref['canonical_characters'], ref['canonical_text']],
                [target, 0, len(heading), heading]]}
        expected[ident] = {'binding': verified, 'native': native, 'boundary': row['wrapped'],
                           'old_stop': 'unmapped_projection' if source == wrap_id else None}

    case('P-WRAP', wrap_id, wrapped_note)
    case('P-COMPACT', compact_id, compact_note)
    case('P-NO-POINTER', wrap_id, pointerless, stage='pointer_verification',
         code='editorial_pointer_unverified')
    case('P-SWAP', compact_id, compact_note, 'swap_receipt', 'note_binding', 'editorial_mapping_unverified')
    for case_id, scenario in (('P-MISSING', 'missing_target'), ('P-WITHDRAWN', 'withdraw_target'),
                              ('P-DUPLICATE', 'duplicate_target')):
        case(case_id, wrap_id, wrapped_note, scenario, 'target_verification', 'editorial_target_unverified')
    module.save(operator / 'cases.json', cases)
    module.save(grade / 'key.json', expected)
    module.save(operator / 'selection.json', {
        'policy': 'First eligible wrapped and compact pair, ascending pinned volume name and document order.',
        'thread': 'Al comment 7283256809', 'frozen_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
    })
    print(f'{len(cases)} cases frozen at source {chosen.name} sha256 {sha256(raw).hexdigest()}')


if __name__ == '__main__':
    main()
