"""Replay the frozen routing cases through the native supported-answer pipeline."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import tempfile

from mplpb_answers.body_text import body_text
from mplpb_answers.frames import parse
from mplpb_answers.pipeline import answer_query
from mplpb_answers.relation_graph import parse as graph_parse
from mplpb_combined.ledger import Ledger, write
from mplpb_combined.reader import PROFILES


def replay(packet, cases):
    rows = []
    for case in cases:
        question = case['question']
        expected = case['expected']
        with tempfile.TemporaryDirectory(prefix='horae-02b-ledger-') as work:
            root = Path(work)
            write(root, doc_id='HORAE-02-SOURCE', title='Museum visitor fees',
                  scope='museum adult admission child admission and parking fees', not_for=case['not_for'],
                  origin='machine', external='yes', when=packet['source_time'], body=case['body'])
            record, = Ledger(root).servable()
            projection = body_text(record.body_html)
            if projection != case['body'].replace('\n\n', '\n'):
                raise ValueError('Frozen source does not match the canonical projection')
            result = answer_query(root, question, PROFILES[packet['profile']])
        contract = result.contract
        support = result.strict.support
        ordinary, graph = parse(question), graph_parse(question)
        claims = contract['claims']
        citations = [c for claim in claims for c in claim['citations']]
        display_citations = [{key: c[key] for key in ('quote', 'body_start', 'body_end')} for c in citations]
        exact = all(c['source_id'] == record.id and c['path'] == record.path
                    and c['hash'] == record.hash_actual
                    and c['quote'] == projection[c['body_start']:c['body_end']] for c in citations)
        observed = {
            'diagnostic': contract['diagnostic']['code'],
            'ordinary': ordinary.relation if ordinary else None,
            'graph': graph.relation if graph else None,
            'selected': (support.get('frame') or {}).get('relation'),
            'citations': display_citations,
        }
        if expected['citations']:
            expected_text = '\n'.join(c['quote'] for c in expected['citations'])
            decision = (contract['kind'] == 'supported_answer' and contract['answer_supported'] is True
                        and len(claims) == 1 and claims[0]['text'] == contract['text'] == expected_text)
        else:
            decision = (contract['kind'] == 'abstain' and contract['answer_supported'] is False
                        and not contract['text'] and claims == [])
        exclusions = result.gate.get('excluded', [])
        proper_exclusion = not case['not_for'] or any(
            item.get('reason', '').startswith('not-for:') for item in exclusions
        )
        matched = (observed == expected and exact and decision and proper_exclusion
                   and contract['question'] == question)
        rows.append({'id': case['id'], 'matched': matched, 'observed': observed,
                     'excluded': exclusions, 'contract': contract})
    return {'study': packet['study'], 'executions': len(rows),
            'matches': sum(row['matched'] for row in rows), 'rows': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('freeze', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--held', type=Path)
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    packet = json.loads(args.freeze.read_bytes())
    cases = packet['cases']
    if args.held is not None:
        raw = args.held.read_bytes()
        expected_hash = args.freeze.with_name('HELD-SHA256').read_text().split()[0]
        if sha256(raw).hexdigest() != expected_hash:
            raise ValueError('Held packet does not match the frozen hash')
        cases = json.loads(raw)['cases']
    result = replay(packet, cases)
    with args.output.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    for row in result['rows']:
        observed = row['observed']
        print(row['id'], observed['selected'], observed['diagnostic'], 'match' if row['matched'] else 'miss')
    return int(args.require_match and result['matches'] != result['executions'])


if __name__ == '__main__':
    raise SystemExit(main())
