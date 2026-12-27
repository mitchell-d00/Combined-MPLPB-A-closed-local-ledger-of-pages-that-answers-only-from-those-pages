"""Shared literal proof helpers; proposals never establish source support."""
import re
from .frames import normalize

def patterns(frame,negative=False):
    base=frame.negative_statement if negative else frame.statement
    result=[base] if base else []
    e=re.escape(frame.entity)
    if frame.relation=='owner':
        result.extend([rf'{e} is '+('not ' if negative else '')+r'owned by (?P<value>.+)',rf'{e} '+('does not belong' if negative else 'belongs')+r' to (?P<value>.+)'])
    if frame.relation == 'opening_time':
        polarity = 'not ' if negative else ''
        result.append(rf'(?:the )?opening time (?:of|for) {e} is {polarity}(?P<value>.+)')
    return result

def unscoped(record,body,start,end):
    from .documentary_verify import context_ranges,quoted_context
    ranges=context_ranges(record,literal_source=True)
    if any(a<end and b>start for a,b in ranges):return False
    if quoted_context(body[:start]):return False
    # A reporting caption can scope a following field block without explicit
    # quote marks. Do not turn its reported fields into the outer source voice.
    reported=re.search(r'(?:^|[.!?]\s+|\n)(?P<caption>[^.!?\n]*\b(?P<report_verb>said|stated|reported|quoted|testified|wrote)\b[^.!?\n]*:)\s*$',body[:start],re.I)
    if reported and not any(a<reported.end('report_verb') and b>reported.start('report_verb') for a,b in ranges):
        return False
    # Recognized restriction heads remain restrictions at any source length.
    # A quoted condition is a different reporting layer, not an outer governor.
    condition=re.search(r'(?:^|[.!?]\s+|\n)(?P<condition>(?:(?:Only\s+)?If|Unless|Provided(?:\s+that)?|Subject\s+to)\b[^.!?]+[.!?]?)\s*$',body[:start],re.I)
    if condition and not any(a<condition.end('condition') and b>condition.start('condition') for a,b in ranges):
        return False
    return True


def opening_fields(frame, record):
    if frame.relation != 'opening_time':
        return None
    return named_fields(frame, record, 'opening time')


_ADMISSION_STATEMENT = re.compile(
    r'^Ticketed visitors are (?P<denial>not )?admitted from '
    r'(?P<value>[0-9]{2}:[0-9]{2} to [0-9]{2}:[0-9]{2})\.?$', re.I | re.M,
)
_ADMISSION_CLOCK = re.compile(r'(?:[01][0-9]|2[0-3]):[0-5][0-9]')


def admission_fields(frame, record):
    """Bind an admission window or category fee to the name in the same body."""
    if frame.relation == 'admission_fee':
        fields = named_fields(frame, record, frame.requested_value + ' admission')
    else:
        fields = None if frame.requested_value else named_fields(frame, record, 'admission hours')
    if fields is not None:
        return fields
    return {'status': 'unsupported', 'spans': [], 'frame': frame.to_dict(),
            'reason': 'No eligible body statement establishes the requested visitor admission.'}


_ADMISSION_FEE = re.compile(
    r'(?P<amount>\$[0-9]+(?:\.[0-9]{2})?)(?: on (?P<days>weekdays|weekends))?\.?', re.I,
)


def _fee_spans(fields, category):
    """Require a single flat fee or one explicit fee for each day class."""
    matches = [_ADMISSION_FEE.fullmatch(field['value']) for field in fields]
    if any(match is None for match in matches):
        return None
    days = [match['days'].lower() if match['days'] else '' for match in matches]
    if days != [''] and (len(days) != 2 or set(days) != {'weekdays', 'weekends'}):
        return None
    return [{'quote': field['quote'], 'value': match['amount'],
             'qualification': f'{category} on {day}' if day else category}
            for field, match, day in zip(fields, matches, days)]


def named_fields(frame, record, label, *, exact_offsets=False):
    """Check one named entity and one explicit, unqualified source field."""

    from .relation_graph import FIELD_LINE,STACKED_LABEL
    from mplpb_combined.ledger import field_name
    from .body_text import body_text
    body=body_text(record.body_html)
    if len(body)>200000:return None
    # Explicit body fields need not be the document's initial header. Inspect
    # every occurrence so a narrative prefix cannot hide competing evidence.
    # This does not grant later fields global record-identity/header authority.
    from .arachne import source_fields
    try:
        fields=source_fields(body)
    except ValueError:
        return None
    names = [f for f in fields if f['field'] == 'name']
    if label == 'admission hours':
        values_for_field = [
            {'value': match['value'].casefold(), 'quote': match[0],
             'body_start': match.start(), 'body_end': match.end(), 'denial': bool(match['denial'])}
            for match in _ADMISSION_STATEMENT.finditer(body)
        ]
    else:
        values_for_field = [f for f in fields if f['field'] == label]
    matching=[f for f in names if normalize(f['value'])==frame.entity]
    # Relevance requires the exact named entity, requested time role and an
    # unqualified source layer. Other entities/roles and purely quoted or
    # conditional blocks do not become blanket counterevidence.
    if (not matching or not values_for_field
        or not any(unscoped(record,body,f['body_start'],f['body_end']) for f in matching)
        or not any(unscoped(record,body,f['body_start'],f['body_end']) for f in values_for_field)):return None
    chosen = names + values_for_field
    def unresolved_fields():
        return {'status':'unsupported','spans':[],'negative_spans':[],'unresolved':True,
                'unresolved_spans':[dict(f,source_id=record.id,path=record.path,hash=record.hash_actual) for f in chosen[:12]],
                'omitted_unresolved_locators':max(0,len(chosen)-12),'frame':frame.to_dict(),
                'reason': f'Relevant {label.replace("opening time", "opening-time")} fields have unresolved entity binding, scope or value.'}
    if ({normalize(f['value']) for f in names}!={frame.entity}
        or any(f.get('stacked_field_suspected') for f in chosen)
        or any(not f.get('complete',True) for f in chosen)
        or any(not unscoped(record,body,f['body_start'],f['body_end']) for f in chosen)):
        return unresolved_fields()
    if label == 'admission hours' and any(f['denial'] for f in values_for_field):
        return unresolved_fields()
    if frame.relation == 'admission_fee':
        spans = _fee_spans(values_for_field, frame.requested_value)
        # The strict citation path locates the first exact occurrence. Withhold
        # if it would point to a different occurrence than the verified line.
        if (spans is None or len(names) != 1
                or any(body.find(field['quote']) != field['body_start'] for field in chosen)):
            return unresolved_fields()
        return {'status': 'supported', 'spans': spans, 'negative_spans': [],
                'answer_spans': [*names, *spans], 'frame': frame.to_dict(),
                'reason': 'Explicit category admission fees and their day conditions checked in the named body.'}
    values = {f['value'] for f in values_for_field}
    if len(values) != 1:
        return {'status': 'conflict', 'spans': [], 'reason': f'Competing explicit {label.replace("opening time", "opening-time")} fields.'}
    value=next(iter(values))
    if label == 'opening time':
        if not re.fullmatch(r'(?:[01]?\d|2[0-3]):[0-5]\d(?: ?(?:am|pm))?\.?', value, re.I):
            return unresolved_fields()
        reason = 'Explicit body name and opening-time fields checked together; no closing time or timezone inferred.'
    elif label == 'admission hours':
        start, end = value.split(' to ')
        if not (_ADMISSION_CLOCK.fullmatch(start) and _ADMISSION_CLOCK.fullmatch(end) and start < end):
            return unresolved_fields()
        reason = 'Explicit ticketed admission window and body name checked together.'
    else:
        if not re.fullmatch(r"[\w][\w ,.'’/-]{0,119}", value) or re.search(
                r'\b(?:if|unless|not|unknown|unspecified|unrecorded|formerly|either|or|maybe|reportedly)\b',
                value, re.I):
            return unresolved_fields()
        reason = 'Explicit body name and location checked together.'
    spans = [dict(f, value=value) if exact_offsets else {'quote': f['quote'], 'value': value}
             for f in chosen]
    if label == 'admission hours':
        for span in spans:
            span['qualification'] = 'ticketed visitors'
    return {'status': 'supported', 'spans': spans, 'negative_spans': [],
            'frame': frame.to_dict(), 'reason': reason}


def contingent_opening_fields(check):
    """A raw field quote must not resolve a contingent natural-time request.

    Use only the typed verifier's exact unresolved opening-time locators.
    Unconditional textual values (for example noon) are not rejected here.
    """
    return bool(check and check.get('unresolved') and any(
        field.get('field') == 'opening time' and re.search(
            r'\b(?:if|unless|provided(?:\s+that)?|subject\s+to|pending)\b',
            field.get('value', ''), re.I)
        for field in check.get('unresolved_spans', [])))
