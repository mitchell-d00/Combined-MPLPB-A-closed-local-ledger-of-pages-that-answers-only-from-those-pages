"""Attribute warm native route costs on the retained 1,000-page Argus fixture."""
import argparse
from contextlib import ExitStack
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch

from mplpb_answers import documentary_reference_index as flat, documentary_response, documentary_subject
from mplpb_answers.passage_admission import Budget
from mplpb_combined.ledger import withdraw


def timed(call):
    start = perf_counter()
    value = call()
    return value, perf_counter() - start


def observer(fn, cost, key):
    def wrapped(*args, **kwargs):
        value, elapsed = timed(lambda: fn(*args, **kwargs))
        cost[key] = cost.get(key, 0.0) + elapsed
        return value
    return wrapped


def traced(index, solver, lookup):
    cost = {}
    with ExitStack() as hooks:
        for owner, name, impl, field in [
            (flat, 'build', lookup, 'lookup_and_header_coverage'),
            (flat, 'reread', flat.reread, 'candidate_read_including_lookup'),
            (index, 'unchanged', index.unchanged, 'final_source_recheck'),
            (Budget, 'offer', Budget.offer, 'witness_admission'),
        ]:
            hooks.enter_context(patch.object(owner, name, observer(impl, cost, field)))
        result, cost['total'] = timed(lambda: solver(index, 12, 8000))
    candidate = cost.pop('candidate_read_including_lookup')
    cost['candidate_projection_and_census_check'] = candidate - cost['lookup_and_header_coverage']
    cost['native_parse_proof_and_output'] = cost['total'] - candidate - cost['final_source_recheck'] - cost['witness_admission']
    return result, cost


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prior', type=Path, required=True)
    parser.add_argument('--argus', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--scratch', type=Path, required=True)
    args = parser.parse_args()
    sys.path[:0] = [str(args.prior), str(args.argus)]
    import run_tier as prior
    import score_tier as score
    import replay as argus
    import chunk_directory as chunks

    args.out.mkdir()
    argus.arm, argus.prior, argus.score, argus.chunks = 'chunk', prior, score, chunks
    argus.previous, argus.base_build = args.prior, flat.build
    argus.performance(args.out, args.scratch)

    core = json.loads((args.prior/'frus-core.json').read_bytes())['sources']
    cases = [c for c in json.loads((args.prior/'frus-operator.json').read_bytes()) if c['id'] in argus.DIRECT]
    extras = score.read_gz(args.prior/'religious-pages.json.gz')['sources']
    result = {}
    with TemporaryDirectory(dir=args.scratch) as root:
        ledger = Path(root)/'ledger'
        prior.prepare(ledger, core, extras)
        for case in cases:
            question = case['question']
            index, index_s = timed(lambda: prior.PassageIndex(ledger, question, prior.PROFILE))
            module = documentary_response if case['id'].endswith('01') else documentary_subject
            cached, build_flat = timed(lambda: flat.build(index, documentary_response._could_be_document))
            catalog, build_chunk = timed(lambda: chunks.build(index))
            arms = {'flat': lambda *args: cached, 'chunk': lambda active,*args: chunks.resolve(active,catalog)}
            row = dict(initial_passage_index=index_s, flat_build=build_flat, chunk_build=build_chunk,
                       **{name:[] for name in arms})
            expected = None
            for trial in range(13):
                order = list(arms) if trial%2==0 else list(reversed(arms))
                for name in order:
                    result_tuple, cost = traced(index,module.verify,arms[name])
                    kind,_,details = result_tuple
                    assert kind=='supported_answer'
                    subst = details['claims']
                    if expected is None:
                        expected = subst
                    assert subst == expected
                    routing = details['documentary_support']['routing']
                    if trial:
                        row[name].append(cost)
                    row[name+'_routing'] = routing
            result[case['id']] = row
        withdraw(ledger,extras[-1]['id'],when='2026-11-17T00:00Z')
        for case in cases:
            index, elapsed = timed(lambda: prior.PassageIndex(ledger,case['question'],prior.PROFILE))
            row = result[case['id']]
            row['rebuilt_passage_index'] = elapsed
            _,row['flat_rebuild'] = timed(lambda:flat.build(index,documentary_response._could_be_document))
            _,row['chunk_rebuild'] = timed(lambda:chunks.build(index))
    with (args.out/'phases.json').open('x') as out:
        json.dump(result,out,indent=2)
        out.write('\n')


if __name__=='__main__':
    main()
