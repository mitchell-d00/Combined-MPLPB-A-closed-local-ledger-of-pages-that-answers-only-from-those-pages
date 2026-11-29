"""Verify the printed closing clock time of a dated conversation."""

from datetime import date
import re

from .body_text import body_text
from .documentary_response import _DAY, _MAX_CHARS, _MAX_LINES, _same_date
from .documentary_verify import _date_value, citation, context_ranges, source_question
from .passage_admission import Budget
from .source_attribution import unqualified_span


_PLACE = r"[A-Za-z][A-Za-z .’'-]{1,60}"
_REQUESTS = tuple(re.compile(pattern, re.I) for pattern in (
    rf'(?:At )?what time did the (?P<date>{_DAY}) discussion at (?P<place>{_PLACE}) end\?',
    rf'At what time did the discussion at (?P<place>{_PLACE}) on (?P<date>{_DAY}) end\?',
))
_HEADER = re.compile(r'(?:[0-9]{1,5}\. )?Memorandum of Conversation')
_DATELINE = re.compile(rf'(?P<place>{_PLACE})(?:, {_PLACE})?, (?P<date>{_DAY}), (?P<range>[^\n]+)')
_TIME = r'(?:1[0-2]|[1-9]):[0-5][0-9] (?:a\.m\.|p\.m\.)'
_RANGE = re.compile(rf'(?P<start>{_TIME})\s*[–—-]\s*(?P<end>{_TIME})')


def _minutes(clock):
    hour, rest = clock.split(':')
    minute, period = rest.split()
    return (int(hour) % 12 + (12 if period == 'p.m.' else 0)) * 60 + int(minute)


def _record(record, body, place, day):
    if record.kind != 'page' or record.derived_from or record.fields.get('corrects-field'):
        return None
    lines = list(re.finditer(r'[^\n]+', body))
    if len(lines) < 2 or not _HEADER.fullmatch(lines[0][0]):
        return None
    dateline = lines[2] if lines[1][0].startswith('Editorial note: Source: ') and len(lines) > 2 else lines[1]
    printed = _DATELINE.fullmatch(dateline[0])
    if not printed or printed['place'].casefold() != place.casefold():
        return None
    written = _date_value(printed['date'])
    if not written or not written['year'] or not _same_date(day, written):
        return None
    return lines[0], dateline, printed, written


def verify(index, max_passages, max_chars):
    question = source_question(index.question)
    request = next((match for form in _REQUESTS if (match := form.fullmatch(question))), None)
    day = _date_value(request['date']) if request else None
    if not day:
        return None
    stage = {'scope': 'documentary_conversation_end', 'conversation_end_stage': 'record_verification',
             'source_support_claims': 0}
    result = {'documentary_support': stage}
    bodies = [(record, body_text(record.body_html)) for record in index.records]
    if (sum(len(body) for _, body in bodies) > _MAX_CHARS
            or sum(body.count('\n') + 1 for _, body in bodies) > _MAX_LINES):
        stage['conversation_end_stage'] = 'scan_budget'
        return 'abstain', 'reference_scan_budget', result
    candidates = [(record, body, proof) for record, body in bodies
                  if (proof := _record(record, body, request['place'], day))]
    stage['eligible_record_count'] = len(candidates)
    if len(candidates) != 1:
        kind = 'conflict' if candidates else 'abstain'
        return kind, 'documentary_conversation_end_unverified', result
    record, body, (header, dateline, printed, written) = candidates[0]
    clocks = _RANGE.fullmatch(printed['range'])
    ranges = context_ranges(record)
    if (not clocks or _minutes(clocks['start']) >= _minutes(clocks['end'])
            or not all(unqualified_span(record, body, *line.span(), ranges=ranges)
                       for line in (header, dateline))):
        return 'abstain', 'documentary_conversation_end_unverified', result
    spans = [citation(record, body, *line.span()) for line in (header, dateline)]
    budget = Budget(index, max_passages, max_chars)
    if not budget.offer(spans, 'documentary_conversation_range'):
        stage['conversation_end_stage'] = 'display_budget'
        return 'abstain', 'reader_budget_exceeded', result
    stage.update(conversation_end_stage='proved', source_support_claims=1, admission=budget.report())
    text = f"The memorandum lists the conversation at {printed['place']} as ending at {clocks['end']}"
    proposition = {'relation': 'documentary_conversation_end', 'place': printed['place'],
                   'date': date(**written).isoformat(), 'start_time': clocks['start'],
                   'end_time': clocks['end'], 'historical_truth_independently_verified': False}
    result.update(answer_supported=True, text=text, missing=[],
                  claims=[{'text': text, 'citations': spans, 'proposition': proposition,
                           'source_support_established': True,
                           'qualifiers': ['Printed conversation time range; independent event timing unverified.']}],
                  sources=[source for source in index.sources if source['path'] == record.path],
                  verification={'structural': True, 'semantic': 'bounded_conversation_time_range',
                                'truth_verified': False, 'independence_verified': False})
    return 'supported_answer', 'supported_documentary_assertion', result
