"""Run one held editorial-reference packet on an exact released runtime."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from mplpb_answers.passages import PassageIndex
from mplpb_answers.prose_retrieval import retrieve
from mplpb_combined.ledger import withdraw


def load(path):
    return json.loads(path.read_bytes())


def run(packet, dependency, scratch):
    sys.path.append(str(dependency))
    from run_tier import prepare, probe, snapshot, PROFILE, BOUNDS
    from score_tier import citations, valid

    available = importlib.util.find_spec('mplpb_answers.documentary_editorial_pointer') is not None
    corpora = load(packet / 'corpora.json')
    rows = {}
    for case in load(packet / 'operator.json'):
        with TemporaryDirectory(dir=scratch, prefix='editorial-transfer-') as tmp:
            ledger = Path(tmp) / 'ledger'
            records = prepare(ledger, corpora[case['corpus']], [])
            for ident in case.get('withdraw', []):
                withdraw(ledger, ident, when='2026-11-16T00:00Z')
            original = snapshot(ledger)
            row = probe((ledger, case, set(records)))
            if 'answer' in row:
                row['canonical_citations_exact'] = all(valid(c, records) for c in citations(row['answer']))
            # Record discovery separately from actual Strict Ask proof.
            try:
                index = PassageIndex(ledger, case['question'], PROFILE)
                pack = retrieve(index, **BOUNDS)
                row['rank'] = {'algorithm': pack['ranking'], 'passages': [
                    [p['path'], p['source_id'], p['hash'], p['body_start'], p['text']]
                    for p in pack['passages']]}
                assert index.unchanged()
            except Exception as error:
                row['ranking_failure'] = repr(error)
            assert original == snapshot(ledger)
            rows[case['id']] = row

    preservation = {}
    cases = {'FRUS01-DIRECT-01', 'FRUS01-DIRECT-02', 'FRUS01-DIRECT-05'}
    with TemporaryDirectory(dir=scratch, prefix='editorial-transfer-parity-') as tmp:
        ledger = Path(tmp) / 'ledger'
        records = prepare(ledger, load(dependency / 'frus-core.json')['sources'], [])
        for case in load(dependency / 'frus-operator.json'):
            if case['id'] in cases:
                row = probe((ledger, case, set(records)))
                if 'answer' in row:
                    row['canonical_citations_exact'] = all(valid(c, records) for c in citations(row['answer']))
                preservation[case['id']] = row
    assert set(preservation) == cases
    return {'route_available':available, 'cases':rows, 'preservation':preservation}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--packet', type=Path, required=True)
    cli.add_argument('--deps', type=Path, required=True)
    cli.add_argument('--scratch', type=Path, required=True)
    cli.add_argument('--out', type=Path, required=True)
    args = cli.parse_args()
    result = run(args.packet, args.deps, args.scratch)
    with args.out.open('x') as out:
        json.dump(result, out, indent=2, ensure_ascii=False)
        out.write('\n')


if __name__ == '__main__':
    main()
