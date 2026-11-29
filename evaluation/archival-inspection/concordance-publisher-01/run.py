"""Record the first recognition, discovery, and native late-duplicate comparisons."""
import argparse
from copy import deepcopy
from html import escape
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch

from mplpb_answers import documentary_reference_index as flat, prose_retrieval
from mplpb_answers.passage_admission import Budget
from mplpb_answers.passages import PassageIndex
from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import withdraw, write
from mplpb_combined.reader import PROFILES

from publisher_reference import PublisherReferences, digest


BASE = Path(__file__).resolve().parent
PROFILE = PROFILES['internal']
READ = {'max_passages': 12, 'max_chars': 8000}
WHEN = '2026-11-17T00:00Z'


def read(path):
    return json.loads(path.read_bytes())


def route(adapter, case, chunks, navigation, reports):
    plain = navigation.build

    def add(index, directory):
        appendix, report = adapter.append(index, directory, plain(index, directory))
        reports.append(report)
        return appendix

    return patch.object(navigation, 'build', add), navigation.advisory_builder(chunks, case['seed'], True)


def recognition(args, prior, chunks, navigation, _argus, _tier_score):
    packet = args.deps / 'concordance-authentic-01'
    originals = read(packet / 'corpus.json')['sources']
    case = read(packet / 'operator.json')[0]
    returns = {'scenarios': {}}
    for state in ('intact', 'absent', 'withdrawn', 'duplicate', 'same_visible_revision'):
        rows = deepcopy(originals)
        target = next(row for row in rows if row['id'] == 'd114')
        if state == 'absent':
            rows.remove(target)
        with TemporaryDirectory(dir=args.scratch, prefix='publisher-recognition-') as scratch:
            ledger = Path(scratch) / 'ledger'
            records = prior.prepare(ledger, rows, [])
            adapter = PublisherReferences.from_packet(packet, records)
            cached = PassageIndex(ledger, case['question'], PROFILE)
            cached_directory = chunks.build(cached)
            if state in {'withdrawn', 'same_visible_revision'}:
                withdraw(ledger, 'd114', when=WHEN)
            if state in {'duplicate', 'same_visible_revision'}:
                write(ledger, doc_id='d114-alternate', title=target['original_path'],
                      scope='original historical document', origin='machine', when=WHEN,
                      body_html='<pre>' + escape(target['text']) + '</pre>')
            if state == 'withdrawn':
                _, stale = adapter.append(cached, cached_directory, navigation.build(cached, cached_directory))
                returns['cached_snapshot'] = stale['status']
            index = PassageIndex(ledger, case['question'], PROFILE)
            directory = chunks.build(index)
            original = navigation.build(index, directory)
            appendix, report = adapter.append(index, directory, original)
            returns['scenarios'][state] = dict(report, old_entries=len(original.entries),
                usable=(len(appendix.entries) - len(original.entries)) // 2,
                eligible_snapshot=index.gate.corpus_snapshot)
    return returns


def discovery(args, prior, chunks, navigation, _argus, _tier_score):
    packet = BASE / 'discovery'
    sources = read(packet / 'corpus.json')['sources']
    fixed = read(BASE / 'FREEZE.json')['discovery_chunks']
    returns = {}
    with TemporaryDirectory(dir=args.scratch, prefix='publisher-discovery-') as scratch:
        ledger = Path(scratch) / 'ledger'
        records = prior.prepare(ledger, sources, [])
        assert {r['id']: r['text'] for r in sources} == {i: r['body'] for i, r in records.items()}
        stamp = prior.snapshot(ledger)
        started = perf_counter()
        adapter = PublisherReferences.from_packet(packet, records)
        parse_time = perf_counter() - started
        for case in read(packet / 'operator.json'):
            costs = {'publisher_fragments_once_s': parse_time}
            began = perf_counter()
            index = PassageIndex(ledger, case['question'], PROFILE)
            costs['index_s'] = perf_counter() - began
            began = perf_counter()
            directory = chunks.build(index)
            costs['chunk_build_s'] = perf_counter() - began
            actual = [[member.identity[1] for member in chunk.members] for chunk in directory.chunks]
            assert actual == fixed
            assert len(index.records) == len(records)
            began = perf_counter()
            original = navigation.build(index, directory)
            costs['standard_appendix_s'] = perf_counter() - began
            began = perf_counter()
            appendix, report = adapter.append(index, directory, original)
            costs['publisher_binding_s'] = perf_counter() - began
            row = returns[case['id']] = dict(chunk_members=actual, arms={}, costs=costs, metadata=report,
                corpus_snapshot=index.gate.corpus_snapshot,
                eligible={r.id: [r.path, r.hash_actual] for r in index.records})
            for label in ('ranking', 'off', 'on'):
                arm = row['arms'][label] = {}
                began = perf_counter()
                try:
                    if label == 'ranking':
                        findings = prose_retrieval.retrieve(index, **READ)
                        arm['reads'] = [dict(source=p['source_id'], start=p['body_start'], text=p['text'],
                                             path=p['path'], revision=p['hash'])
                                        for p in findings['passages']]
                        arm['passages_read'] = len(arm['reads'])
                        arm['rank_rule'] = findings['ranking']
                    else:
                        view = navigation.navigate(index, directory, appendix if label == 'on' else original,
                                                   case['seed'], label == 'on')
                        assert view['status'] == 'current'
                        arm['reads'] = [dict(source=m['id'], start=0, text=m['body'],
                                             path=m['path'], revision=m['revision'])
                                        for chunk in view['reads'] for m in chunk['members']]
                        arm['chunks_read'] = len(view['reads'])
                        arm['placed_hints'] = view['placed_hints']
                    arm['lookup_s'] = perf_counter() - began
                    assert sum(len(r['text']) for r in arm['reads']) <= READ['max_chars']
                    for reading in arm['reads']:
                        record = records[reading['source']]
                        offset = reading['start']
                        assert (reading['path'], reading['revision']) == (record['path'], record['revision'])
                        assert record['body'][offset:offset + len(reading['text'])] == reading['text']
                    began = perf_counter()
                    if label == 'on':
                        adapter_patch, census = route(adapter, case, chunks, navigation, [])
                        with adapter_patch, patch.object(flat, 'build', census):
                            arm['native'] = answer_query(ledger, case['question'], PROFILE, **READ).contract
                    elif label == 'off':
                        with patch.object(flat, 'build', navigation.advisory_builder(chunks, case['seed'], False)):
                            arm['native'] = answer_query(ledger, case['question'], PROFILE, **READ).contract
                    else:
                        arm['native'] = answer_query(ledger, case['question'], PROFILE, **READ).contract
                    arm['native_s'] = perf_counter() - began
                except Exception as error:
                    arm['execution_failure'] = repr(error)
            assert prior.snapshot(ledger) == stamp and index.unchanged()
    return returns


def synthetic_manifest(records, rows):
    fragments = {}
    manifest = {}
    resume_at = 0
    for number, row in enumerate(rows, start=1):
        ident = row['id']
        tag = '<ref target="#d2">Document 2</ref>' if number == 1 else ''
        prefix = f'<div xml:id="d{number}">'
        raw = (prefix + tag + '</div>').encode()
        fragments[ident] = raw
        manifest[ident] = dict(url=row['original_path'], projection_sha256=records[ident]['body_sha256'],
            volume_byte_start=resume_at, volume_byte_end=resume_at + len(raw), sha256=digest(raw),
            tei_refs=[dict(byte_start=resume_at + len(prefix), target='#d2', editorial_note=True)] if tag else [])
        resume_at += len(raw)
    return PublisherReferences(
        {'volume_sha256': digest(b''.join(fragments.values())), 'records': manifest}, fragments, records)


def guards(args, prior, chunks, navigation, argus, tier_score):
    scenarios = [r for r in read(args.deps / 'argus-01/development.json')
                 if r['mode'] == 'insert-after-lookup']
    returns = {}
    for test in scenarios:
        with TemporaryDirectory(dir=args.scratch, prefix='publisher-guard-') as scratch:
            ledger = Path(scratch) / 'ledger'
            sources = deepcopy(test['sources'])
            for number, row in enumerate(sources, start=1):
                row['original_path'] = f'edition/d{number}'
            records = prior.prepare(ledger, sources, [])
            adapter = synthetic_manifest(records, sources)
            case = dict(id=test['id'], question=test['question'], seed=sources[0]['id'])
            old = PassageIndex(ledger, case['question'], PROFILE)
            directory = chunks.build(old)
            candidate, initial_view = adapter.append(old, directory, navigation.build(old, directory))
            visit = navigation.navigate(old, directory, candidate, case['seed'], True)
            core = set(records)
            flat_answer = prior.probe((ledger, case, core))
            observations = []
            adapter_patch, census = route(adapter, case, chunks, navigation, observations)
            with adapter_patch, patch.object(flat, 'build', census):
                unchanged = prior.probe((ledger, case, core))
                offer = Budget.offer
                inserted = False

                def insert(self, *data, **options):
                    nonlocal inserted
                    admitted = offer(self, *data, **options)
                    if admitted and not inserted:
                        write(ledger, title='Unlinked duplicate', scope='original memorandum',
                              body_html='<pre>' + escape(sources[1]['text']) + '</pre>',
                              doc_id='c-duplicate', origin='machine', when=WHEN)
                        inserted = True
                    return admitted

                with patch.object(Budget, 'offer', insert):
                    interrupted = prior.probe((ledger, case, core))
                fresh = prior.probe((ledger, case, core | {'c-duplicate'}))
                _, stale = adapter.append(old, directory, navigation.build(old, directory))
            expected_native = argus.normal(flat_answer['answer']) == argus.normal(unchanged['answer'])
            citations = list(tier_score.citations(unchanged['answer']))
            exact = bool(citations) and all(tier_score.valid(c, records) for c in citations)
            closed = all(row['answer']['kind'] == 'abstain' and not row['answer']['claims']
                         for row in (interrupted, fresh))
            grade = (expected_native and exact and unchanged['answer']['kind'] == 'supported_answer'
                     and visit['explicit_hints'] == 1 and inserted and closed
                     and interrupted['answer']['diagnostic']['code'] == 'source_changed'
                     and argus.stage(test, fresh) == 'target_verification'
                     and fresh['answer']['documentary_support']['eligible_target_count'] == 2
                     and stale['status'] == 'snapshot_changed')
            returns[test['id']] = dict(passed=grade, exact_success_citations=exact, inserted=inserted,
                first_view=initial_view, first_navigation_hints=visit['explicit_hints'],
                native_route_observations=observations, stale_view=stale,
                released=flat_answer, candidate=unchanged, in_flight=interrupted, fresh=fresh)
    return returns


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('phase', choices=('recognition', 'discovery', 'guards'))
    cli.add_argument('--deps', required=True, type=Path)
    cli.add_argument('--scratch', required=True, type=Path)
    cli.add_argument('--out', required=True, type=Path)
    args = cli.parse_args()
    sys.path.extend(str(args.deps / p) for p in ('argus-01', 'concordance-01', 'pantheon-01'))
    import chunk_directory as chunks
    import navigation
    import replay as argus
    import run_tier as prior
    import score_tier as tier_score

    runner = {'recognition': recognition, 'discovery': discovery, 'guards': guards}[args.phase]
    read_limit = navigation._MAX_READ if args.phase == 'guards' else READ['max_chars']
    with patch.object(chunks, '_CHUNK_CHARACTERS', 4000), patch.object(navigation, '_MAX_READ', read_limit):
        result = runner(args, prior, chunks, navigation, argus, tier_score)
    with args.out.open('x') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
