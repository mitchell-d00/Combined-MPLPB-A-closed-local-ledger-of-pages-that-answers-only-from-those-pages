"""Single-selected-collection factual routing; no new contextual inference."""
import re
from mplpb_answers import conversation_rewrite as N

VERSION = 'strict-factual-chat-v1'


def handle(app, data, session, message, corpus, profile):
    if re.match(r'^(?:(?:topic|search|find|import|remember|forget|clear|load|reference|dictionary|synonyms|thesaurus)\b|library (?:choose|choices|browse|ask)\b)', message.strip(), re.I):
        return None
    environment = session.get('environment')
    if data.get('default_chat') and not environment:
        return None
    if environment and (environment.get('mode') != 'focus' or environment.get('corpora') != [corpus]):
        return None
    if not N.recognizes(message):
        return None
    result = app.query({'corpus': corpus, 'profile': profile, 'question': message, 'mode': 'supported'})
    reader = result['reader']
    contract = reader.get('answer_contract', {})
    if not contract:
        return None
    kind = reader['kind']
    normalization = contract.get('question_normalization', {})
    if kind == 'return':
        text = contract['text']
    elif contract['kind'] == 'conflict':
        text = contract['diagnostic']['message']
    elif normalization.get('version') == N.VERSION and normalization.get('status') == 'policy_withheld':
        text = normalization['reason']
    elif normalization.get('version') == N.VERSION and normalization.get('status') in {'unresolved', 'budget'}:
        text = normalization['reason'] + ' Try an exact entity name and a source field; this does not establish that the fact is absent.'
    elif contract['diagnostic']['code'] == 'exact_field_missing':
        text = 'The selected eligible record does not provide the requested explicit field. No value was inferred.'
    else:
        text = contract['diagnostic']['message']
    return {'kind': kind, 'message': text, 'reader': reader, 'gate': result['gate'],
            'context': session.get('context'), 'source_corpus': corpus,
            'sources': contract['sources'] if contract['answer_supported'] or contract['kind'] == 'conflict' else [],
            'reasoning': [{'rule': VERSION, 'original_question': message,
                           'normalization_is_evidence': False, 'diagnostic': contract['diagnostic']['code']}],
            'authority': 'gated_source', 'response_structure': {'intent': 'strict_source_question',
                'factual_claims': bool(contract['answer_supported']), 'mplpb_supported': bool(contract['answer_supported'])},
            'strict_question_proof': {'version': VERSION, 'question': message}}
