"""Native clause checker: reread eligible source bytes; never trust a proposal.

These bounded classes retain observation versus habitation, modality,
polarity, observer/reporter roles and time. Adjacent references require an explicit witness.
"""
import datetime
import re
from collections import defaultdict
from mplpb_combined.ledger import Ledger
from .body_text import body_text
from .documentary_verify import citation, units
from .ordinary_evidence import unscoped
from .comprehension import NAME, request

MAX_RECORDS = 64
MAX_CHARS = 192000
_BAD_NAME = re.compile(r'\b(?:and|or|if|unless|not|never|before|after|only|except|because|when|where|with|without|was|were|is|are|that|reported|seen|habitat|about|approximately|around|roughly|nearly|almost|circa|over|under|fewer|more|least|most|said|saw|see|inhabits|maybe|perhaps|possibly|probably|presumably|uncertain|unknown|unconfirmed|no|once|twice|times|reportedly|allegedly)\b', re.I)
_RELATED = re.compile(r'\b(?:seen|saw|see|sighted|observed|spotted|inhabits|sightings?|habitats?|live[sd]?|resid(?:e[sd]?|ence)|dwell[st]?)\b', re.I)


def _norm(value):
    return ' '.join(value.casefold().split())


def _name(value):
    return bool(re.fullmatch(NAME, value)) and not _BAD_NAME.search(value)


def _actor(value):
    # Actor identity cannot be supplied by an unbound pronoun or an auxiliary
    # accidentally swallowed by the literal-name grammar.
    return _name(value) and not re.search(r'\b(?:he|she|it|they|we|you|I|this|that|did|do|does|has|had|have)\b', value, re.I)


_NUMBERS = dict(zip('one two three four five six seven eight nine ten eleven twelve'.split(), range(1, 13)))


def _tail(value):
    count, day, agent = None, '', ''
    for _ in range(3):
        m = re.fullmatch(r'(.+?) (once|twice|(?:[1-9][0-9]{0,5}|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve) times)', value, re.I)
        if m and count is None:
            count = {'once': 1, 'twice': 2}.get(m[2].lower()) or _NUMBERS.get(m[2].split()[0].lower()) or int(m[2].split()[0])
            value = m[1]; continue
        m = re.fullmatch(r'(.+?) on (\d{4}-\d{2}-\d{2})', value, re.I)
        if m and not day:
            try: datetime.date.fromisoformat(m[2])
            except ValueError: return None
            day = m[2]; value = m[1]; continue
        m = re.fullmatch(rf'(.+?) by ({NAME})', value, re.I)
        if m and not agent and _name(m[2]):
            agent = m[2]; value = m[1]; continue
        break
    parts = re.split(r' and (?=(?:at|in|near) )', value, flags=re.I)
    if len(parts) > 1:
        if count is not None or day or agent or not _name(parts[0]): return None
        for part in parts[1:]:
            m = re.fullmatch(r'(at|in|near) (.+)', part, re.I)
            if not m or not _name(m[2]): return None
    elif not _name(value): return None
    return value, count, day, agent


def clause(text, _embedded=False):
    """Fully consume one sentence; relation and qualifiers come from its bytes."""
    q = ' '.join(text.split())
    if not q.endswith('.') or any(c in q for c in ';!?"“”'):
        return None
    q = q[:-1]
    # Exactly one positive reporting layer; the full original sentence remains
    # the citation witness. Negated reports never become observation facts.
    outer = re.fullmatch(rf'(?P<reporter>{NAME}) reported that (?P<content>.+)', q, re.I)
    if outer and not _embedded and _actor(outer['reporter']):
        result = clause(outer['content']+'.', _embedded=True)
        if result and result['relation'] == 'observation' and not result['reporter']:
            result['reporter'] = outer['reporter']
            return result
        return None
    patterns = [
        ('observation', 'reported', rf'(?P<observer>{NAME}) (?:(?P<negative>did not )(?:see|observe|spot)|saw|observed|spotted) (?P<subject>{NAME}?) (?P<preposition>at|in|near) (?P<tail>.+)'),
        ('observation', 'reported', rf'(?P<subject>{NAME}?) was (?:seen|sighted|observed|spotted) by (?P<observer>{NAME}) (?P<preposition>at|in|near) (?P<tail>.+)'),
        ('observation', 'reported', rf'(?P<reporter>{NAME}) reported a sighting of (?P<subject>{NAME}?) (?P<preposition>at|in|near) (?P<tail>.+)'),
        ('habitation', 'asserted', rf'(?P<subject>{NAME}?) inhabits (?P<preposition>)(?P<tail>.+)'),
        ('observation', 'reported', rf'(?P<subject>{NAME}?) (?:was|were|has been|had been|is) (?P<negative>not |never )?(?P<qualification>reportedly |allegedly )?(?:seen|sighted|observed|spotted) (?P<preposition>at|in|near) (?P<tail>.+)'),
        ('observation', 'reported', rf'(?P<reporter>{NAME}) (?:reported|recorded|described) (?P<self_observation>seeing|sighting|observing) (?P<subject>{NAME}?) (?P<preposition>at|in|near) (?P<tail>.+)'),
        ('observation', 'reported', rf'A sighting of (?P<subject>{NAME}?) was reported (?P<preposition>at|in|near) (?P<tail>.+)'),
        ('habitation', 'asserted', rf'(?P<subject>{NAME}?) (?:(?P<negative>does not |did not |do not )?(?:live|reside|dwell)|lives|resides|dwells) (?P<preposition>at|in|near) (?P<tail>.+)'),
        ('habitation', 'possible', rf'(?P<subject>{NAME}?) (?:may|might|could) (?P<negative>not )?(?:live|reside|dwell) (?P<preposition>at|in|near) (?P<tail>.+)'),
        ('habitation', 'presumed', rf'(?P<subject>{NAME}?) is (?P<qualification>thought|believed|presumed|reported|said) to (?P<negative>not )?(?:live|reside|dwell) (?P<preposition>at|in|near) (?P<tail>.+)'),
    ]
    patterns.sort(key=lambda row: {'possible': 0, 'presumed': 1, 'reported': 2, 'asserted': 3}[row[1]])
    noun = re.fullmatch(rf"(?:The (?P<mod>possible |presumed |reported )?(?P<kind>habitat|residence) of (?P<subject>{NAME}?)|(?P<possessive>{NAME}?)[’']s (?P<pkind>habitat|residence)) is (?P<tail>.+)", q, re.I)
    if noun:
        tail = _tail(noun['tail']); subject = noun['subject'] or noun['possessive']
        if tail and _name(subject) and tail[1] is None:
            location, count, day, reporter = tail
            return {'subject': subject, 'relation': 'habitation',
                'modality': (noun['mod'] or 'asserted').strip().lower(), 'polarity': 'positive',
                'spatial_relation': noun['kind'] or noun['pkind'], 'location': location,
                'date': day, 'reporter': reporter, 'observer': '', 'declared_count': None}
    for relation, modality, pattern in patterns:
        m = re.fullmatch(pattern, q, re.I)
        if not m: continue
        fields = m.groupdict(); tail = _tail(fields['tail'])
        if not tail or not _name(fields['subject']): continue
        location, count, day, reporter = tail
        if relation != 'observation' and count is not None: return None
        observer = fields.get('observer') or ''
        if relation == 'observation' and reporter:
            if observer: return None
            observer, reporter = reporter, ''
        if observer and not _actor(observer): return None
        if fields.get('reporter'):
            if reporter or not _actor(fields['reporter']): return None
            reporter = fields['reporter']
            if fields.get('self_observation'): observer = reporter
        if relation == 'habitation' and (fields.get('qualification') or '').casefold() in {'reported', 'said'}:
            modality = 'reported'
        return {'subject': fields['subject'], 'relation': relation, 'modality': modality,
            'polarity': 'negative' if fields.get('negative') else 'positive',
            'spatial_relation': fields['preposition'].lower() or 'in', 'location': location,
            'date': day, 'reporter': reporter, 'observer': observer, 'declared_count': count,
            'source_qualification': (fields.get('qualification') or '').strip().lower()}
    return None


def _signature(gate):
    return gate.corpus_snapshot, gate.policy, [(s['id'], s['path'], s['hash']) for s in gate.sources]


def check(root, gate, plan, max_passages, max_chars, profile):
    from mplpb_combined import provenance_gate as G
    # Recompile the complete original question; caller-supplied role labels do not bind proof.
    intent = request(gate.question)
    if intent != plan: return 'comprehension_not_established', [], []
    fresh = G.gather(root, gate.question, profile, all_eligible=True)
    if _signature(fresh) != _signature(gate): return 'source_changed', [], []
    if any(s['reason'] in {'correction scope unclear', 'field-scoped source requires a field selector'} for s in fresh.excluded):
        return 'correction_scope_unclear', [], []
    if not fresh.sources:
        return ('restricted_or_unavailable' if fresh.excluded else 'no_eligible_sources'), [], []
    if len(fresh.sources) > MAX_RECORDS or sum(len(s['text']) for s in fresh.sources) > MAX_CHARS:
        return 'comprehension_scan_budget', [], []
    records = {r.path: r for r in Ledger(root).servable()}
    assertions, unresolved = [], []
    for source in fresh.sources:
        record = records.get(source['path'])
        if not record or record.id != source['id'] or record.hash_actual != source['hash']:
            return 'source_changed', [], []
        body = body_text(record.body_html)
        if len(body) > MAX_CHARS: return 'comprehension_scan_budget', [], []
        statements = list(units(body, record))
        aliases, owners = {}, defaultdict(set)
        for a, b, quote in statements:
            if not unscoped(record, body, a, b): continue
            m = re.fullmatch(rf'({NAME}) is (?:also )?(?:known as|called) ({NAME})\.', quote, re.I)
            if m and _name(m[1]) and _name(m[2]):
                owners[_norm(m[2])].add(_norm(m[1]))
                if _norm(m[1]) == _norm(intent['subject']):
                    aliases[_norm(m[2])] = citation(record, body, a, b)
        previous = None
        for a, b, quote in statements:
            cite = citation(record, body, a, b)
            if not unscoped(record, body, a, b): previous = None; continue
            item = clause(quote)
            if item is None:
                named = _norm(intent['subject']) in _norm(quote) or any(alias in _norm(quote) for alias in aliases)
                referenced = previous is not None and (
                    previous[0] == _norm(intent['subject']) or previous[0] in aliases) and re.match(
                        r'^(?:It|They|This animal|This person|The creature)\b', quote, re.I)
                if (named or referenced) and _RELATED.search(quote):
                    unresolved.append(cite)
                previous = None
                continue
            name = _norm(item['subject']); bindings = []
            if name in {'it', 'they', 'this animal', 'this person', 'the creature'}:
                if previous is None:
                    unresolved.append(cite); continue
                name, prior = previous; bindings.append(prior); previous = None
            else:
                # With multiple mentioned participants there is no unique adjacent
                # antecedent. Do not import an observer/reporter as the subject.
                actors = {_norm(item.get(role, '')) for role in ('observer', 'reporter')} - {''}
                previous = (name, cite) if not (actors - {name}) else None
            if name != _norm(intent['subject']):
                if name not in aliases: continue
                if len(owners[name]) != 1:
                    unresolved.append(cite); continue
                bindings.append(aliases[name])
            if item['relation'] != intent['relation']: continue
            item['wording'] = ' '.join(quote.split())
            item['subject'] = intent['subject']
            item['citations'] = bindings + [cite]
            parts = re.split(r' and (?=(?:at|in|near) )', item['location'], flags=re.I)
            assertions.append(dict(item, location=parts[0]))
            for part in parts[1:]:
                m = re.fullmatch(r'(at|in|near) (.+)', part, re.I)
                assertions.append(dict(item, spatial_relation=m[1].lower(), location=m[2]))
    # Budget the entire proof, including alias/reference witnesses and negatives.
    spans = {(c['path'], c['hash'], c['body_start'], c['body_end']): c
             for a in assertions for c in a['citations']}
    # Unresolved diagnostics also carry source text; they cannot bypass the
    # caller's proof budget merely because they are not affirmative claims.
    spans.update({(c['path'], c['hash'], c['body_start'], c['body_end']): c for c in unresolved})
    if len(spans) > max_passages or sum(len(c['quote']) for c in spans.values()) > max_chars:
        return 'reader_budget_exceeded', [], []
    final = G.gather(root, gate.question, profile, all_eligible=True)
    if _signature(final) != _signature(fresh): return 'source_changed', [], []
    return 'comprehension_checked', assertions, unresolved
