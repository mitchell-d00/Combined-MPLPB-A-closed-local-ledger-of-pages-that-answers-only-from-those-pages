"""Trace the unchanged Strict Ask and the native annotation projection."""
import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from mplpb_answers.passages import PassageIndex
from mplpb_answers.source_units import inspect_source


def read(path):
    return json.loads(path.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('packet', type=Path)
    parser.add_argument('deps', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.deps))
    from run_tier import BOUNDS, PROFILE, prepare, probe, snapshot
    from score_tier import citations, valid

    cases = read(args.packet / 'operator.json')
    sources = read(args.packet / 'corpus.json')['sources']
    assert len(cases) == 2 and cases[0]['question'].replace('footnote 2', 'footnote 3') == cases[1]['question']
    with TemporaryDirectory(prefix='editorial-footnote-') as temp:
        ledger = Path(temp) / 'ledger'
        records = prepare(ledger, sources, [])
        before = snapshot(ledger)
        rows = [probe((ledger, case, set(records))) for case in cases]
        for row in rows:
            if 'answer' in row:
                row['exact_citations'] = all(valid(c, records) for c in citations(row['answer']))
        index = PassageIndex(ledger, cases[0]['question'], PROFILE)
        source, = (record for record in index.records if record.id == 'd21')
        report = {'cases': rows, 'bounds': BOUNDS, 'profile': PROFILE.name,
                  'records': records, 'eligible_ids': sorted(rec.id for rec in index.records),
                  'indexed_spans': [[p['source_id'], p['body_start'], p['body_start'] + len(p['text'])]
                                    for p in index.passages],
                  'annotations': inspect_source(source, max_chars=200000, max_units=1000),
                  'ledger_unchanged': before == snapshot(ledger)}
    with args.output.open('x', encoding='utf8') as out:
        json.dump(report, out, indent=2, ensure_ascii=False)
        out.write('\n')


if __name__ == '__main__':
    main()
