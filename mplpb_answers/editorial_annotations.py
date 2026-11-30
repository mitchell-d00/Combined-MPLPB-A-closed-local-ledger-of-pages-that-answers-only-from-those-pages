"""Recheck an opt-in publisher annotation import against a live original."""
from dataclasses import dataclass
from hashlib import sha256
import json
import re
from xml.etree import ElementTree
from xml.parsers import expat

from .documentary_response import _MAX_CHARS
from .documentary_verify import META, quoted_context


_XML_ID = '{http://www.w3.org/XML/1998/namespace}id'
_SCHEMA = 'lab-numbered-annotation-receipt-v1'
_NOTE_OWNERS = {('div', 'p'), ('div', 'list', 'item')}
_SCOPE_ATTRIBUTES = {'ana', 'cert', 'rend', 'rendition', 'role'}
_PAST_MENTION = (r'(?:mentioned|described|cited|offered|presented|noted|explained|discussed|'
                 r'outlined|gave|recorded|reviewed|used|documented)')
_LOCAL_EXAMPLE = tuple(re.compile(pattern, re.I) for pattern in (
    rf'\bas (?:an?|the) (?:[\w-]+ ){{0,2}}(?P<cue>example)\s*,?\s+'
    rf'(?:I|we|he|she|they) {_PAST_MENTION}\b',
    rf'\b(?:I|we|he|she|they) {_PAST_MENTION} (?:an?|one|the|this) '
    rf'(?:[\w-]+ ){{0,2}}(?P<cue>example)\b',
))
_FORWARD_SCOPE = re.compile(r'\b(?:following|below|next|subsequent|rest of|what follows)\b', re.I)


def _digest(raw):
    return sha256(raw).hexdigest()


@dataclass(frozen=True)
class PinnedAnnotationImport:
    """Bytes and an independent approved digest supplied by the trusted import host.

    This value is never created from a user's question or corpus markup. The
    host approves the import receipt after checking the publisher revision
    and full projection. The reader still rechecks selected witnesses.
    """

    receipt: bytes
    approved_receipt_sha256: str
    original_fragment: bytes


def _span(coordinates, length, offset=0):
    a, b = coordinates
    if type(a) is not int or type(b) is not int or not offset <= a < b <= offset + length:
        raise ValueError('Invalid annotation span')
    return a - offset, b - offset


def _original_slice(raw, span, offset):
    start, end = _span(span['volume_bytes'], len(raw), offset)
    witness = raw[start:end]
    if _digest(witness) != span['sha256']:
        raise ValueError('Original witness changed')
    return witness


def _text(node):
    return ' '.join(''.join(node.itertext()).split())


def _selected(receipt, raw, body, number):
    notes = receipt['notes']
    if len({note['n'] for note in notes}) != len(notes) or len({note['xml_id'] for note in notes}) != len(notes):
        return None
    note, = (note for note in notes if note['n'] == number)
    first, _ = receipt['original_fragment']['volume_bytes']
    start, end = _span(note['canonical_characters'], len(body))
    fragment = _original_slice(raw, note['original_note'], first)
    marker = _original_slice(raw, note['original_marker'], first)
    node = ElementTree.fromstring(fragment)
    if (node.tag != 'note' or node.get('n') != number or node.get(_XML_ID) != note['xml_id']
            or not note['xml_id'] or not fragment.startswith(marker)
            or note['original_marker']['volume_bytes'][0] != note['original_note']['volume_bytes'][0]
            or body[start:end] != note['canonical_text']
            or body[start:end] != 'Editorial note: ' + _text(node)):
        return None
    refs = list(node.iter('ref'))
    if len(refs) != len(note['references']) or len(list(node.iter('note'))) != 1:
        return None
    for reference in note['references']:
        lo, hi = _span(reference['canonical_characters'], len(body))
        lo_raw, hi_raw = reference['original_reference']['volume_bytes']
        a_raw, b_raw = note['original_note']['volume_bytes']
        if not start <= lo < hi <= end or not a_raw <= lo_raw < hi_raw <= b_raw:
            return None
        span = _original_slice(raw, reference['original_reference'], first)
        pointer = ElementTree.fromstring(span)
        if (pointer.tag != 'ref' or pointer.get('target') != reference['target']
                or body[lo:hi] != reference['canonical_text'] or body[lo:hi] != _text(pointer)):
            return None
    return note


def _original_scope(raw, at):
    parser = expat.ParserCreate()
    ancestors = []
    paragraphs = []
    plain = None
    owner = None

    def start(tag, attributes):
        nonlocal owner, plain
        offset = parser.CurrentByteIndex
        if offset == at:
            path = tuple(row[0] for row in ancestors)
            if tag != 'note' or path not in _NOTE_OWNERS:
                raise ValueError('Unresolved editorial ownership')
            root = ancestors[0][2]
            if (root.get('type') not in (None, 'document')
                    or root.get('subtype') not in (None, 'historical-document')
                    or root.keys() & _SCOPE_ATTRIBUTES
                    or any(attrs for _, _, attrs in ancestors[1:])
                    or attributes.keys() - {'n', 'xml:id', 'type'}
                    or attributes.get('type') not in (None, 'editorial')):
                raise ValueError('Qualified editorial ownership')
            owner = ancestors[-1][1]

        if tag == 'p' and len(ancestors) == 1 and not attributes:
            plain = []
        elif plain is not None and tag != 'pb':
            # A block with editorial or other nested witnesses is not a plain line.
            plain = None
        ancestors.append((tag, offset, attributes))

    def text(value):
        if plain is not None:
            plain.append(value)

    def end(tag):
        nonlocal plain
        ancestors.pop()
        if tag == 'p' and len(ancestors) == 1 and plain is not None:
            if owner is None:
                paragraphs.append(' '.join(''.join(plain).split()))
            plain = None

    parser.StartElementHandler = start
    parser.CharacterDataHandler = text
    parser.EndElementHandler = end
    parser.Parse(raw, True)
    return owner is not None, paragraphs


def _independent_editorial_scope(raw, body, note, origin):
    start, _ = note['canonical_characters']
    prefix = body[:start]
    if quoted_context(prefix):
        return False
    try:
        valid_owner, paragraphs = _original_scope(raw, note['original_note']['volume_bytes'][0] - origin)
    except (ValueError, expat.ExpatError):
        return False
    if not valid_owner:
        return False
    needed = {m.span() for m in META.finditer(prefix)}
    if not needed:
        return True

    local = set()
    for paragraph in paragraphs:
        if not re.search(r'[.!?][)\]]*\Z', paragraph) or _FORWARD_SCOPE.search(paragraph):
            continue
        first = body.find(paragraph)
        end = first + len(paragraph)
        # Match a complete verified original paragraph against one exact,
        # separate canonical line wholly before the selected note.
        if (first < 0 or end >= start or body[end] != '\n'
                or (first and body[first - 1] != '\n')
                or body.find(paragraph, first + 1) >= 0):
            continue
        for pattern in _LOCAL_EXAMPLE:
            for mention in pattern.finditer(paragraph):
                a, b = mention.span('cue')
                local.add((first + a, first + b))
    return needed <= local


def select(imported, source, body, number, edition, profile):
    """Resolve exactly one numbered annotation and recheck its raw and projected spans."""
    if not isinstance(imported, PinnedAnnotationImport):
        return None
    data, original = imported.receipt, imported.original_fragment
    if (not isinstance(data, bytes) or not isinstance(original, bytes)
            or max(len(data), len(original)) > _MAX_CHARS
            or _digest(data) != imported.approved_receipt_sha256):
        return None
    try:
        receipt = json.loads(data)
        expected = {'source_id': source.id, 'path': source.path, 'revision': source.hash_actual,
                    'profile': profile}
        if (receipt['schema'] != _SCHEMA or receipt['edition'] != edition
                or receipt['source_url'] != source.title or receipt['ledger'] != expected
                or receipt['projection_sha256'] != _digest(body.encode())):
            return None
        fragment = receipt['original_fragment']
        first, last = fragment['volume_bytes']
        if first < 0 or last - first != len(original) or fragment['sha256'] != _digest(original):
            return None
        note = _selected(receipt, original, body, number)
        if note is not None and note['references']:
            note['editorial_scope_verified'] = _independent_editorial_scope(original, body, note, first)
        return note
    except (AttributeError, KeyError, TypeError, ValueError, ElementTree.ParseError):
        return None
