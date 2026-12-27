"""Finite, source-bound question proposals. This module never judges values.

Only native eligible body Name declarations bind entities; the unchanged native
field verifier supplies support, conflict, citations and final state checking.
"""
import re
from .body_text import body_text
from .relation_graph import declared_fields, field_contexts
from .evidence_contract import pin
from mplpb_combined import ledger as L, provenance_gate as G
from mplpb_combined.reader import PROFILES, DEFAULT_PROFILE

VERSION = 'declared-conversation-rewrite-v1'
MAX_SOURCES, MAX_BYTES, MAX_DECLARATIONS = 64, 2 * 1024 * 1024, 1024
TYPOS = {'waht': 'what', 'musem': 'museum', 'libary': 'library',
         'clsoe': 'close', 'clsoes': 'closes', 'whats': 'what is'}
FILLERS = ('can you tell me', 'could you tell me', 'quick question',
           'tell me', 'hello', 'please', 'hey', 'hi', 'ok', 'so')
FIELDS = {
    'opening time': ('what time does {entity} open', 'when does {entity} open',
        'when {entity} opens', 'what time {entity} opens', 'what time does {entity} start',
        'what time can i get in to {entity}', 'what time can i get into {entity}',
        '{entity} opening time', 'opening time of {entity}', 'what is opening time of {entity}'),
    'closing time': ('what time does {entity} close', 'when does {entity} close',
        'when {entity} closes', 'what time {entity} closes', 'what time does {entity} shut',
        '{entity} closing time', 'closing time of {entity}', 'what is closing time of {entity}',
        'what is closing time at {entity}'),
    'director': ('who is director of {entity}', 'who is {entity} director',
        'who directs {entity}', 'who runs {entity}', 'who is director'),
    'adult ticket price': ('how much is adult ticket', 'how much is adult ticket at {entity}',
        'what is price of adult ticket', 'what is adult ticket price', 'adult ticket price'),
    'child ticket price': ('how much is child ticket', 'how much is child ticket at {entity}',
        'what is price of child ticket', 'child ticket price'),
    'late fee': ('what is late fee at {entity}', 'what is late fee', 'how much is late fee', 'late fee'),
}
HOURS = ('what are opening hours of {entity}', 'what are hours of {entity}',
         '{entity} opening hours', '{entity} hours', 'opening hours for {entity}',
         'what time does {entity} open and close', 'when does {entity} open and close')


# These forms require exact body-field labels. Keep them out of the older
# filler, typo and Sunday paths so extra obligations cannot disappear.
WORDING_FORMS = (
    (('opening time',), 'schedule', 'at what hour does {entity} open'),
    (('closing time',), 'schedule', 'at what hour does {entity} close'),
    (('opening time', 'closing time'), 'schedule', 'when can i visit {entity}'),
    (('opening time', 'closing time'), 'schedule', 'when is {entity} open to visitors'),
    (('architect',), 'explicit_role', 'who was the architect of {entity}'),
    (('architect',), 'explicit_role', 'who is the architect for {entity}'),
    (('designer',), 'explicit_role', 'who was the designer of {entity}'),
    (('architect',), 'design', 'who designed {entity}'),
    (('child ticket price',), 'child_price', 'how much for kids at {entity}'),
    (('child ticket price',), 'child_price', "how much are children's tickets at {entity}"),
    (('adult ticket price',), 'adult_price', 'how much are adult tickets at {entity}'),
    (('adult ticket price',), 'adult_price', 'how much for adults at {entity}'),
)
SCHEDULE_SCOPES = {'visiting', 'visit', 'visitor', 'visitors', 'public', 'admission',
                   'service', 'telephone', 'phone', 'staff', 'booking'}
SCHEDULE_TERMS = {'hours', 'hour', 'time', 'times', 'opening', 'closing', 'schedule'}
DESIGN_TERMS = {'architect', 'designer', 'design', 'builder', 'construction', 'contractor'}
PRICE_TERMS = {'price', 'cost', 'fee', 'fare', 'rate', 'ticket', 'tickets'}
PRICE_AUDIENCES = {'child_price': {'child', 'children', 'kid', 'kids'},
                   'adult_price': {'adult', 'adults'}}
QUALIFIED_SUBJECT = re.compile(
    r'\b(?:no|not|never|without|unless|except|if|before|after|today|tomorrow|yesterday'
    r'|weekdays?|weekends?|holidays?|mondays?|tuesdays?|wednesdays?|thursdays?|fridays?'
    r'|saturdays?|sundays?)\b|\b(?:on|in) (?:[0-9]+|january|february|march|april|may'
    r'|june|july|august|september|october|november|december)\b'
)


def wording_shapes(question):
    surface = question.strip().replace('’', "'")
    if not re.fullmatch(r"[A-Za-z0-9' 	]+\??", surface):
        return []
    wording = ' '.join((surface[:-1] if surface.endswith('?') else surface).lower().split())
    matches = []
    for fields, rule, template in WORDING_FORMS:
        pattern = re.escape(template).replace(re.escape('{entity}'), r'([a-z0-9 ]{1,240}?)')
        match = re.fullmatch(pattern, wording)
        if match:
            words = ' '.join(tokens(match[1]))
            # For these new forms a qualifier cannot become part of a name
            # just because its surface fits the subject position.
            if words and not QUALIFIED_SUBJECT.search(words):
                matches.append({'entity_words': words, 'fields': fields, 'wording_rule': rule,
                                'rules': ['declared_field_wording:' + rule, 'whole_question:' + template]})
    return matches


def competing_labels(rule, labels):
    if rule == 'schedule':
        return any(set(label.split()) & SCHEDULE_SCOPES and set(label.split()) & SCHEDULE_TERMS
                   for label in labels)
    if rule == 'design':
        return any(label != 'architect' and set(label.split()) & DESIGN_TERMS for label in labels)
    if rule in PRICE_AUDIENCES:
        allowed = 'child ticket price' if rule == 'child_price' else 'adult ticket price'
        return any(label != allowed and set(label.split()) & PRICE_AUDIENCES[rule]
                   and set(label.split()) & PRICE_TERMS for label in labels)
    return False


def tokens(value):
    value = re.sub(r"\bwhat['’]s\b", 'whats', value.casefold())
    value = re.sub(r"['’]s\b", '', value)
    return [w for w in re.sub(r'[^\w$ ]+', ' ', value).split() if w not in {'the', 'a', 'an'}]


def shapes(question):
    """Keep every complete declared interpretation, including filler-name ties."""
    base = ' '.join(tokens(question))
    fixed = ' '.join(TYPOS.get(w, w) for w in base.split())
    versions = {base: (), fixed: ('declared_typo_table',) if fixed != base else ()}
    for _ in range(4):
        more = {}
        for value, rules in versions.items():
            for prefix in FILLERS:
                if value.startswith(prefix + ' '):
                    more.setdefault(value[len(prefix) + 1:], rules + ('filler:' + prefix,))
        before = len(versions)
        for value, rules in more.items():
            versions.setdefault(value, rules)
        if len(versions) == before:
            break
    out = []
    templates = [(label.split('|'), template) for label, forms in FIELDS.items() for template in forms]
    templates += [(['opening time', 'closing time'], template) for template in HOURS]
    for value, rules in versions.items():
        views = [(value, '', rules)]
        for ending in ('on sunday', 'on sundays'):
            if value.endswith(' ' + ending):
                views.append((value[:-len(ending)-1], 'sunday ', rules + ('qualifier:' + ending,)))
        for text, prefix, applied in views:
            for labels, template in templates:
                pattern = re.escape(template).replace(re.escape('{entity}'), r'(?P<entity>.{1,240}?)')
                match = re.fullmatch(pattern, text)
                if match:
                    out.append({'entity_words': match.groupdict().get('entity'),
                                'fields': tuple(prefix + label for label in labels),
                                'rules': list(applied) + ['whole_question:' + template]})
    return out + wording_shapes(question)


def recognizes(question):
    return isinstance(question, str) and 0 < len(question) <= 4000 and bool(shapes(question))


def state(gate):
    return pin({'snapshot': gate.corpus_snapshot, 'policy': gate.policy,
                'sources': [(s['id'], s['path'], s['hash']) for s in gate.sources],
                'excluded': gate.excluded})


def propose(root, question, profile=None):
    parsed = shapes(question)
    if not parsed:
        return None
    profile = profile or PROFILES[DEFAULT_PROFILE]
    meta = {'version': VERSION, 'original_question': question,
            'normalization_is_evidence': False, 'status': 'unresolved',
            'reason': 'The whole wording could not bind one eligible body name and field request.'}
    gate = G.gather(root, question, profile, all_eligible=True)
    meta['source_state'] = state(gate)
    if not profile.prose:
        meta['reason'] = 'This profile does not admit body-name interpretation.'
        return meta
    allowed = {(s['path'], s['id'], s['hash']) for s in gate.sources}
    records = [r for r in L.Ledger(root).servable() if (r.path, r.id, r.hash_actual) in allowed]
    if len(records) > MAX_SOURCES or sum(len(body_text(r.body_html).encode()) for r in records) > MAX_BYTES:
        meta.update(status='budget', reason='Eligible name/label inspection exceeded its fixed source budget.')
        return meta
    lexicon, declarations, unbound = [], 0, []
    for record in records:
        rows = declared_fields(record)
        declarations += len(rows)
        labels = {row['field'] for row in rows}
        names = {row['value'].rstrip('.') for row in rows if row['field'] == 'name'}
        if len(names) != 1 or field_contexts(record, 'name'):
            unbound.append((names, labels))
            continue
        name = next(iter(names))
        if not 1 <= len(name) <= 240 or not tokens(name):
            unbound.append((names, labels))
            continue
        lexicon.append({'name': name, 'words': ' '.join(tokens(name)), 'fields': labels,
                        'pin': {'id': record.id, 'path': record.path, 'hash': record.hash_actual}})
    if declarations > MAX_DECLARATIONS:
        meta.update(status='budget', reason='Eligible name/label inspection exceeded its fixed declaration budget.')
        return meta
    interpretations = {}
    for shape in parsed:
        label_set = set(shape['fields'])
        if shape['entity_words'] is None:
            if any(label_set & labels for _, labels in unbound):
                continue
            names = {item['name'] for item in lexicon if label_set <= item['fields']}
        else:
            words = shape['entity_words']
            names = {item['name'] for item in lexicon if item['words'] == words}
            if not names and len(words.split()) == 1:
                names = {item['name'] for item in lexicon if item['words'].split()[-1] == words}
        if len(names) != 1:
            continue
        name = next(iter(names))
        if any(name in values for values, _ in unbound):
            continue
        bound = [item for item in lexicon if item['name'] == name]
        bound_labels = set().union(*(item['fields'] for item in bound))
        # A natural opening-time request has a typed native proof path. Do not
        # turn its explicitly unresolved value/scope into a definite answer by
        # falling back to a raw field quote. Explicit field reads stay separate.
        from .frames import parse as parse_frame
        from .ordinary_evidence import opening_fields, contingent_opening_fields
        typed = parse_frame(question)
        if typed and typed.relation == 'opening_time':
            checks = [opening_fields(typed, record) for record in records
                      if any(record.path == item['pin']['path'] for item in bound)]
            if any(contingent_opening_fields(check) for check in checks):
                continue
        rule = shape.get('wording_rule')
        if rule and (not all(label_set <= item['fields'] for item in bound)
                     or competing_labels(rule, bound_labels)):
            continue
        if ('whole_question:who runs {entity}' in shape['rules']
                and bound_labels & {'operator', 'manager', 'owner', 'operating organization'}):
            continue
        if (any('get in' in rule for rule in shape['rules'])
                and bound_labels & {'admission hours', 'admission time', 'admission opening time'}):
            continue
        if len(shape['fields']) > 1 and len(bound) != 1:
            continue
        key = (name, shape['fields'])
        interpretations.setdefault(key, (bound, shape['rules']))
    if len(interpretations) != 1:
        if len(interpretations) > 1:
            meta['reason'] = 'Several complete entity/field interpretations remain; none was selected.'
        return meta
    (name, labels), (bound, rules) = next(iter(interpretations.items()))
    template = rules[-1].split(':', 1)[1]
    meaning = template.replace('{entity}', name)
    if '{entity}' not in template:
        meaning += ' ' + name
    if labels[0].startswith('sunday '):
        meaning += ' on Sunday'
    meaning += ' ' + ' '.join(labels)
    resolved_gate = G.gather(root, meaning, profile, all_eligible=True)
    resolved_allowed = {(s['path'], s['id'], s['hash']) for s in resolved_gate.sources}
    bindings = {(item['pin']['path'], item['pin']['id'], item['pin']['hash']) for item in bound}
    if not bindings <= resolved_allowed:
        meta.update(status='policy_withheld',
                    reason='Native source policy withholds the resolved entity/field wording; no rewritten evidence was accepted.')
        return meta
    meta['resolved_policy_question'] = meaning
    meta['resolved_source_state'] = state(resolved_gate)
    ids = [item['pin']['id'] for item in bound]
    # Native exact selectors validate their own ID/field syntax and every value.
    if len(labels) == 2:
        canonical = 'What are ' + ' and '.join(labels) + ' for record ' + ids[0] + '?'
        field = None
    elif len(ids) == 1:
        canonical = 'What is the ' + labels[0] + ' for record ' + ids[0] + '?'
        field = labels[0] if rules[0].startswith('declared_field_wording:') else None
    else:
        canonical = 'Report ' + labels[0] + ' for records ' + ' and '.join(ids) + '.'
        field = labels[0]
    meta.update(status='proposed', reason='One complete declared interpretation; native field proof still required.',
                canonical_question=canonical, requested_fields=list(labels), entity=name,
                record_bindings=[item['pin'] for item in bound], rules=rules,
                native_field_selector=field)
    return meta


def unchanged(root, question, profile, proposal):
    profile = profile or PROFILES[DEFAULT_PROFILE]
    return (state(G.gather(root, question, profile, all_eligible=True)) == proposal['source_state']
            and state(G.gather(root, proposal['resolved_policy_question'], profile, all_eligible=True))
            == proposal['resolved_source_state'])
