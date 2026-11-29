"""Run one fixed-budget archival comparison from a pinned lab candidate."""
import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter

from mplpb_answers import prose_retrieval
from mplpb_answers.passages import PassageIndex
from mplpb_answers.pipeline import answer_query
from mplpb_combined.reader import PROFILES


ROOT = Path(__file__).resolve().parent
PROFILE = PROFILES['internal']


def load(path):
    return json.loads(path.read_bytes())


def appearance(passage):
    return passage['path'], passage['source_id'], passage['hash']


def identity(passage):
    start = passage['body_start']
    return passage['path'], passage['hash'], start, start + len(passage['text'])


def select_hop(index, prefix, adapter, report):
    seen_sources = {appearance(p) for p in prefix}
    from_prefix = [p for p in report['pointers'] if adapter.appearances.get(p['source_url']) in seen_sources]
    resolved = [p for p in from_prefix if p['disposition'] == 'resolved']
    available = [p for p in resolved if tuple(p['eligible_appearances'][0]) not in seen_sources]
    status = {'adapter_status': report['status'], 'resolved_from_prefix': len(resolved),
              'prefix_dispositions': [p['disposition'] for p in from_prefix]}
    if not available:
        status['stage'] = ('target_already_in_prefix' if resolved else
                           'no_resolved_prefix_pointer' if from_prefix else 'no_prefix_pointer')
        return None, status
    target = min(available, key=lambda p: p['volume_span'][0])
    target_pin = tuple(target['eligible_appearances'][0])
    passage = next((p for p in index.passages if appearance(p) == target_pin), None)
    status.update(pointer=target, stage='target_passage_missing' if passage is None else 'proposed')
    return passage, status


def combine(index, ranked, adapter, report, budgets):
    prefix_size = budgets['prefix_passages']
    output = list(ranked[:prefix_size])
    seen = {identity(p) for p in output}
    used = sum(len(p['text']) for p in output)
    assert len(output) == len(seen)
    maximum = budgets['max_chars']
    slots = budgets['max_passages']

    passage, status = select_hop(index, output, adapter, report)
    if passage is not None:
        size = len(passage['text'])
        if (len(output) >= slots or size > min(maximum - used, budgets['hop_characters'])):
            status['stage'] = 'hop_budget'
        elif identity(passage) not in seen:
            output.append(passage)
            used += size
            seen.add(identity(passage))
            status.update(stage='read', returned_passage=list(identity(passage)))

    for candidate in ranked[prefix_size:]:
        pin = identity(candidate)
        size = len(candidate['text'])
        if pin in seen or len(output) >= slots or used + size > maximum:
            continue
        output.append(candidate)
        used += size
        seen.add(pin)
    return output, status


def exact_reads(passages, records, limits):
    assert len(passages) <= limits['max_passages']
    assert sum(len(p['text']) for p in passages) <= limits['max_chars']
    assert len({identity(p) for p in passages}) == len(passages)
    rows = []
    for passage in passages:
        path, ident, revision = appearance(passage)
        record = records[ident]
        start = passage['body_start']
        text = passage['text']
        assert (path, revision) == (record['path'], record['revision'])
        assert record['body'][start:start + len(text)] == text
        rows.append({'source': ident, 'path': path, 'revision': revision, 'start': start, 'text': text})
    return rows


def execute(args, prepare, snapshot, chunks, navigation, publisher_adapter, citations, valid):
    frozen = load(ROOT / 'FREEZE.json')['budgets']
    limits = {name: frozen[name] for name in ('max_passages', 'max_chars')}
    sources = load(args.packet / 'corpus.json')['sources']
    results = {}
    with TemporaryDirectory(dir=args.scratch, prefix='search-concordance-') as temporary:
        ledger = Path(temporary) / 'ledger'
        records = prepare(ledger, sources, [])
        assert {r['id']: r['text'] for r in sources} == {i: r['body'] for i, r in records.items()}
        collection = snapshot(ledger)
        began = perf_counter()
        adapter = publisher_adapter.from_packet(args.packet, records)
        build_once = perf_counter() - began

        for case in load(args.packet / 'operator.json'):
            question = case['question']
            times = {'publisher_build_once_s': build_once}
            began = perf_counter()
            index = PassageIndex(ledger, question, PROFILE)
            times['index_s'] = perf_counter() - began
            assert {record.id for record in index.records} == set(records)
            began = perf_counter()
            ranking = prose_retrieval.retrieve(index, **limits)
            ranked = ranking['passages']
            times['ranking_s'] = perf_counter() - began
            began = perf_counter()
            directory = chunks.build(index)
            original = navigation.build(index, directory)
            times['directory_and_appendix_s'] = perf_counter() - began
            began = perf_counter()
            appendix, report = adapter.append(index, directory, original)
            times['publisher_binding_s'] = perf_counter() - began
            if not appendix.complete:
                report = {'status': report['status'], 'pointers': []}
            began = perf_counter()
            combined, hop = combine(index, ranked, adapter, report, frozen)
            times['hop_and_tail_s'] = perf_counter() - began

            prefix_size = min(frozen['prefix_passages'], len(ranked))
            result = results[case['id']] = {
                'snapshot': index.gate.corpus_snapshot, 'ranking': ranking['ranking'],
                'prefix_count': prefix_size, 'costs': times, 'arms': {},
                'prefix_preserved': ranked[:prefix_size] == combined[:prefix_size],
            }
            for label, selected in (('search', ranked), ('combined', combined)):
                row = result['arms'][label] = {}
                try:
                    row['reads'] = exact_reads(selected, records, limits)
                    if label == 'combined':
                        row['hop'] = hop
                    began = perf_counter()
                    answer = answer_query(ledger, question, PROFILE, **limits).contract
                    row['native_seconds'] = perf_counter() - began
                    row['native'] = answer
                    row['canonical_citations_exact'] = all(valid(c, records) for c in citations(answer))
                except Exception as error:
                    row['execution_failure'] = repr(error)
            assert index.unchanged() and collection == snapshot(ledger)
    return results


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--packet', type=Path, required=True)
    cli.add_argument('--deps', type=Path, required=True)
    cli.add_argument('--scratch', type=Path, required=True)
    cli.add_argument('--out', type=Path, required=True)
    args = cli.parse_args()
    names = ('concordance-publisher-01', 'argus-01', 'concordance-01', 'pantheon-01')
    sys.path.extend(str(args.deps / name) for name in names)
    import chunk_directory as chunks
    import navigation
    from publisher_reference import PublisherReferences
    from run_tier import prepare, snapshot
    from score_tier import citations, valid

    result = execute(args, prepare, snapshot, chunks, navigation, PublisherReferences, citations, valid)
    with args.out.open('x') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
