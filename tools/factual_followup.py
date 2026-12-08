"""Ephemeral interpretation for one Sunday field in selected factual chat."""
import re

from mplpb_answers import conversation_rewrite as rewrite
from mplpb_answers.evidence_contract import pin
from mplpb_combined import provenance_gate, reader

VERSION = 'selected-factual-followup-v1'
VERBS = {'opening time': 'open', 'closing time': 'close'}
SUNDAY = re.compile(r'(?:and[ \t]+)?on[ \t]+sundays?\??', re.I)
FRAGMENT = re.compile(r'^(?:and[ \t]+(?:not[ \t]+)?on\b|on[ \t]+'
                      r'(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)s?\b)', re.I)
NAME = re.compile(r'[A-Za-z0-9]+(?: [A-Za-z0-9]+)*')


def selected(data, session, corpus):
    environment = session.get('environment')
    if environment:
        return environment.get('mode') == 'focus' and environment.get('corpora') == [corpus]
    return not data.get('default_chat')


def frame(session):
    if session is None:
        return None
    scope = {key: session.get(key) for key in ('corpus', 'profile', 'environment', 'context')}
    return pin(dict(scope, turn=session['log'][-1]['sha256'] if session['log'] else None))


def gate(root, question, profile):
    return provenance_gate.gather(root, question, profile, all_eligible=True)


def source_keys(pins):
    return {(source['id'], source['path'], source['hash']) for source in pins}


def field_citations(contract, field):
    return {(cite['source_id'], cite['path'], cite['hash'])
            for claim in contract['claims'] for cite in claim.get('citations', [])
            if cite.get('field', field) == field and cite['quote'].casefold().startswith(field + ':')}


def seed(app, data, session, corpus, profile, question, result):
    proof = result.get('strict_question_proof', {})
    contract = result.get('reader', {}).get('answer_contract', {})
    if (result.get('factual_followup') or not selected(data, session, corpus)
            or proof.get('question') != question or result.get('kind') != 'return'
            or result['response_validation']['status'] != 'checked'
            or contract.get('kind') != 'supported_answer' or not contract.get('answer_supported')):
        return None
    root, policy = app.root(corpus), reader.PROFILES[profile]
    proposal = rewrite.propose(root, question, policy)
    if not proposal or proposal['status'] != 'proposed':
        return None
    fields = proposal['requested_fields']
    subject = proposal['entity']
    if len(fields) != 1 or fields[0] not in VERBS or not NAME.fullmatch(subject):
        return None
    origin_gate = gate(root, question, policy)
    if (not source_keys(proposal['record_bindings']) == field_citations(contract, fields[0])
            or origin_gate.corpus_snapshot != result['gate'].get('corpus_snapshot')
            or rewrite.state(origin_gate) != proposal['source_state']
            or not rewrite.unchanged(root, question, policy, proposal)):
        return None
    return {'corpus': corpus, 'profile': profile, 'subject': subject, 'field': fields[0],
            'origin_question': question, 'source_pins': proposal['record_bindings'],
            'source_state': proposal['source_state'], 'resolved_source_state': proposal['resolved_source_state']}


def withhold(meta, status, message):
    return {'kind': 'unsupported', 'message': message, 'sources': [],
            'authority': 'unsupported', 'factual_followup': dict(meta, status=status),
            'response_structure': {'intent': 'bounded_factual_followup', 'factual_claims': False,
                                   'mplpb_supported': False}}


def interpret(app, data, session, corpus, profile, question, anchor):
    meta = {'version': VERSION, 'original_question': question, 'context_is_evidence': False}
    if not SUNDAY.fullmatch(question):
        return meta, 'unsupported_form', 'Ask a full question or use “And on Sundays?” for the last verified opening or closing time.'
    if not selected(data, session, corpus):
        return meta, 'scope_required', 'Select one collection and ask a full opening or closing question first.'
    if not anchor or (anchor['corpus'], anchor['profile']) != (corpus, profile):
        return meta, 'anchor_required', 'Ask a full opening or closing question in this collection and profile first.'
    policy = reader.PROFILES[profile]
    root = app.root(corpus)
    origin = rewrite.propose(root, anchor['origin_question'], policy)
    if (not origin or origin['status'] != 'proposed' or origin['entity'] != anchor['subject']
            or origin['requested_fields'] != [anchor['field']]
            or origin['record_bindings'] != anchor['source_pins']
            or origin['source_state'] != anchor['source_state']
            or origin['resolved_source_state'] != anchor['resolved_source_state']
            or not rewrite.unchanged(root, anchor['origin_question'], policy, origin)):
        return meta, 'anchor_changed', 'The verified subject or source state changed. Ask the full question again.'
    expanded = f"When does {anchor['subject']} {VERBS[anchor['field']]} on Sundays?"
    field = 'sunday ' + anchor['field']
    raw = gate(root, question, policy)
    resolution = rewrite.propose(root, expanded, policy)
    pins = source_keys(anchor['source_pins'])
    if (not pins <= source_keys(raw.sources) or not resolution
            or resolution['status'] != 'proposed' or resolution['entity'] != anchor['subject']
            or resolution['requested_fields'] != [field]
            or source_keys(resolution['record_bindings']) != pins
            or not rewrite.unchanged(root, expanded, policy, resolution)):
        return meta, 'binding_unavailable', 'Current source rules do not establish the Sunday request for that subject. Ask the full question again.'
    return dict(meta, expanded_question=expanded, subject=anchor['subject'],
                field=anchor['field'], qualified_field=field, qualifier='Sunday',
                corpus=corpus, profile=profile, origin_question=anchor['origin_question'],
                origin_source_pins=anchor['source_pins']), None, None


def handle(app, data, session, corpus, profile, question, anchor):
    if not FRAGMENT.match(question):
        return None
    from tools.factual_chat import reply

    try:
        meta, status, message = interpret(app, data, session, corpus, profile, question, anchor)
    except (OSError, ValueError):
        meta = {'version': VERSION, 'original_question': question, 'context_is_evidence': False}
        return withhold(meta, 'anchor_changed', 'The source is no longer available. Ask the full question again.')
    if status:
        return withhold(meta, status, message)
    expanded = meta['expanded_question']
    try:
        response = reply(app.query({'corpus': corpus, 'profile': profile, 'question': expanded,
                                    'mode': 'supported'}), session, expanded, corpus)
    except (OSError, ValueError):
        return withhold({'version': VERSION, 'original_question': question, 'context_is_evidence': False},
                        'anchor_changed', 'The source is no longer available. Ask the full question again.')
    if response is None:
        return withhold(meta, 'proof_unavailable', 'No native proof established the explicit Sunday field.')
    contract = response['reader']['answer_contract']
    if ((contract['answer_supported'] or contract['kind'] == 'conflict')
            and not has_field_proof(contract, meta)):
        return withhold(meta, 'proof_unavailable', 'No native proof established the explicit Sunday field.')
    response['message'] = f"Expanded question: {expanded}\n\n{response['message']}"
    response['factual_followup'] = dict(meta, status='expanded')
    return response


def has_field_proof(contract, meta):
    citations = field_citations(contract, meta['qualified_field'])
    # Native proof can include same-name authorities. Require every displayed
    # source to bind to this subject and have an explicit Sunday field citation.
    return bool(citations) and citations == source_keys(contract['sources']) <= source_keys(meta['origin_source_pins'])


def revalidate(app, result, turn):
    if turn is None:
        return False
    sid, data, session, corpus, profile, raw, anchor, prior = turn
    if frame(app.sessions.get(sid)) != prior or app.factual_anchors.get(sid) != anchor:
        return False
    meta, status, _ = interpret(app, data, session, corpus, profile, raw, anchor)
    return (status is None and result['factual_followup'] == dict(meta, status='expanded')
            and result['strict_question_proof']['question'] == meta['expanded_question']
            and result.get('source_corpus') == corpus and frame(app.sessions.get(sid)) == prior
            and app.factual_anchors.get(sid) == anchor)
