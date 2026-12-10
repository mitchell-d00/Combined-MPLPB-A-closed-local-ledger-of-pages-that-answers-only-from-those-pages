"""Bound references to possible native memoranda within the full eligible snapshot."""
from mplpb_combined.compat import strict_zip

from dataclasses import dataclass

from .body_text import body_text


_MAX_RECORDS = 2048
_MAX_HTML = 8_000_000
_MAX_CANONICAL = 6_000_000


def _binding(index):
    return (str(index.root), index.question, index.profile, index.gate.corpus_snapshot,
            index.gate.policy.get('settings_hash'))


def _identity(record):
    return record.path, record.id, record.hash_actual


@dataclass(frozen=True)
class ReferenceCensus:
    binding: tuple
    records: tuple
    counts: dict


def build(index, could_be_document):
    """Classify each appearance using only necessary native heading conditions."""
    records = []
    counts = {'eligible_records': len(index.records), 'classified_records': 0,
              'input_html_characters': 0, 'canonical_characters': 0,
              'candidate_records': 0}
    binding = _binding(index)
    if len(index.records) > _MAX_RECORDS:
        return ReferenceCensus(binding, (), counts)
    for record in index.records:
        if counts['input_html_characters'] + len(record.body_html) > _MAX_HTML:
            break
        counts['input_html_characters'] += len(record.body_html)
        body = body_text(record.body_html)
        counts['canonical_characters'] += len(body)
        if counts['canonical_characters'] > _MAX_CANONICAL:
            break
        candidate = could_be_document(record, body)
        records.append((_identity(record), candidate))
        counts['candidate_records'] += candidate
    counts['classified_records'] = len(records)
    return ReferenceCensus(binding, tuple(records), counts)


def reread(index, could_be_document, max_chars, max_lines):
    """Return exact bodies only when both coverage and the proof budget hold."""
    census = build(index, could_be_document)
    report = {**census.counts, 'eligible_snapshot': index.gate.corpus_snapshot,
              'max_records': _MAX_RECORDS, 'max_html_characters': _MAX_HTML,
              'max_canonical_characters': _MAX_CANONICAL,
              'candidate_characters': 0, 'candidate_lines': 0}
    if (census.binding != _binding(index)
            or tuple(key for key, _ in census.records) != tuple(map(_identity, index.records))):
        return 'index_coverage', (), report

    bodies = []
    for record, (_, candidate) in strict_zip(index.records, census.records):
        if not candidate:
            continue
        body = body_text(record.body_html)
        report['candidate_characters'] += len(body)
        report['candidate_lines'] += body.count('\n') + 1
        if report['candidate_characters'] > max_chars or report['candidate_lines'] > max_lines:
            return 'scan_budget', (), report
        bodies.append((record, body))
    return None, bodies, report
