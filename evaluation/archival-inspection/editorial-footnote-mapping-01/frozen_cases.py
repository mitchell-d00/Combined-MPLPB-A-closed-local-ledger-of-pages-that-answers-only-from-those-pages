"""Frozen synthetic variations of the immutable authentic fragment."""
from hashlib import sha256
from pathlib import Path
import sys


CASES = (
    ('N2', 'verified'),
    ('N3', 'verified'),
    ('N1', 'verified_no_pointer'),
    ('MISSING', 'unknown_locator'),
    ('CONFLICT', 'locator_conflict'),
    ('DUP-N', 'duplicate_number'),
    ('DUP-ID', 'duplicate_xml_id'),
    ('SWAP-XML', 'original_revision_mismatch'),
    ('SWAP-MAP', 'receipt_mismatch'),
    ('STALE-PROJECTION', 'projection_revision_mismatch'),
    ('STALE-ORIGINAL', 'original_revision_mismatch'),
    ('WITHDRAWN', 'source_ineligible'),
)


def alternatives(volume, source, offset):
    """Mutate only the XML document containing the frozen witnesses."""
    if volume[offset:offset + len(source)] != source:
        raise ValueError('Original fragment must match the publisher volume')
    first = b'<note n="2" xml:id="d21fn2">'
    second = b'<note n="3"\n                                xml:id="d21fn3">'
    if source.count(first) != 1 or source.count(second) != 1:
        raise ValueError('Unexpected XML marker in the frozen original')
    swap_first = first.replace(b'n="2"', b'n="3"').replace(b'd21fn2', b'd21fn3')
    swap_second = second.replace(b'n="3"', b'n="2"').replace(b'd21fn3', b'd21fn2')
    variants = {
        'DUP-N': source.replace(first, first.replace(b'n="2"', b'n="3"')),
        'DUP-ID': source.replace(first, first.replace(b'd21fn2', b'd21fn3')),
        'SWAP-XML': source.replace(first, swap_first).replace(second, swap_second),
        'STALE-ORIGINAL': source.replace(first, first.replace(b'n="2" ', b'n="2"  ')),
    }
    return {case: volume[:offset] + value + volume[offset + len(source):]
            for case, value in variants.items()}


if __name__ == '__main__':
    volume, source, start = Path(sys.argv[1]).read_bytes(), Path(sys.argv[2]).read_bytes(), int(sys.argv[3])
    for case, raw in alternatives(volume, source, start).items():
        print(f'{case} {sha256(raw).hexdigest()}')
