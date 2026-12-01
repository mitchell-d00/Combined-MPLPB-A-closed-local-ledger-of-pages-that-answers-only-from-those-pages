"""Replay the frozen Horae-02 ledger cases and verify body citation coordinates."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import tempfile

from mplpb_answers.body_text import body_text
from mplpb_answers.frames import parse
from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import Ledger, write
from mplpb_combined.reader import PROFILES


def replay(packet, cases):
    rows = []
    for case in cases:
        with tempfile.TemporaryDirectory(prefix='horae-02-ledger-') as work:
            root = Path(work)
            body = packet['records'][case['record']]
            write(root, doc_id='HORAE-02-SOURCE', title='Museum visitor fees',
                  scope='museum adult admission child admission and parking fees', origin='machine',
                  external='yes', when=packet['source_time'], body=body)
            record, = Ledger(root).servable()
            projection = body_text(record.body_html)
            if projection != body.replace('\n\n', '\n'):
                raise ValueError('Canonical body and frozen source text differ')
            question = case['question']
            contract = answer_query(root, question, PROFILES[packet['profile']]).contract
        frame = parse(question)
        claims = contract['claims']
        citations = [citation for claim in claims for citation in claim['citations']]
        coordinate_keys = ('quote', 'body_start', 'body_end')
        display_citations = [{key: c[key] for key in coordinate_keys} for c in citations]
        exact_origins = all(
            c['source_id'] == record.id and c['path'] == record.path and c['hash'] == record.hash_actual
            and c['quote'] == projection[c['body_start']:c['body_end']] for c in citations
        )
        expected = case['citations']
        expected_text = '\n'.join(citation['quote'] for citation in expected)
        complete = (contract['kind'] == 'supported_answer' and contract['answer_supported'] is True
                    and len(claims) == 1 and claims[0]['text'] == contract['text'] == expected_text)
        withhold = (contract['kind'] == 'abstain' and contract['answer_supported'] is False
                    and not contract['text'] and claims == [])
        observed = {'relation': frame.relation if frame else None,
                    'category': frame.requested_value if frame else '',
                    'diagnostic': contract['diagnostic']['code'], 'citations': display_citations}
        matched = (contract['question'] == question and observed['relation'] == 'admission_fee'
                   and observed['category'] == 'adult' and observed['diagnostic'] == case['diagnostic']
                   and exact_origins and display_citations == expected and (complete if expected else withhold))
        rows.append({'id': case['id'], 'matched': matched, 'observed': observed, 'contract': contract})
    return {'study': packet['study'], 'executions': len(rows), 'distinct_questions': len({c['question'] for c in cases}),
            'matches': sum(row['matched'] for row in rows), 'rows': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('freeze', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--fresh', type=Path)
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    packet = json.loads(args.freeze.read_bytes())
    cases = packet['cases']
    if args.fresh is not None:
        raw = args.fresh.read_bytes()
        expected_hash = args.freeze.with_name('FRESH-SHA256').read_text().split()[0]
        if sha256(raw).hexdigest() != expected_hash:
            raise ValueError('Fresh wording does not match the frozen hash')
        cases = json.loads(raw)['cases']
    result = replay(packet, cases)
    with args.output.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    for row in result['rows']:
        print(row['id'], row['observed']['diagnostic'], 'match' if row['matched'] else 'miss')
    return int(args.require_match and result['matches'] != result['executions'])


if __name__ == '__main__':
    raise SystemExit(main())
