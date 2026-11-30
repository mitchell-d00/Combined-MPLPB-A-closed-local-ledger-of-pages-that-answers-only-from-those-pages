"""Verify an explicit editorial pointer in one numbered FRUS edition."""
import re

from . import documentary_reference_index
from .body_text import body_text
from .documentary_response import _MAX_CHARS, _MAX_LINES
from .documentary_verify import citation, context_ranges
from .passage_admission import Budget
from .source_attribution import unqualified_span


_NUMBER = r'[1-9][0-9]{0,4}'
_REQUESTS = tuple(re.compile(form, re.I) for form in (
    rf'Which document do the editors point to in Document (?P<number>{_NUMBER})\?',
    rf'What document does the editorial note in Document (?P<number>{_NUMBER}) cite\?',
    rf'In Document (?P<number>{_NUMBER}), which document do the editors refer to\?',
))
_FOOTNOTE_REQUESTS = tuple(re.compile(form, re.I) for form in (
    rf'Which document does (?:editorial )?Footnote (?P<note>{_NUMBER}) in Document (?P<number>{_NUMBER}) point to\?',
    rf'In Document (?P<number>{_NUMBER}), which document does (?:editorial )?Footnote (?P<note>{_NUMBER}) cite\?',
    rf'What document is cited by (?:editorial )?Footnote (?P<note>{_NUMBER}) in Document (?P<number>{_NUMBER})\?',
))
_FOOTNOTE_POINTER = re.compile(rf'Editorial note: (?:See )?(?P<pointer>Document (?P<number>{_NUMBER}))\.')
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


def _selected_pointer(record, body, ranges, note):
    if len(note['references']) != 1:
        return None
    ref, = note['references']
    start, end = note['canonical_characters']
    match = _FOOTNOTE_POINTER.fullmatch(body[start:end])
    if (not match or not note.get('editorial_scope_verified')
            or body_text(record.body_html) != body
            or any(a < end and b > start for a, b in ranges)):
        return None
    a, b = match.span('pointer')
    span = [start + a, start + b]
    if ref['target'] == '#d' + match['number'] and ref['canonical_characters'] == span:
        return match['number'], span
    return None


def verify(index, max_passages, max_chars, editorial_import=None):
    question = index.question.strip()
    footnote = next((m for form in _FOOTNOTE_REQUESTS if (m := form.fullmatch(question))), None)
    goal = footnote or next((m for form in _REQUESTS if (m := form.fullmatch(question))), None)
    if goal is None:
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
    sources = [(record, body, address['edition']) for record, body, address in addresses
               if address['number'] == goal['number']]
    support['eligible_reference_count'] = len(sources)
    if len(sources) != 1:
        return 'abstain', 'editorial_source_unverified', result
    (source, source_body, edition), = sources
    ranges = context_ranges(source)
    source_heading = _printed_heading(source, source_body, goal['number'], ranges)
    if source_heading is None:
        return 'abstain', 'editorial_source_unverified', result

    if footnote:
        from .editorial_annotations import select
        support['editorial_stage'] = 'note_binding'
        note = select(editorial_import, source, source_body, footnote['note'], edition, index.profile.name)
        if note is None:
            return 'abstain', 'editorial_mapping_unverified', result
        support['verified_footnote'] = note['n']
        pointer = _selected_pointer(source, source_body, ranges, note)
    else:
        pointer = _pointer(source, source_body, ranges)
    support['editorial_stage'] = 'pointer_verification'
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

    spans = [citation(source, source_body, *pointer_span),
             citation(target, target_body, *target_heading.span())]
    if not footnote:
        spans.insert(0, citation(source, source_body, *source_heading.span()))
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
    if footnote:
        proposition['editorial_footnote_number'] = note['n']
        proposition['editorial_footnote_xml_id'] = note['xml_id']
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
