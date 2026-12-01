"""Read sealed trace excerpts and print the Reader Eye report without writes."""

from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
STAGES = ('import', 'index', 'interpretation', 'routing', 'ranking', 'proof', 'citation', 'return')


def read(name):
    return json.loads((ROOT / name).read_bytes())


def retained(cases, case, doc):
    return cases[case]['documents'][doc]['content']


def stage(state, observation, *documents):
    return {'state': state, 'observation': observation, 'documents': list(documents)}


def report(cases, case, confirmed, stop, diagnostic, priority, observed, citation=None):
    entries = cases[case]['documents']
    references = {doc: {key: entries[doc][key] for key in ('pin', 'path', 'locator', 'url')} for doc in entries}
    return {
        'case': case, 'last_confirmed': confirmed, 'first_stop': stop,
        'native_diagnostic': diagnostic, 'priority_documents': priority, 'native_citation': citation,
        'stages': {name: observed.get(name, stage('unresolved', 'This stage is not established by the retained traces.'))
                   for name in STAGES},
        'references': references,
    }


def build():
    for source in read('sources.json').values():
        if sha256((ROOT / source['file']).read_bytes()).hexdigest() != source['sha256']:
            raise ValueError(f"Changed source bytes at {source['file']}")
    cases = read('cases.json')['cases']
    foot = retained(cases, 'E01', 'B')
    if not (foot['pointer_in_index'] and foot['target_heading_in_index'] and not foot['marker_in_native_body']
            and foot['ranking_calls'] == foot['native_proposals'] == foot['claims'] == 0):
        raise ValueError('Unexpected EF01-N2 trace state')
    result = {
        'E01': report(cases, 'E01', 'indexed', 'interpretation', foot['strict_stop'], ['C', 'B'], {
            'import': stage('identified_gap', 'Import retained the pointer but replaced the publisher note locator with a generic label. Native proof lacks that identity.', 'A', 'B', 'C'),
            'index': stage('confirmed', 'Separate diagnostic lane observed both the pointer and the target heading in the index.', 'B', 'C'),
            'interpretation': stage('stop', 'First Strict Ask stop was interpretation_unsupported.', 'B', 'C'),
            'routing': stage('unresolved', 'No native proposal was recorded. The prospective numbered-note proof outcome is unresolved.', 'B', 'C'),
            'ranking': stage('unreached', 'The receipt records zero ranking calls for Strict Ask.', 'B'),
            'proof': stage('unreached', 'The recorded request never reached numbered-note proof.', 'B', 'C'),
            'citation': stage('unreached', 'The first return supplied no citation.', 'C'),
            'return': stage('confirmed', 'Abstention with zero claims.', 'B'),
        }),
    }
    fee = retained(cases, 'E02', 'A')
    diagnosis = retained(cases, 'E02', 'C')
    if (fee['observed']['relation'] != 'admission_fee' or fee['claims']
            or 'took the request as `additive_amount`' not in diagnosis):
        raise ValueError('Unexpected Horae first route evidence')
    result['E02'] = report(cases, 'E02', 'recognized', 'routing', fee['diagnostic']['code'], ['C'], {
        'interpretation': stage('confirmed', 'The ordinary parser produced the adult admission_fee frame.', 'A', 'B'),
        'routing': stage('stop', 'The retained route diagnosis records additive_amount taking precedence and bypassing fee verification.', 'B', 'C'),
        'proof': stage('unreached', 'The intended fee verifier was bypassed. Its hypothetical outcome stays unresolved.', 'C'),
        'citation': stage('unreached', 'The first return contains no claims or citations.', 'A'),
        'return': stage('confirmed', 'Abstention with evidence_not_established and zero claims.', 'A', 'C'),
    })
    for case, capped in (('E03', True), ('E04', False)):
        body, counters = [retained(cases, case, doc) for doc in ('A', 'B')]
        native = counters['native_counters']
        citation, = counters['citations']
        exact = {'source': citation['source_id'], 'start': citation['body_start'],
                 'end': citation['body_end'], 'quote': citation['quote']}
        def covers(spans):
            return any(source == exact['source'] and start <= exact['start'] < exact['end'] <= end
                       for source, start, end in spans)
        if not (body['eligible'] and covers(body['indexed_spans_for_witness'])
                and covers(body['ranking_spans_for_witness'])):
            raise ValueError(f'Missing preserved witnesses for {case}')
        limits = ['source_characters'] if capped else []
        if native['limits_reached'] != limits or native['scan_complete'] == capped:
            raise ValueError(f'Unexpected proof limits for {case}')
        if counters['kind'] != ('partial_answer' if capped else 'supported_answer') or counters['answer_supported'] == capped:
            raise ValueError(f'Unexpected answer kind for {case}')
        if capped and native['examined_characters'] != native['limits']['max_scan_characters']:
            raise ValueError(f'Unexpected character count for {case}')
        result[case] = report(cases, case, 'ranked' if capped else 'exact_citation',
                              'proof' if capped else 'none', counters['diagnostic'], ['B'], {
            'import': stage('confirmed', 'The cited projected passage was eligible. Original-byte fidelity outside this span remains unresolved.', 'A', 'B'),
            'index': stage('confirmed', 'The exact witness was contained in an observed indexed span.', 'A'),
            'routing': stage('confirmed', 'The retained counters record the native literal kernel.', 'B'),
            'ranking': stage('confirmed', 'The exact witness remained in the ranked passage pack.', 'A', 'C'),
            'proof': stage('stop' if capped else 'confirmed',
                           f"{native['examined_characters']:,} characters and {native['examined_units']} units examined. "
                           + ('The 200,000-character proof cap stopped the complete scan.' if capped
                              else 'The proof scan was complete with no recorded limit.'), 'B', 'C'),
            'citation': stage('confirmed', 'The exact d160 witness at [1591, 1624) appears in the return.', 'B'),
            'return': stage('confirmed', 'Checked partial with a citation.' if capped else 'Completed with its exact citation and no recorded stop.', 'B'),
        }, exact)
    return result


if __name__ == '__main__':
    print(json.dumps(build(), indent=2, ensure_ascii=False))
