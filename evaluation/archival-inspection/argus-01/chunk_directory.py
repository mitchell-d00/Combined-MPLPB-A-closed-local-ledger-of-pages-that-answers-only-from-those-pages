"""Lab-only directory for exact-snapshot intact-document chunk lookup."""

from dataclasses import dataclass
from hashlib import sha256
from itertools import islice
import re

from mplpb_answers import documentary_reference_index as flat
from mplpb_answers.documentary_response import _heading


_CHUNK_CHARACTERS = 32_768
_MAX_VISITS = 512


@dataclass(frozen=True)
class Member:
    identity: tuple
    characters: int
    projection_sha256: str
    features: tuple


@dataclass(frozen=True)
class Chunk:
    identity: str
    digest: str
    complete: bool
    members: tuple
    keys: tuple


@dataclass(frozen=True)
class Directory:
    binding: tuple
    complete: bool
    expected_chunks: tuple
    chunks: tuple
    counts: dict


def _digest(value):
    return sha256(repr(value).encode()).hexdigest()


def _keys(members):
    return tuple(member.features for member in members if member.features)


def _seal(members, keys):
    return _digest((members, keys))


def _chunk(members):
    items = tuple(members)
    keys = _keys(items)
    return Chunk(_digest(tuple(member.identity for member in items)), _seal(items, keys), True, items, keys)


def _features(record, body):
    first = list(islice(re.finditer(r'[^\n]+', body), 3))
    heading = _heading(record, first)
    if heading is None:
        if len(body) > _CHUNK_CHARACTERS:
            return ('oversize-uncertain',)
        return ()
    header, date, _ = heading
    return header['writer'], header['recipient'], header['number'], tuple(date.items())


def build(index):
    binding = flat._binding(index)
    counts = {'eligible_records': len(index.records), 'classified_records': 0,
              'input_html_characters': 0, 'canonical_characters': 0,
              'candidate_records': 0, 'chunk_headers': 0}
    if len(index.records) > flat._MAX_RECORDS:
        return Directory(binding, False, (), (), counts)
    chunks = []
    pending = []
    chunk_size = 0
    for record in index.records:
        if counts['input_html_characters'] + len(record.body_html) > flat._MAX_HTML:
            break
        counts['input_html_characters'] += len(record.body_html)
        body = flat.body_text(record.body_html)
        counts['canonical_characters'] += len(body)
        if counts['canonical_characters'] > flat._MAX_CANONICAL:
            break
        if pending and chunk_size + len(body) > _CHUNK_CHARACTERS:
            chunks.append(_chunk(pending))
            pending = []
            chunk_size = 0
        features = _features(record, body)
        pending.append(Member(flat._identity(record), len(body), sha256(body.encode()).hexdigest(), features))
        chunk_size += len(body)
        counts['classified_records'] += 1
        counts['candidate_records'] += bool(features)
    if pending:
        chunks.append(_chunk(pending))
    counts['chunk_headers'] = len(chunks)
    identities = tuple((chunk.identity, chunk.digest) for chunk in chunks)
    return Directory(binding, counts['classified_records']==len(index.records), identities, tuple(chunks), counts)


def resolve(index, directory, *, max_chunks=None):
    visits = _MAX_VISITS if max_chunks is None else min(max_chunks, _MAX_VISITS)
    stats = {**directory.counts, 'headers_checked': 0, 'candidate_chunks': 0}
    binding = flat._binding(index)

    def invalid():
        # The existing flat verifier rejects failed coverage before rereading.
        return flat.ReferenceCensus(('argus_incomplete',), (), stats)

    current = tuple((chunk.identity, chunk.digest) for chunk in directory.chunks)
    if (directory.binding != binding or not directory.complete
            or current != directory.expected_chunks or len(current) > visits):
        return invalid()

    records = []
    for chunk in directory.chunks:
        stats['headers_checked'] += 1
        if not chunk.complete or _seal(chunk.members, chunk.keys) != chunk.digest:
            return invalid()
        stats['candidate_chunks'] += bool(chunk.keys)
        records.extend((member.identity, bool(member.features)) for member in chunk.members)
    return flat.ReferenceCensus(binding, tuple(records), stats)
