"""Compile bounded reading intents and present independently checked assertions.

The question plan is not evidence. Subject strings never select a special case.
"""
import re
from collections import defaultdict
from .evidence_contract import pin

VERSION = 'reading-comprehension-v2'
NAME = r"[^\W\d_][\w’'\-]*(?:\s+[^\W\d_][\w’'\-]*){0,11}"


def request(question):
    q = ' '.join(question.strip().rstrip('?.').split())
    if not 1 <= len(q) <= 360:
        return None
    projections = [
        ('observers', rf'Who (?:saw|sighted|observed|spotted) (?P<subject>{NAME})'),
        ('reporters', rf'Who reported (?:seeing|sighting|observing) (?P<subject>{NAME})'),
        ('dates', rf'When (?:was|were|has) (?P<subject>{NAME}) (?:been )?(?:seen|sighted|observed|spotted)'),
        ('count_total', rf'How many times (?:has|have) (?P<subject>{NAME}) been (?:seen|sighted|observed|spotted)'),
        ('counts', rf'List reported counts for (?P<subject>{NAME}) by location'),
    ]
    for projection, pattern in projections:
        match = re.fullmatch(pattern, q, re.I)
        if match and not re.search(r'\b(?:and|or|if|unless|not|before|after|except|only)\b', match['subject'], re.I):
            return {'version': VERSION, 'original_question': question,
                    'subject': match['subject'], 'relation': 'observation',
                    'operation': 'source_attributed_inventory', 'projection': projection,
                    'plan_is_evidence': False}
    families = {
        'observation': [
            rf'Where (?:has|have) (?P<subject>{NAME}) been (?:seen|sighted|observed|spotted)',
            rf'Where (?:was|were|is) (?P<subject>{NAME}) (?:reportedly )?(?:seen|sighted|observed|spotted)',
            rf'Which locations have (?:reported )?sightings of (?P<subject>{NAME})',
            rf'List (?:the )?(?:reported )?sightings of (?P<subject>{NAME}) by location with counts and details',
            rf'List (?:the )?(?:reported )?sightings of (?P<subject>{NAME}) by location',
            rf'List (?:the )?(?:reported )?sightings of (?P<subject>{NAME})',
        ],
        'habitation': [
            rf'Where (?:does|do|might|may|could) (?P<subject>{NAME}) (?:live|reside|dwell)',
            rf'What is the habitat of (?P<subject>{NAME})',
            rf"What is (?P<subject>{NAME})[’']s habitat",
            rf'Which habitats are reported for (?P<subject>{NAME})',
        ],
    }
    for relation, patterns in families.items():
        for pattern in patterns:
            match = re.fullmatch(pattern, q, re.I)
            if match:
                subject = match['subject']
                if re.search(r'\b(?:and|or|if|unless|not|before|after|except|only)\b', subject, re.I):
                    return None
                return {'version': VERSION, 'original_question': question,
                        'subject': subject, 'relation': relation,
                        'operation': 'source_attributed_inventory', 'projection': 'locations',
                        'plan_is_evidence': False}
    return None


def verify(root, gate, intent, max_passages, max_chars, profile):
    from .comprehension_verify import check
    code, assertions, unresolved = check(root, gate, intent, max_passages, max_chars, profile)
    if code in {'source_changed', 'comprehension_scan_budget', 'reader_budget_exceeded',
                'correction_scope_unclear', 'no_eligible_sources', 'restricted_or_unavailable'}:
        return code, {'missing': ['A complete current bounded proof was not available.']}
    if not assertions:
        return 'comprehension_not_established', {
            'missing': ['No supported positive statement of the requested relationship was established.'],
            'reading_comprehension': {'version': VERSION, 'relation': intent['relation'],
                'plan': intent, 'assertions': [], 'unresolved_units': unresolved,
                'independent_event_count': None, 'inventory_complete': False}}
    # Equal wording is grouped for presentation, not declared the same event.
    unique, sources = {}, {}
    for item in assertions:
        key = pin({k: v for k, v in item.items() if k != 'citations'})
        if key not in unique:
            unique[key] = dict(item, citations=[])
        for c in item['citations']:
            if c not in unique[key]['citations']:
                unique[key]['citations'].append(c)
            sources[(c['source_id'], c['path'], c['hash'])] = {
                'id': c['source_id'], 'path': c['path'], 'hash': c['hash']}
    rows = list(unique.values())
    groups = defaultdict(list)
    for item in rows:
        groups[(item['spatial_relation'], item['location'].casefold())].append(item)
    claims = []
    for values in groups.values():
        first = values[0]
        positive = [r for r in values if r['polarity'] == 'positive']
        descriptions = []
        for r in values:
            label = r['modality'] + ('; negative' if r['polarity'] == 'negative' else '')
            details = [label]
            if r.get('source_qualification') and r['source_qualification'] != r['modality']: details.append(r['source_qualification'])
            if r['date']: details.append('date: '+r['date'])
            if r.get('observer'): details.append('observer: '+r['observer'])
            if r['reporter']: details.append('reporter: '+r['reporter'])
            if r['declared_count'] is not None:
                details.append('source-stated count: '+str(r['declared_count']))
            descriptions.append('; '.join(details))
        text = f"{first['spatial_relation']} {first['location']} — " + ' | '.join(descriptions)
        if intent['relation'] == 'observation':
            text += f". {len(positive)} distinct positive report statement(s); independent sighting total is not established."
        claims.append({'text': text, 'citations': list({
            (c['path'], c['hash'], c['body_start'], c['body_end']): c
            for r in values for c in r['citations']}.values()),
            'proposition': {'relation': intent['relation'], 'subject': intent['subject'],
                'location': first['location'], 'spatial_relation': first['spatial_relation'],
                'assertions': [{k: v for k, v in r.items() if k != 'citations'} for r in values]},
            'qualifiers': ['These are eligible source statements; location, identity and habitation are not independently verified.',
                           'Equal wording is not proof of a shared event; different wording is not proof of separate events.']})
    conflict = any(any(a['polarity'] != b['polarity'] and a['date'] == b['date']
                       and a['modality'] == b['modality'] == 'asserted'
                       for a in values for b in values) for values in groups.values())
    positive = any(r['polarity'] == 'positive' for r in rows)
    projection = intent['projection']
    positives = [r for r in rows if r['polarity'] == 'positive']
    field = {'observers': 'observer', 'reporters': 'reporter', 'dates': 'date',
             'counts': 'declared_count', 'count_total': 'declared_count', 'locations': 'location'}[projection]
    selected = [r for r in positives if r.get(field) is not None and r.get(field) != '']
    values = list(dict.fromkeys(r[field] for r in selected))
    # A total is supported only by one distinct explicit source statement;
    # overlapping accounts cannot be summed even if their numbers agree.
    projection_complete = bool(selected) and len(selected) == len(positives)
    if projection == 'count_total':
        projection_complete = projection_complete and len({r['wording'] for r in positives}) == 1
    if projection != 'locations':
        projected = []
        for value in values:
            witnesses = [r for r in selected if r[field] == value]
            label = {'observers': 'observer', 'reporters': 'reporter', 'dates': 'observation date',
                     'counts': 'count in a source statement', 'count_total': 'count in a source statement'}[projection]
            text = f'Source-stated {label}: {value}.'
            qualifications = sorted({r.get('source_qualification', '') for r in witnesses} - {''})
            if qualifications:
                text += ' Source wording: '+', '.join(qualifications)+'.'
            if projection == 'count_total' and not projection_complete:
                text += ' A combined total is not established.'
            projected.append({'text': text,
                'citations': list({(c['path'], c['hash'], c['body_start'], c['body_end']): c
                                   for r in witnesses for c in r['citations']}.values()),
                'proposition': {'subject': intent['subject'], 'relation': intent['relation'],
                                'projection': projection, 'value': value,
                                'assertions': [{k: v for k, v in r.items() if k != 'citations'} for r in witnesses]},
                'qualifiers': ['Source attribution only; neither truth nor event independence is established.']})
        claims = projected
    complete = positive and not unresolved and not conflict and projection_complete
    return ('comprehension_conflict' if conflict else 'comprehension_supported' if complete
            else 'comprehension_incomplete'), {
        'answer_supported': complete, 'text': '\n'.join(c['text'] for c in claims),
        'claims': claims, 'sources': list(sources.values()),
        'missing': (['Some relevant source wording or references remain unresolved.'] if unresolved else []) +
                   ([] if projection_complete else ['The requested field or a non-overlapping source total is not established.']),
        'reading_comprehension': {'version': VERSION, 'plan': intent, 'relation': intent['relation'],
            'projection': projection, 'projection_values': values,
            'assertions': rows, 'distinct_statements': len({r['wording'] for r in rows}), 'source_documents': len(sources),
            'independent_event_count': None, 'unresolved_units': unresolved,
            'inventory_complete': complete, 'coverage': 'recognized assertions in the current eligible bounded source scan'}}
