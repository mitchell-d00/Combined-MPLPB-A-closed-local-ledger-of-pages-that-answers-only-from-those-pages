"""Detached frozen scoring for exact claims, proof boundaries and preserved decisions."""
import hashlib
import json
from pathlib import Path
import sys

FIELDS = ('kind', 'answer_supported', 'claims', 'missing', 'question_parts', 'verification', 'diagnostic')


def selected(answer):
    return {name: answer.get(name) for name in FIELDS}


def exact_claims(row, wanted):
    actual = row['answer']['claims']
    if len(actual) != len(wanted):
        return False
    records = {record['id']: record for record in row['records']}
    for claim, expected in zip(actual, wanted, strict=True):
        source = records[expected['source_id']]
        if claim['text'] != expected['text']:
            return False
        spans = []
        for cite in claim['citations']:
            quote, start, end = cite['quote'], cite['body_start'], cite['body_end']
            if ((cite['source_id'], cite['path'], cite['hash']) !=
                    (source['id'], source['path'], source['hash']) or
                    source['body'][start:end] != quote or
                    (cite['start'], cite['end']) != (start, end)):
                return False
            spans.append([quote, start, end])
        if spans != expected['citations']:
            return False
    return True


def grade(case, row, wanted, before):
    if 'error' in row:
        return {'id': row['id'], 'pass': False, 'execution_failure': row['error']}
    answer, trace = row['answer'], row['trace']
    route = wanted['route']
    complete = answer['kind'] == 'supported_answer'
    contract_ok = (answer['kind'] == wanted['kind'] and answer['answer_supported'] == complete
                   and answer['missing'] == wanted['missing'])
    if wanted['code'] is not None:
        contract_ok &= (answer['diagnostic']['code'], answer['diagnostic']['stage']) == (wanted['code'], wanted['stage'])
    if wanted['compare'] and before is not None:
        contract_ok = selected(answer) == selected(before)
    exact = exact_claims(row, wanted['claims'])
    preserved = (wanted['compare'] and before is not None and
                 selected(answer) == selected(before))
    state = trace['before_final_recheck']
    expects_prior_proof = wanted['precheck'] is not None
    initial_proof = bool(state and state[0] == 'supported_answer' and len(state[2]['claims']) == 2)
    recorded = [p['field'] for p in answer.get('question_parts', []) if p['status'] == 'budget']
    proof_ok = (trace['route'] == route and trace['named_proof_calls'] == int(route is not None)
                and initial_proof == expects_prior_proof
                and (wanted['budget_fields'] is None or recorded == wanted['budget_fields']))
    original = answer['question'] == case['question']
    if route:
        original &= (len(trace['gather_questions']) >= 2
                     and all(question == case['question'] for question in trace['gather_questions']))
    return {'id': row['id'], 'pass': bool(contract_ok and (exact or preserved) and proof_ok and original),
            'kind': answer['kind'], 'code': answer['diagnostic']['code'], 'stage': answer['diagnostic']['stage'],
            'named_proof': trace['named_proof_calls'], 'original_question': original, 'claims': len(answer['claims']),
            'missing': answer['missing'], 'initial_proof_before_withdrawal': initial_proof,
            'exact_citations': exact, 'budget_fields': recorded,
            'unsupported_completion': bool(complete and not (exact or preserved))}


def main():
    packet, key, raw, output = map(Path, sys.argv[1:5])
    data = json.loads(raw.read_bytes())
    inputs = json.loads(packet.read_bytes())
    expected = json.loads(key.read_bytes())
    assert data['input_sha256'] == hashlib.sha256(packet.read_bytes()).hexdigest()
    assert [case['id'] for case in inputs] == [row['id'] for row in data['rows']] == list(expected)
    before = {}
    if len(sys.argv) > 5:
        previous = json.loads(Path(sys.argv[5]).read_bytes())
        assert previous['input_sha256'] == data['input_sha256']
        before = {row['id']: row['answer'] for row in previous['rows'] if 'answer' in row}
    grades = [grade(case, row, expected[row['id']], before.get(row['id']))
              for case, row in zip(inputs, data['rows'], strict=True)]
    with output.open('x') as stream:
        json.dump(grades, stream, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
