"""Verify an explicit editorial pointer in one numbered FRUS edition."""
from itertools import islice
import re

from . import documentary_reference_index
from .documentary_response import _DAY, _HEADER as _MEMO_HEADING, _MAX_CHARS, _MAX_LINES, _named_writer
from .documentary_verify import _date_value, citation, context_ranges
from .ordinary_questions import editorial_memo_scope
from .passage_admission import Budget
from .source_attribution import unqualified_span


_NUMBER = r'[1-9][0-9]{0,4}'
_REQUESTS = tuple(re.compile(form, re.I) for form in (
    rf'Which document do the editors point to in Document (?P<number>{_NUMBER})\?',
    rf'What document does the editorial note in Document (?P<number>{_NUMBER}) cite\?',
    rf'In Document (?P<number>{_NUMBER}), which document do the editors refer to\?',
))
_ADDRESS = re.compile(
    rf'https://history\.state\.gov/historicaldocuments/'
    rf'(?P<edition>frus[0-9]{{4}}(?:-[0-9]{{2,4}})?v[0-9]{{1,3}}(?:p[0-9]+)?)/d(?P<number>{_NUMBER})'
)
_HEADING = re.compile(rf'(?P<number>{_NUMBER})\. [^\n]{{1,260}}(?=\n|\Z)')
_POINTERS = (
    re.compile(rf'Editorial note: See Document (?P<number>{_NUMBER})\.'),
    re.compile(rf'\[Here follows the text of the (?:letter|memorandum|telegram|report) '
               rf'[^\[\]\n]{{1,600}}, Document (?P<number>{_NUMBER})\.\]'),
)
_NUMBERED_CUE = re.compile(r'\bDocuments? [0-9]+\b')


def _address(record):
    if record.kind != 'page' or record.derived_from or record.fields.get('corrects-field'):
        return None
    return _ADDRESS.fullmatch(record.title)


def _printed_heading(record, body, number, ranges=None):
    heading = _HEADING.match(body)
    if (heading and heading['number'] == number
            and unqualified_span(record, body, *heading.span(), ranges=ranges)):
        return heading
    return None


def _pointer(record, body, ranges):
    cues = [line for line in re.finditer(r'[^\n]+', body)
            if line[0].startswith(('Editorial note: ', '[Here follows '))
            and _NUMBERED_CUE.search(line[0])]
    if len(cues) != 1:
        return None
    line, = cues
    if len(_NUMBERED_CUE.findall(line[0])) != 1 or not unqualified_span(record, body, *line.span(), ranges=ranges):
        return None
    for pattern in _POINTERS:
        if match := pattern.fullmatch(line[0]):
            return match['number'], line.span()
    return None


_MEMO_DATELINE = re.compile(rf"[A-Za-z][A-Za-z .'-]{{1,70}}, (?P<date>{_DAY})\.?")


def _printed_role_matches(label, requested):
    named = re.search(r' \(([^()]+)\)$', label)
    return _named_writer(label, requested) or (named is not None and _named_writer(named[1], requested))


def _matches_memo_scope(record, body, scope, written):
    lines = list(islice(re.finditer(r'[^\n]+', body), 5))
    if len(lines) < 4:
        return False
    heading = _MEMO_HEADING.fullmatch(lines[0][0])
    if heading is None or not heading['number']:
        return False
    if (not _printed_role_matches(heading['writer'], scope['author'])
            or not _printed_role_matches(heading['recipient'], scope['recipient'])):
        return False

    start = 2 if lines[1][0].startswith('Editorial note: Source: ') else 1
    printed = lines[start:start+3]
    if len(printed) != 3 or printed[1][0] != 'SUBJECT' or printed[2][0].casefold() != scope['subject'].casefold():
        return False
    dateline = _MEMO_DATELINE.fullmatch(printed[0][0])
    actual = _date_value(dateline['date']) if dateline else None
    if (not actual or actual['year'] is None
            or any(actual[key] != value for key,value in written.items() if value is not None)):
        return False
    ranges = context_ranges(record)
    return all(unqualified_span(record, body, *line.span(), ranges=ranges)
               for line in (lines[0], *printed))


def _source_candidates(addresses, goal, scope, written):
    if goal is not None:
        return [entry for entry in addresses if entry[2]['number'] == goal['number']]
    matched = [(record, body, address) for record, body, address in addresses
               if _matches_memo_scope(record, body, scope, written)]
    if len(matched) != 1:
        return matched
    title = matched[0][0].title
    return [entry for entry in addresses if entry[0].title == title]


def verify(index, max_passages, max_chars):
    goal = next((m for form in _REQUESTS if (m := form.fullmatch(index.question.strip()))), None)
    scope = editorial_memo_scope(index.question) if goal is None else None
    written = _date_value(scope['written']) if scope else None
    if goal is None and written is None:
        return None

    support = {'scope':'publisher_editorial_reference', 'source_support_claims':0,
               'editorial_stage':'source_verification'}
    result = {'documentary_support':support}
    stop, bodies, routing = documentary_reference_index.reread(
        index, lambda record, _body: _address(record) is not None, _MAX_CHARS, _MAX_LINES)
    support['routing'] = routing
    if stop:
        support['editorial_stage'] = stop
        return 'abstain', 'reference_scan_budget' if stop == 'scan_budget' else 'reference_index_unverified', result
    addresses = [(record, body, _address(record)) for record, body in bodies]
    sources = _source_candidates(addresses, goal, scope, written)
    support['eligible_reference_count'] = len(sources)
    if scope is not None:
        support['source_selector'] = 'printed_memorandum_fields'
    if len(sources) != 1:
        return 'abstain', 'editorial_source_unverified', result
    (source, source_body, address), = sources
    edition = address['edition']
    ranges = context_ranges(source)
    source_heading = _printed_heading(source, source_body, address['number'], ranges)
    if source_heading is None:
        return 'abstain', 'editorial_source_unverified', result

    support['editorial_stage'] = 'pointer_verification'
    pointer = _pointer(source, source_body, ranges)
    if pointer is None:
        return 'abstain', 'editorial_pointer_unverified', result
    target_number, pointer_span = pointer

    support['editorial_stage'] = 'target_verification'
    targets = [(record, body) for record, body, address in addresses
               if address['edition'] == edition and address['number'] == target_number
               and record.path != source.path]
    support['eligible_target_count'] = len(targets)
    if len(targets) != 1:
        return 'abstain', 'editorial_target_unverified', result
    (target, target_body), = targets
    target_heading = _printed_heading(target, target_body, target_number)
    if target_heading is None:
        return 'abstain', 'editorial_target_unverified', result

    spans = [citation(source, source_body, *source_heading.span()),
             citation(source, source_body, *pointer_span),
             citation(target, target_body, *target_heading.span())]
    budget = Budget(index, max_passages, max_chars)
    if not budget.offer(spans, 'exact_editorial_documentary_witnesses'):
        support.update(editorial_stage='display_budget', admission=budget.report())
        return 'abstain', 'reader_budget_exceeded', result
    if not index.unchanged():
        return 'abstain', 'source_changed', {}

    text = f'The editors point to {target_heading[0]}.'
    proposition = {'relation':'publisher_editorial_reference', 'reference_source_id':source.id,
                   'target_source_id':target.id, 'reference_attribution':'publication_editors',
                   'publisher_edition':edition, 'target_document_number':target_number,
                   'historical_truth_independently_verified':False}
    support.update(editorial_stage='proved', source_support_claims=1, admission=budget.report(),
                   final_source_state='unchanged')
    result.update(answer_supported=True, text=text, missing=[],
                  claims=[{'proposition':proposition, 'citations':spans, 'text':text,
                           'source_support_established':True,
                           'qualifiers':['The cited edition records the editorial reference. Delivery, receipt and events remain unverified.']}],
                  sources=[s for s in index.sources if s['path'] in {source.path, target.path}],
                  verification={'structural':True, 'semantic':'bounded_editorial_reference',
                                'truth_verified':False, 'independence_verified':False})
    return 'supported_answer', 'supported_documentary_assertion', result
