"""Capture exact slices and native contracts from three lab paths."""
import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from mplpb_answers import documentary_reference_index as flat, prose_retrieval
from mplpb_answers.body_text import body_text
from mplpb_answers.passages import PassageIndex
from mplpb_answers.pipeline import answer_query
from mplpb_combined.reader import PROFILES


BASE = Path(__file__).resolve().parent
BUDGET = {'max_passages': 12, 'max_chars': 16_000}
CHUNK_SIZE = 4_000
PROFILE = PROFILES['internal']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--deps', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--scratch', type=Path, required=True)
    args = parser.parse_args()
    sys.path.extend(str(args.deps / name) for name in ('argus-01', 'concordance-01', 'pantheon-01'))
    import chunk_directory as chunks
    import navigation
    from run_tier import prepare, snapshot

    cases = json.loads((BASE / 'operator.json').read_bytes())
    sources = json.loads((BASE / 'corpus.json').read_bytes())['sources']
    result = {}
    with TemporaryDirectory(dir=args.scratch, prefix='auth-concordance-') as temp:
        ledger = Path(temp) / 'ledger'
        records = prepare(ledger, sources, [])
        assert {row['id']: row['text'] for row in sources} == {
            ident: record['body'] for ident, record in records.items()
        }
        frozen_snapshot = snapshot(ledger)
        with patch.object(chunks, '_CHUNK_CHARACTERS', CHUNK_SIZE), patch.object(
            navigation, '_MAX_READ', BUDGET['max_chars']
        ):
            for case in cases:
                arms = {}
                result[case['id']] = row = {'arms': arms}
                index = PassageIndex(ledger, case['question'], PROFILE)
                assert set(records) == {record.id for record in index.records}
                assert all(body_text(r.body_html) == records[r.id]['body'] for r in index.records)
                row['corpus_snapshot'] = index.gate.corpus_snapshot
                row['eligible'] = {rec.id: [rec.path, rec.hash_actual] for rec in index.records}
                directory = chunks.build(index)
                appendix = navigation.build(index, directory)
                assert directory.complete and appendix.complete
                row['chunk_members'] = [[item.identity[1] for item in chunk.members]
                                        for chunk in directory.chunks]
                row['appendix_entries'] = len(appendix.entries)
                for label in ('ranking', 'off', 'on'):
                    observation = {}
                    arms[label] = observation
                    try:
                        if label == 'ranking':
                            ranking = prose_retrieval.retrieve(index, **BUDGET)
                            reads = [dict(source=p['source_id'], start=p['body_start'],
                                          text=p['text']) for p in ranking['passages']]
                            observation.update(reads=reads, path=ranking['ranking'], placed_hints=[])
                            answer = answer_query(ledger, case['question'], PROFILE, **BUDGET)
                        else:
                            hints = label == 'on'
                            visit = navigation.navigate(index, directory, appendix, case['seed'], hints)
                            assert visit['status'] == 'current'
                            reads = [dict(source=m['id'], start=0, text=m['body'])
                                     for chunk in visit['reads'] for m in chunk['members']]
                            observation.update(reads=reads, path=visit['status'],
                                chunks_read=len(visit['reads']), placed_hints=visit['placed_hints'])
                            assert sum(len(item['text']) for item in reads) == visit['read_characters']
                            with patch.object(flat, 'build', navigation.advisory_builder(
                                chunks, case['seed'], hints
                            )):
                                answer = answer_query(ledger, case['question'], PROFILE, **BUDGET)
                        observation['read_characters'] = sum(len(item['text']) for item in reads)
                        assert observation['read_characters'] <= BUDGET['max_chars']
                        observation['native'] = answer.contract
                    except Exception as error:
                        observation['execution_failure'] = repr(error)
                    assert snapshot(ledger) == frozen_snapshot and index.unchanged()
    with args.out.open('x') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


if __name__ == '__main__':
    main()
