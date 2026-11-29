"""Run the frozen Pantheon prefixes through the unchanged published wheel."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / 'pantheon-01'
sys.path.insert(0, str(PRIOR))
import score_tier as score
import run_tier as prior

from mplpb_answers import documentary_response, documentary_subject

FREEZE = json.loads((HERE / 'FREEZE.json').read_bytes())


def read(path):
    return json.loads(path.read_bytes())


def rows(path):
    with gzip.open(path, 'rt', encoding='utf-8') as source:
        return [json.loads(line) for line in source]


def observed_probe(args):
    counters = []
    native_check = prior.kernel.check

    def observe_literal(*args, **kwargs):
        result = native_check(*args, **kwargs)
        counters.append({
            'route': 'native_literal_kernel',
            **{key: result.get(key) for key in (
                'examined_characters', 'examined_units', 'limits', 'limits_reached',
                'scan_complete', 'status',
            )},
        })
        return result

    def observe_reference(module):
        verify = module.verify
        def observed(index, *args, **kwargs):
            result = verify(index, *args, **kwargs)
            if result is not None:
                bodies = [prior.body_text(record.body_html) for record in index.records]
                characters = sum(map(len, bodies))
                lines = sum(body.count('\n') + 1 for body in bodies)
                support = result[2] or {}
                native_support = support.get('documentary_support', {})
                limits = {
                    'characters': module._MAX_CHARS,
                    'lines': module._MAX_LINES,
                }
                if 'scan' in native_support:
                    assert native_support['scan'] == {
                        'characters': characters, 'lines': lines,
                        'max_characters': limits['characters'], 'max_lines': limits['lines'],
                    }
                fired = [name for name, total in [('characters', characters), ('lines', lines)]
                         if total > limits[name]]
                scan_complete = result[1] != 'reference_scan_budget'
                assert scan_complete == (not fired)
                counters.append({
                    'route': module.__name__.rsplit('.', 1)[-1],
                    'eligible_characters': characters, 'eligible_lines': lines,
                    'limits': limits, 'limits_reached': fired, 'scan_complete': scan_complete,
                    'status': result[1],
                })
            return result
        return observed

    with ExitStack() as stack:
        stack.enter_context(patch.object(prior.kernel, 'check', observe_literal))
        for module in (documentary_response, documentary_subject):
            stack.enter_context(patch.object(module, 'verify', observe_reference(module)))
        result = prior.probe(args)
    return dict(result, native_counters=counters)


def trace_witnesses(raw, baseline):
    wanted = [score.span(cite) for cite in score.citations(baseline)]
    trace = raw['trace']

    def contains(spans, witness):
        source, start, end = witness
        return any(src == source and left <= start and end <= right for src, left, right in spans)

    return [
        {
            'span': witness,
            'eligible': any(witness[0] in index['core_eligible'] for index in trace['indices']),
            'indexed': any(contains(index['core_spans'], witness) for index in trace['indices']),
            'ranked': (any(contains(pack['spans'], witness) for pack in trace['ranking'])
                       if trace['ranking'] else None),
        }
        for witness in wanted
    ]


def run(tier, cases, stage, scratch, out, pool):
    core = read(PRIOR / 'frus-core.json')['sources']
    sources = score.read_gz(PRIOR / 'religious-pages.json.gz')['sources']
    assert tier in range(17, 101)
    key = f'{stage}-{tier:03}'
    with TemporaryDirectory(dir=scratch, prefix=key + '-') as folder:
        work = Path(folder)
        ledger = work / 'ledger'
        started = perf_counter()
        records = prior.prepare(ledger, core, sources[:tier - 17])
        imported = perf_counter() - started
        file_hashes = prior.snapshot(ledger)
        index = prior.PassageIndex(ledger, cases[0]['question'], prior.PROFILE)
        bodies = [prior.body_text(record.body_html) for record in index.records]
        operator = work / 'frus-operator.json'
        for name in ('frus-expectations.json', 'frus-released-reference.json.gz'):
            (work / name).symlink_to(PRIOR / name)
        if stage == 'full':
            operator.symlink_to(PRIOR / operator.name)
        else:
            operator.write_text(json.dumps(cases) + '\n')
        label = {
            'tier_target': tier, 'printed_pages': tier, 'records': len(records), 'track': 'frus',
            'operator_sha256': prior.digest(operator.read_bytes()), 'import_seconds': imported,
            'runtime_release': FREEZE['release'], 'bounds': prior.BOUNDS, 'profile': prior.PROFILE.name,
            'representative_index': {
                'id': cases[0]['id'], 'eligible_records': len(index.records),
                'passages': len(index.passages), 'eligible_body_characters': sum(map(len, bodies)),
                'eligible_body_lines': sum(body.count('\n') + 1 for body in bodies),
            },
            'records_by_id': {
                ident: {k: v for k, v in record.items() if k != 'body'}
                for ident, record in records.items()
            },
        }
        raw_path = out / f'{key}.jsonl.gz'
        core_ids = {row['id'] for row in core}
        with gzip.open(raw_path, 'xt', encoding='utf-8') as output:
            def emit(row):
                output.write(json.dumps(row, ensure_ascii=False, separators=(',', ':')) + '\n')
                output.flush()
            emit({'tier': label})
            for row in pool.map(observed_probe, [(ledger, case, core_ids) for case in cases]):
                emit(row)
            assert prior.snapshot(ledger) == file_hashes
            emit({'completed': len(cases), 'ledger_unchanged': True,
                  'wall_seconds': perf_counter() - started})
        projections = work / 'projections.json.gz'
        with gzip.open(projections, 'wt', encoding='utf-8') as output:
            json.dump(records, output)
        original_argv = sys.argv
        try:
            grades = out / f'{key}-score.json'
            sys.argv = [score.__file__, str(work), str(raw_path), str(projections), str(grades)]
            score.main()
        finally:
            sys.argv = original_argv


def endpoint(stage, out):
    for tier in (17, 100):
        checked = rows(out / f'{stage}-{tier:03}.jsonl.gz')[1:-1]
        retained = rows(PRIOR / 'evidence' / f'frus-{tier}.jsonl.gz')[1:-1]
        expected = {row['id']: row for row in retained}
        for row in checked:
            original = expected[row['id']]
            assert row['answer'] == original['answer'], (tier, row['id'], 'answer')
            assert row['trace'] == original['trace'], (tier, row['id'], 'trace')
    print('Both endpoint native contracts and original trace fields match Pantheon-01.', flush=True)


def identify(out):
    previous = {}
    boundaries = []
    for tier in range(17, 101):
        key = f'short-{tier:03}'
        raw = rows(out / f'{key}.jsonl.gz')[1:-1]
        grades = read(out / f'{key}-score.json')['rows']
        for row, grade in zip(raw, grades, strict=True):
            ident = row['id']
            assert grade['id'] == ident
            outcome = (grade['outcome'], grade.get('kind'))
            caps = {f'{check["route"]}.{limit}' for check in row['native_counters']
                    for limit in check['limits_reached'] or ()}
            if ident in previous:
                old_outcome, old_caps = previous[ident]
                if old_outcome != outcome or old_caps != caps:
                    boundaries.append({
                        'before': tier - 1, 'after': tier, 'case': ident,
                        'old_outcome': old_outcome, 'outcome': outcome,
                        'old_caps': sorted(old_caps), 'caps': sorted(caps),
                    })
            previous[ident] = outcome, caps
    return boundaries


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('stage', choices=('verify', 'endpoints', 'short', 'full'))
    args.add_argument('--out', type=Path, required=True)
    args.add_argument('--scratch', type=Path, required=True)
    cli = args.parse_args()
    wheel = PRIOR / FREEZE['wheel_path']
    assert Path(prior.kernel.__file__).is_relative_to(wheel), prior.kernel.__file__
    for relative, digest in FREEZE['pins'].items():
        assert sha256((HERE / relative).read_bytes()).hexdigest() == digest, relative
    if cli.stage == 'verify':
        return
    cli.out.mkdir(parents=True, exist_ok=True)
    all_cases = read(PRIOR / 'frus-operator.json')
    assert len(all_cases) == 77
    short = [case for case in all_cases if case['id'] in FREEZE['short_ids']]
    assert [case['id'] for case in short] == FREEZE['short_ids']
    stage = 'short' if cli.stage in ('endpoints', 'short') else 'full'
    if cli.stage == 'endpoints':
        tiers = (17, 100)
    elif stage == 'short':
        tiers = range(18, 100)
    else:
        boundaries = identify(cli.out)
        (cli.out / 'boundaries.json').write_text(json.dumps(boundaries, indent=2) + '\n')
        tiers = sorted({tier for event in boundaries for tier in (event['before'], event['after'])})
    with ProcessPoolExecutor(max_workers=FREEZE['workers']) as pool:
        for tier in tiers:
            run(tier, short if stage == 'short' else all_cases, stage, cli.scratch, cli.out, pool)
    if stage == 'short':
        endpoint(stage, cli.out)


if __name__ == '__main__':
    main()
