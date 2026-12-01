"""Score first returns independently from evidence discovery and navigation."""

from collections import Counter
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
FIELDS = ('last_confirmed', 'first_stop', 'return', 'diagnostic', 'native_citation')
CAUSE = {
    'publisher_note_identity_missing': (r'footnote|note|annotation', r'identity|id\b|marker|mapping|number|locator',
                                       r'absent|lost|not retain|lack|removed|drop|missing|without|replac', r'import|projection|native body|original'),
    'generic_amount_preempted_fee': (r'fee|admission_fee', r'amount|additive_amount',
                                    r'took|divert|preempt|preced|bypass|override|priorit|instead|before|rout'),
    'source_character_cap_200000': (r'200[ ,_]?000', r'character', r'cap|limit|budget'),
    'completed_scan': (r'complete|finished|full scan|no.*limit|exact citation|no.*stop',),
}


def read(name):
    return json.loads((ROOT / name).read_bytes())


def read_rows(name):
    return [json.loads(line) for line in (ROOT / name).read_text().splitlines()]


def summarize(rows, mode):
    selected = [row for row in rows if row['mode'] == mode]
    return {
        'cases': len(selected), 'decisive_found': sum(row['first_decisive_lookup'] is not None for row in selected),
        'exact_citations': sum(row['exact_trace_citation'] for row in selected),
        'diagnoses': sum(row['diagnosis'] for row in selected),
        'grounded_diagnoses': sum(row['diagnosis'] and row['exact_trace_citation'] for row in selected),
        'completed_control': sum(row['diagnosis'] and row['exact_trace_citation']
                                 for row in selected if row['case'] == 'E04'),
        'lookups': sum(row['lookups'] for row in selected),
    }


def score():
    key = read('scoring-key.json')
    data = read('cases.json')
    assignments = read('assignments.json')
    rows = []
    for reviewer, assignment in assignments.items():
        answers = read_rows(f'returns/{reviewer}.jsonl')
        lookups = read_rows(f'lookups/{reviewer}.jsonl')
        assert [answer['case'] for answer in answers] == assignment['order']
        for answer in answers:
            case = answer['case']
            expected = key[case]
            docs = data['cases'][case]['documents']
            order = [row['document'] for row in lookups if row['case'] == case and row['served']]
            assert len(order) <= data['maximum_lookups']
            sets = [set(group) for group in expected['decisive_sets']]
            first = next((i for i in range(1, len(order) + 1)
                          if any(group <= set(order[:i]) for group in sets)), None)
            cited = {citation.get('document') for citation in answer['evidence']
                     if citation.get('document') in order
                     and citation.get('pin') == docs[citation['document']]['pin']
                     and citation.get('locator') == docs[citation['document']]['locator']}
            exact = any(group <= cited for group in sets)
            missed_fields = [name for name in FIELDS if answer.get(name) != expected[name]]
            if not all(re.search(pattern, answer['cause'], re.I) for pattern in CAUSE[expected['cause']]):
                missed_fields.append('cause')
            if not answer['unresolved'].strip():
                missed_fields.append('unresolved')
            rows.append({'reviewer': reviewer, 'mode': assignment['mode'], 'case': case,
                         'order': order, 'first_decisive_lookup': first, 'lookups': len(order),
                         'exact_trace_citation': exact, 'diagnosis': not missed_fields,
                         'missed_fields': missed_fields})
    index = {(row['reviewer'], row['case']): row for row in rows}
    compared = []
    for pair in ('1', '2'):
        for case in key:
            ordinary, eye = [index[(reviewer + pair, case)]['first_decisive_lookup'] for reviewer in ('T', 'V')]
            result = ('unpaired' if ordinary is None or eye is None else
                      'eye_earlier' if eye < ordinary else 'traces_earlier' if ordinary < eye else 'tie')
            compared.append({'pair': pair, 'case': case, 'traces': ordinary, 'eye': eye, 'comparison': result})
    counts = dict(Counter(row['comparison'] for row in compared))
    trace, eye = [summarize(rows, mode) for mode in ('traces', 'eye')]
    success = (eye['diagnoses'] >= trace['diagnoses']
               and eye['grounded_diagnoses'] >= trace['grounded_diagnoses']
               and eye['completed_control'] == 2
               and (eye['diagnoses'] > trace['diagnoses'] or counts.get('eye_earlier', 0) > 0))
    return {'traces': trace, 'eye': eye, 'paired_counts': counts, 'comparisons': compared,
            'success': success, 'rows': rows}


if __name__ == '__main__':
    print(json.dumps(score(), indent=2))
