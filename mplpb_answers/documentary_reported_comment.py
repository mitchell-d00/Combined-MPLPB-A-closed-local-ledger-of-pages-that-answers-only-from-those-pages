"""Verify an attributed comment reference against an earlier eligible memorandum."""

from datetime import date
import re

from .body_text import body_text
from .documentary_response import (
    _DAY, _MAX_CHARS, _MAX_LINES, _NAME, _citations, _document, _named_writer,
    _response, _same_date,
)
from .documentary_subject import _RECIPIENT, _declares_writer
from .documentary_verify import _date_value, citation, source_question
from .passage_admission import Budget
from .source_attribution import unqualified_span


_ASK = rf"does (?P<reporter>{_NAME}) identify as (?P<writer>{_NAME})[’']s comments to the President\?"
_REQUESTS = tuple(re.compile(form, re.I) for form in (
    rf'Which (?P<day>{_DAY}) memorandum {_ASK}',
    rf'Which memorandum dated (?P<day>{_DAY}) {_ASK}',
))
_REFERENCE = re.compile(
    rf"(?:\A|(?<=\n)|(?<=\. ))On (?P<day>{_DAY}) (?P<writer>{_NAME}) commented to "
    rf"the President on (?P<subject_author>{_NAME})[’']s memorandum"
    r"(?: \(Tab [A-Z]\))?\.(?=\s|\Z)"
)


def _references(document, writer, requested):
    return [(match, stated) for match in _REFERENCE.finditer(document['body'])
            if match.start() >= document['head'][-1].end()
            and match['writer'].casefold() == writer.casefold()
            and (stated := _date_value(match['day'])) and _same_date(requested, stated)
            and unqualified_span(document['record'], document['body'], *match.span(), ranges=document['ranges'])]


def _target(document, reporter, reference, stated):
    if (not _same_date(stated, document['date'])
            or date(**document['date']) >= date(**reporter['date'])
            or not _named_writer(document['header']['writer'], reference['writer'])
            or not _RECIPIENT.fullmatch(document['header']['recipient'])):
        return None
    response = _response(document)
    if response is None:
        return None
    original_reference, _, _, witnesses = response
    author = original_reference['author']
    if not (author.casefold() == reference['subject_author'].casefold()
            or author.split()[-1].casefold() == reference['subject_author'].casefold()):
        return None
    return [line for line in witnesses if not line[0].startswith('Editorial note: ')]


def verify(index, max_passages, max_chars):
    question = source_question(index.question)
    request = next((match for form in _REQUESTS if (match := form.fullmatch(question))), None)
    day = _date_value(request['day']) if request else None
    if not day:
        return None
    support = {'scope': 'documentary_reported_comment_target', 'comment_target_stage': 'reference_verification',
               'source_support_claims': 0}
    result = {'documentary_support': support}
    bodies = [(record, body_text(record.body_html)) for record in index.records]
    if (sum(len(body) for _, body in bodies) > _MAX_CHARS
            or sum(body.count('\n') + 1 for _, body in bodies) > _MAX_LINES):
        support['comment_target_stage'] = 'scan_budget'
        return 'abstain', 'reference_scan_budget', result
    documents = [doc for record, body in bodies if (doc := _document(record, body))]
    reporters = [doc for doc in documents if _declares_writer(doc['header']['writer'], request['reporter'])]
    support['eligible_reference_count'] = len(reporters)
    if len(reporters) != 1:
        return 'abstain', 'documentary_comment_reference_unverified', result
    reporter = reporters[0]
    references = _references(reporter, request['writer'], day)
    if len(references) != 1:
        return 'abstain', 'documentary_comment_reference_unverified', result
    reference, stated = references[0]
    support['comment_target_stage'] = 'target_verification'
    targets = [(doc, evidence) for doc in documents
               if doc['record'].path != reporter['record'].path
               and _same_date(day, doc['date'])
               and (evidence := _target(doc, reporter, reference, stated))]
    support['eligible_target_count'] = len(targets)
    if len(targets) != 1:
        return 'abstain', 'documentary_comment_target_unverified', result
    target, evidence = targets[0]
    spans = _citations(reporter, [[line] for line in reporter['head']])
    spans.append(citation(reporter['record'], reporter['body'], *reference.span()))
    spans.extend(_citations(target, [[line] for line in target['head'] + evidence]))
    budget = Budget(index, max_passages, max_chars)
    if not budget.offer(spans, 'exact_reported_comment_reference'):
        support['comment_target_stage'] = 'display_budget'
        return 'abstain', 'reader_budget_exceeded', result
    support.update(comment_target_stage='proved', source_support_claims=1, admission=budget.report())
    written = date(**target['date']).isoformat()
    proposition = {'relation': 'documentary_reported_comment_target',
                   'reference_source_id': reporter['record'].id, 'target_source_id': target['record'].id,
                   'target_date': written, 'reported_comment_writer': reference['writer'],
                   'reported_addressee': 'the President', 'referenced_memorandum_writer': reference['subject_author'],
                   'historical_truth_independently_verified': False}
    text = (f"The account identifies {reference['writer']}’s memorandum of {written} to the President "
            f"commenting on {reference['subject_author']}’s memorandum.")
    result.update(answer_supported=True, text=text, missing=[],
                  claims=[{'text': text, 'citations': spans, 'proposition': proposition,
                           'source_support_established': True,
                           'qualifiers': ['Reported documentary identification. Delivery, receipt, agreement and execution remain unresolved.']}],
                  sources=[source for source in index.sources
                           if source['path'] in {reporter['record'].path, target['record'].path}],
                  verification={'structural': True, 'semantic': 'bounded_reported_comment_reference',
                                'truth_verified': False, 'independence_verified': False})
    return 'supported_answer', 'supported_documentary_assertion', result
