"""Lab adapter for publisher-mapped FRUS document pointers."""
from collections import defaultdict
from dataclasses import dataclass, replace
from hashlib import sha256
import json
import re

from mplpb_answers import documentary_reference_index as flat
from mplpb_combined.ledger import Ledger


REF = re.compile(rb"""<ref\s+target=(["'])#d([1-9][0-9]*)\1\s*>\s*Document\s+([1-9][0-9]*)\s*</ref>""")
DOCUMENT = re.compile(r'd[1-9][0-9]*')
ENTRY_LIMIT = 8192


def digest(raw):
    return sha256(raw).hexdigest()


@dataclass(frozen=True)
class Hint:
    kind: str
    identity: tuple
    chunk: str
    keys: tuple


class PublisherReferences:
    def __init__(self, manifest, fragments, imported):
        self.appearances = {
            row['url']: (record['path'], ident, record['revision'])
            for ident, row in manifest['records'].items()
            if (record := imported.get(ident)) is not None
            and record['body_sha256'] == row['projection_sha256']
        }
        self.projections = {row['url']: row['projection_sha256'] for row in manifest['records'].values()}
        self.pointers = []
        collections = {row['url'].rpartition('/')[0] for row in manifest['records'].values()}
        if len(collections) != 1:
            raise ValueError('Publisher map must bind exactly one collection')
        collection, = collections
        for ident, row in manifest['records'].items():
            raw = fragments[ident]
            start = row['volume_byte_start']
            if digest(raw) != row['sha256'] or len(raw) != row['volume_byte_end'] - start:
                raise ValueError(f'Publisher fragment integrity failed for {ident}')
            doc = row['url'].rsplit('/', 1)[1]
            if not DOCUMENT.fullmatch(doc):
                raise ValueError(f'Invalid publisher document identity for {ident}')
            for placed in row['tei_refs']:
                offset = placed['byte_start'] - start
                if not 0 <= offset < len(raw):
                    raise ValueError(f'Publisher reference outside fragment for {ident}')
                matched = REF.match(raw, offset)
                if not matched or matched[2] != matched[3]:
                    continue
                number = matched[2].decode('ascii')
                target = 'd' + number
                if placed['target'] != '#' + target:
                    continue
                self.pointers.append(dict(
                    source=ident, target=target,
                    source_url=row['url'], target_url=collection + '/' + target,
                    source_sha256=row['sha256'], volume_sha256=manifest['volume_sha256'],
                    volume_span=[start + matched.start(), start + matched.end()],
                    tag_sha256=digest(matched[0]), label='Document ' + number,
                    attribution='publisher_markup',
                    location='note_markup' if placed['editorial_note'] else 'body_markup',
                ))

    @classmethod
    def from_packet(cls, path, imported):
        source_map = json.loads((path / 'source-map.json').read_bytes())
        records = {row['id']: row for row in source_map['sources']}
        fragments = {ident: (path / row['file']).read_bytes() for ident, row in records.items()}
        return cls({'records': records, 'volume_sha256': source_map['volume_sha256']}, fragments, imported)

    def _current_appearance(self, identity, url, indexed):
        return (self.appearances.get(url) == identity and identity in indexed
                and indexed[identity][0] == self.projections.get(url))

    def append(self, index, directory, original):
        if not index.unchanged():
            return replace(original, complete=False, entries=()), {'status': 'snapshot_changed', 'pointers': []}
        if not original.complete or original.binding != flat._binding(index):
            return replace(original, complete=False, entries=()), {'status': 'index_coverage', 'pointers': []}
        indexed = {m.identity: (m.projection_sha256, ch.identity) for ch in directory.chunks for m in ch.members}
        by_url = defaultdict(list)
        for rec in index.records:
            by_url[rec.title].append(flat._identity(rec))

        entries = list(original.entries)
        reports = []
        excluded_urls = None
        for pointer in self.pointers:
            source = self.appearances.get(pointer['source_url'])
            target_url = pointer['target_url']
            matches = by_url[target_url]
            if not self._current_appearance(source, pointer['source_url'], indexed):
                outcome = 'stale_or_ineligible_source'
            elif len(matches) > 1:
                outcome = 'ambiguous_target'
            elif not matches:
                if excluded_urls is None:
                    excluded_urls = {rec.title for rec in Ledger(index.root).records
                                     if rec.kind != 'index'}
                outcome = 'ineligible_target' if target_url in excluded_urls else 'dangling_target'
            elif not self._current_appearance(matches[0], target_url, indexed):
                outcome = 'stale_target'
            else:
                outcome = 'resolved'
                target, = matches
                key = (target_url,)
                entries.extend((Hint('reference', source, indexed[source][1], key),
                                Hint('identifier', target, indexed[target][1], key)))
            reports.append(dict(pointer, disposition=outcome,
                                eligible_appearances=[list(x) for x in matches]))

        if len(entries) > ENTRY_LIMIT:
            return replace(original, complete=False, entries=()), {'status': 'entry_budget', 'pointers': reports}
        if not index.unchanged():
            return replace(original, complete=False, entries=()), {'status': 'snapshot_changed', 'pointers': []}
        return replace(original, entries=tuple(entries)), {'status': 'current', 'pointers': reports}
