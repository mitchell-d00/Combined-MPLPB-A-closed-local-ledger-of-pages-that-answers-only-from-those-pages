"""Recheck an opt-in publisher annotation import against a live original."""
from dataclasses import dataclass
from hashlib import sha256
import json
from xml.etree import ElementTree

from .documentary_response import _MAX_CHARS


_XML_ID = '{http://www.w3.org/XML/1998/namespace}id'
_SCHEMA = 'lab-numbered-annotation-receipt-v1'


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
        return _selected(receipt, original, body, number)
    except (AttributeError, KeyError, TypeError, ValueError, ElementTree.ParseError):
        return None
