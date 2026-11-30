"""Read-only lab verification of publisher note identities and exact spans."""
from dataclasses import dataclass
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from xml.parsers import expat

from mplpb_answers.body_text import body_text
from mplpb_answers.passages import PassageIndex


LABEL = 'Editorial note: '
TRACE = re.compile(r'\ue000([0-9]+)\ue001')
TAG = re.compile(rb"""<(?:"[^"]*"|'[^']*'|[^"'<>])*>""")


class Rejected(ValueError):
    """A receipt or requested binding cannot be verified."""


def sha(raw):
    return sha256(raw).hexdigest()


@dataclass(frozen=True)
class SourcePin:
    edition: str
    publisher_revision: str
    source_id: str
    source_url: str
    volume_url: str
    volume_sha256: str
    fragment_start: int
    fragment_end: int
    fragment_sha256: str
    projection_sha256: str
    projector_sha256: str


def projection(raw, pin, projector_path):
    """Run the existing projector without using its output as a new source."""
    if sha(projector_path.read_bytes()) != pin.projector_sha256:
        raise Rejected('projector_revision_mismatch')
    spec = importlib.util.spec_from_file_location('frozen_frus_projection', projector_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if module.PIN != pin.publisher_revision:
        raise Rejected('publisher_revision_mismatch')
    module.IDS = {pin.source_id}
    module.RECORD = pin.source_url.rsplit('/', 1)[0] + '/'
    module.URL = pin.volume_url
    with TemporaryDirectory(prefix='footnote-projection-') as scratch:
        module.project(raw, Path(scratch))
        corpus = json.loads((Path(scratch) / 'corpus.json').read_bytes())
        record, = corpus['sources']
        return record['text']


def original_notes(fragment, volume_start):
    parser = expat.ParserCreate()
    numbers, ids = set(), set()
    notes = []
    note = reference = None
    excluded = 0

    def bounds():
        start = parser.CurrentByteIndex
        match = TAG.match(fragment, start)
        if match is None or match[0].endswith(b'/>'):
            raise Rejected('unmapped_xml_boundary')
        return start, match.end()

    def start(tag, attrs):
        nonlocal note, reference, excluded
        if tag in ('figure', 'graphic'):
            excluded += 1
        if tag == 'note':
            if note is not None:
                raise Rejected('nested_note')
            number, ident = attrs.get('n'), attrs.get('xml:id')
            if not number or not re.fullmatch('[1-9][0-9]*', number) or not ident:
                raise Rejected('invalid_locator')
            if number in numbers:
                raise Rejected('duplicate_number')
            if ident in ids:
                raise Rejected('duplicate_xml_id')
            numbers.add(number)
            ids.add(ident)
            note = {'n': number, 'xml_id': ident, 'marker': bounds(), 'references': []}
        elif tag == 'ref' and note is not None:
            if reference is not None or not attrs.get('target'):
                raise Rejected('unmapped_reference')
            reference = {'start': bounds()[0], 'target': attrs['target']}

    def characters(value):
        if note is None or excluded or not value.strip():
            return
        offset = parser.CurrentByteIndex
        encoded = value.encode()
        if fragment.startswith(encoded, offset):
            first = offset + len(value[:len(value) - len(value.lstrip())].encode())
            last = offset + len(value.rstrip().encode())
        elif value == value.strip() and fragment.startswith(b'&', offset):
            # Expat delivers a decoded character reference separately.
            first = offset
            last = fragment.index(b';', offset) + 1
        else:
            raise Rejected('unmapped_xml_text')
        for owner in (note, reference):
            if owner is not None:
                extent = owner.setdefault('visible', [first, last])
                extent[1] = last

    def end(tag):
        nonlocal note, reference, excluded
        if tag in ('figure', 'graphic'):
            excluded -= 1
        if tag == 'ref' and reference is not None:
            reference['extent'] = reference.pop('start'), bounds()[1]
            note['references'].append(reference)
            reference = None
        elif tag == 'note' and note is not None:
            _, close_end = bounds()
            note['extent'] = note['marker'][0], close_end
            notes.append(note)
            note = None

    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.CharacterDataHandler = characters
    try:
        parser.Parse(fragment, True)
    except expat.ExpatError as exc:
        raise Rejected('unmapped_xml_boundary') from exc
    if not notes:
        raise Rejected('unknown_locator')
    return notes


def trace_coordinates(volume, pin, projector_path, notes, body):
    """Trace parser-selected ranges through the pinned projector, then strip markers."""
    if any(mark.encode() in volume or mark in body for mark in ('\ue000', '\ue001')):
        raise Rejected('unmapped_projection')

    positions = []

    def locate(owner):
        visible = owner.get('visible')
        if visible is None:
            raise Rejected('unmapped_projection')
        first = len(positions)
        positions.extend(pin.fragment_start + offset for offset in visible)
        return first, first + 1

    # Anchors touch visible glyphs so markers cannot separate whitespace
    # that the pinned projector would otherwise collapse in one run.
    for note in notes:
        note['trace'] = locate(note)
        for ref in note['references']:
            ref['trace'] = locate(ref)
    marked = bytearray()
    cursor = 0
    # Multiple markers at a shared byte boundary resolve to one position.
    for offset, number in sorted((offset, number) for number, offset in enumerate(positions)):
        marked.extend(volume[cursor:offset])
        marked.extend(f'\ue000{number}\ue001'.encode())
        cursor = offset
    marked.extend(volume[cursor:])
    projected = projection(bytes(marked), pin, projector_path)

    stripped = []
    coordinates = {}
    cursor = stripped_length = 0
    for marker in TRACE.finditer(projected):
        before = projected[cursor:marker.start()]
        stripped.append(before)
        stripped_length += len(before)
        number = int(marker[1])
        if number in coordinates:
            raise Rejected('unmapped_projection')
        coordinates[number] = stripped_length
        cursor = marker.end()
    stripped.append(projected[cursor:])
    if ''.join(stripped).encode() != body.encode() or set(coordinates) != set(range(len(positions))):
        raise Rejected('unmapped_projection')
    return coordinates


def make_receipt(volume, pin, projector_path, body, ledger, question, profile):
    index = PassageIndex(ledger, question, profile)
    candidates = [r for r in index.records if r.id == pin.source_id and r.title == pin.source_url
                  and r.kind == 'page' and not r.derived_from and not r.fields.get('corrects-field')]
    if len(candidates) != 1:
        raise Rejected('source_ineligible')
    record, = candidates
    original = volume[pin.fragment_start:pin.fragment_end]
    if sha(volume) != pin.volume_sha256 or sha(original) != pin.fragment_sha256:
        raise Rejected('original_revision_mismatch')
    if sha(body.encode()) != pin.projection_sha256 or body_text(record.body_html).encode() != body.encode():
        raise Rejected('projection_revision_mismatch')
    if projection(volume, pin, projector_path).encode() != body.encode():
        raise Rejected('projection_revision_mismatch')

    notes = original_notes(original, pin.fragment_start)
    coordinates = trace_coordinates(volume, pin, projector_path, notes, body)

    def raw_span(pair):
        start, end = pair
        return {'volume_bytes': [pin.fragment_start + start, pin.fragment_start + end],
                'sha256': sha(original[start:end])}

    mapped = []
    for note in notes:
        start, end = (coordinates[pos] for pos in note['trace'])
        begin = start - len(LABEL)
        if begin < 0 or body[begin:start] != LABEL or (begin and body[begin-1] != '\n') or end <= start:
            raise Rejected('unmapped_projection')
        refs = []
        for ref in note['references']:
            lo, hi = (coordinates[pos] for pos in ref['trace'])
            if not start <= lo < hi <= end:
                raise Rejected('unmapped_projection')
            refs.append({'target': ref['target'], 'original_reference': raw_span(ref['extent']),
                         'canonical_characters': [lo, hi], 'canonical_text': body[lo:hi]})
        mapped.append({'n': note['n'], 'xml_id': note['xml_id'], 'original_marker': raw_span(note['marker']),
                       'original_note': raw_span(note['extent']), 'canonical_characters': [begin, end],
                       'canonical_text': body[begin:end], 'references': refs})
    if not index.unchanged():
        raise Rejected('source_changed')
    return {'schema': 'lab-numbered-annotation-receipt-v1', 'edition': pin.edition,
            'publisher_revision': pin.publisher_revision, 'source_url': pin.source_url,
            'volume_url': pin.volume_url, 'volume_sha256': pin.volume_sha256,
            'original_fragment': raw_span((0, len(original))),
            'projector_sha256': pin.projector_sha256, 'projection_sha256': pin.projection_sha256,
            'ledger': {'source_id': record.id, 'path': record.path, 'revision': record.hash_actual,
                       'profile': index.profile.name}, 'notes': mapped}


def verified_note(receipt, volume, pin, projector_path, body, ledger, question, profile, *, n, xml_id):
    """Verify the supplied receipt against live inputs before selecting a note."""
    current = make_receipt(volume, pin, projector_path, body, ledger, question, profile)
    if receipt != current:
        raise Rejected('receipt_mismatch')
    number_hits = [note for note in current['notes'] if note['n'] == n]
    id_hits = [note for note in current['notes'] if note['xml_id'] == xml_id]
    if not number_hits or not id_hits:
        raise Rejected('unknown_locator')
    if number_hits != id_hits:
        raise Rejected('locator_conflict')
    return number_hits[0]
