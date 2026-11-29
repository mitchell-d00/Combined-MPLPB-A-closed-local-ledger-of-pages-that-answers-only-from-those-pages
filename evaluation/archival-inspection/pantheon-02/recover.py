"""Resume Pantheon-02 after a detached scorer storage failure at 75 pages."""
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import sweep


def main(out, scratch):
    all_cases = sweep.read(sweep.PRIOR / 'frus-operator.json')
    cases = [case for case in all_cases if case['id'] in sweep.FREEZE['short_ids']]
    assert [case['id'] for case in cases] == sweep.FREEZE['short_ids']
    assert len(list(out.glob('short-*-score.json'))) == 59
    raw = out / 'short-075.jsonl.gz'
    first = sha256(raw.read_bytes()).hexdigest()
    returns = sweep.rows(raw)
    assert len(returns) == 10
    assert returns[-1]['ledger_unchanged'] and returns[-1]['completed'] == 8
    with TemporaryDirectory(dir=scratch, prefix='score-075-') as folder:
        work = Path(folder)
        core = sweep.read(sweep.PRIOR / 'frus-core.json')['sources']
        sources = sweep.score.read_gz(sweep.PRIOR / 'religious-pages.json.gz')['sources']
        records = sweep.prior.prepare(work / 'ledger', core, sources[:58])
        for name in ('frus-expectations.json', 'frus-released-reference.json.gz'):
            (work / name).symlink_to(sweep.PRIOR / name)
        (work / 'frus-operator.json').write_text(json.dumps(cases) + '\n')
        projections = work / 'projections.json.gz'
        with sweep.gzip.open(projections, 'wt', encoding='utf-8') as output:
            json.dump(records, output)
        saved = sys.argv
        try:
            sys.argv = [sweep.score.__file__, str(work), str(raw), str(projections),
                        str(out / 'short-075-score.json')]
            sweep.score.main()
        finally:
            sys.argv = saved
    assert sha256(raw.read_bytes()).hexdigest() == first
    print('Detached score on intact first 75-page return:', first, flush=True)
    with ProcessPoolExecutor(max_workers=sweep.FREEZE['workers']) as pool:
        for tier in range(76, 100):
            sweep.run(tier, cases, 'short', scratch, out, pool)
    sweep.endpoint('short', out)


if __name__ == '__main__':
    main(*(Path(value) for value in sys.argv[1:]))
