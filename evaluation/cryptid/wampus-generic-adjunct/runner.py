"""Replay operator inputs against Strict Ask. Evaluator material stays outside."""
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from mplpb_answers import compound_fields
from mplpb_answers.body_text import body_text
from mplpb_answers.pipeline import answer_query
from mplpb_combined import provenance_gate
from mplpb_combined.ledger import withdraw, write
from mplpb_combined.reader import PROFILES


def run(case):
    with TemporaryDirectory(prefix='wampus-adjunct-') as folder:
        ledger = Path(folder)
        records = []
        for source in case['sources']:
            record = write(ledger, doc_id=source['id'], title=source.get('title', 'Documentary original'),
                           scope=source.get('scope', 'documentary evidence'), origin=source.get('origin', 'machine'),
                           external=source.get('external', 'yes'), not_for=source.get('not_for', ''),
                           body_html=source['body_html'], when=source.get('when', '2026-11-25T00:00Z'))
            records.append({'id': record.id, 'path': record.path, 'hash': record.hash_actual,
                            'body': body_text(record.body_html)})
            if source.get('withdraw'):
                withdraw(ledger, record.id, when='2026-11-29T00:00Z')
        trace = {'route': compound_fields.parse_named_fields(case['question']), 'gather_questions': [],
                 'named_proof_calls': 0, 'before_final_recheck': None}
        gather = provenance_gate.gather
        named_proof = compound_fields.answer_named_fields

        def observe_gather(root, question, *args, **kwargs):
            trace['gather_questions'].append(question)
            return gather(root, question, *args, **kwargs)

        def observe_proof(*args, **kwargs):
            result = named_proof(*args, **kwargs)
            trace['named_proof_calls'] += 1
            if case.get('withdraw_after_proof'):
                withdraw(ledger, case['withdraw_after_proof'], when='2026-11-29T00:00Z')
                trace['before_final_recheck'] = result
            return result

        with (patch.object(provenance_gate, 'gather', observe_gather),
              patch.object(compound_fields, 'answer_named_fields', observe_proof)):
            budget = case['budget']
            answer = answer_query(ledger, case['question'], PROFILES[case['profile']],
                                  max_passages=budget['passages'], max_chars=budget['characters']).contract
        return {'id': case['id'], 'answer': answer, 'records': records, 'trace': trace}


def main():
    packet, output = map(Path, sys.argv[1:])
    original = packet.read_bytes()
    rows = []
    for case in json.loads(original):
        try:
            rows.append(run(case))
        except Exception as error:
            rows.append({'id': case['id'], 'error': type(error).__name__ + ': ' + str(error)})
    with output.open('x') as stream:
        json.dump({'input_sha256': hashlib.sha256(original).hexdigest(), 'rows': rows}, stream, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
