"""Compare the two released routes at frozen corpus prefixes and controls."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from copy import deepcopy
from dataclasses import replace
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch

from mplpb_answers import documentary_response, documentary_subject
from mplpb_answers.passage_admission import Budget
from mplpb_combined.ledger import withdraw, write

try:
    from mplpb_answers import documentary_reference_index as routing
except ImportError:
    routing = None


def timed(fn, cost, name):
    def call(*args, **kwargs):
        started = perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            cost[name] = cost.get(name, 0) + perf_counter() - started
    return call


def probe(args):
    ledger, case, core, bounds, mode = args
    globals_prior = prior
    candidate_cost = {}
    rank_paths = None
    with ExitStack() as stack:
        for module in (documentary_response, documentary_subject):
            stack.enter_context(patch.object(module, 'verify', timed(module.verify, candidate_cost, 'route')))
        if routing is not None:
            original = routing.build
            def build(*args, **kwargs):
                census = timed(original, candidate_cost, 'index_build')(*args, **kwargs)
                if mode == 'stale':
                    return replace(census, binding=('stale',))
                if mode == 'incomplete':
                    return replace(census, records=census.records[:-1])
                return census
            stack.enter_context(patch.object(routing, 'build', build))
        if mode in {'withdraw-after-selection', 'revise-after-selection'}:
            offer = Budget.offer
            def mutate(self, *args, **kwargs):
                admitted = offer(self, *args, **kwargs)
                if admitted and mode == 'withdraw-after-selection':
                    withdraw(ledger, 'target', when='2026-11-17T00:00Z')
                if admitted and mode == 'revise-after-selection':
                    write(ledger, title='New revision', scope='original memorandum',
                          body='Replacement text with no admitted reference.', doc_id='replacement',
                          supersedes=['target'], when='2026-11-17T00:00Z')
                return admitted
            stack.enter_context(patch.object(Budget, 'offer', mutate))
        if mode == 'duplicate-target':
            index = prior.PassageIndex(ledger, case['question'], prior.PROFILE)
            rank_paths = sorted({p['source_id'] for p in index.retrieve(
                [case['question']], max_passages=1, max_chars=8000)['passages']})
        stack.enter_context(patch.object(globals_prior, 'BOUNDS', bounds))
        result = prior.probe((ledger, case, core))
    result['timing'] = candidate_cost
    if 'index_build' in candidate_cost:
        candidate_cost['verification_after_index'] = candidate_cost['route'] - candidate_cost['index_build']
    if rank_paths is not None:
        result['one_slot_rank_sources'] = rank_paths
    return result


def parts(answer):
    return tuple(answer[k] for k in ('kind', 'answer_supported', 'diagnostic', 'claims', 'missing'))


def run_scale(phase, tiers, out, scratch):
    core = json.loads((path / 'frus-core.json').read_bytes())['sources']
    addition = score.read_gz(path / 'religious-pages.json.gz')['sources']
    packet = json.loads((path / 'frus-operator.json').read_bytes())
    expected = score.read_gz(path/'frus-released-reference.json.gz')
    original_ids = {row['id'] for row in core}
    direct = {'FRUS01-DIRECT-01','FRUS01-DIRECT-02'}
    protected = direct | {'FRUS01-DIRECT-05'}
    assert len(packet) == len(expected) == 77
    with ProcessPoolExecutor(max_workers=3) as pool:
        for tier in tiers:
            cases = packet if tier in (22,23) else [r for r in packet if r['id'] in protected]
            with TemporaryDirectory(dir=scratch, prefix=f'prefix-{tier}-') as temp:
                ledger = Path(temp)/'ledger'
                started = perf_counter()
                records = prior.prepare(ledger,core,addition[:tier-17])
                ready = perf_counter() - started
                before = prior.snapshot(ledger)
                raw = list(pool.map(probe, [(ledger,case,original_ids,prior.BOUNDS,'exact') for case in cases]))
                assert before == prior.snapshot(ledger)
            for row in raw:
                row['grade'] = grade(row, expected[row['id']], records,
                                     row['id'] in direct, phase=='baseline' and tier>22)
            write_json(out/f'{tier}.json.gz', {'tier':tier,'records':len(records),'import_seconds':ready,'cases':raw})
            print(tier, [(r['id'],r['grade']) for r in raw if r['id'] in protected], flush=True)
    for case in [c for c in packet if c['id'] in direct]:
        with TemporaryDirectory(dir=scratch, prefix='withdrawal-') as temp:
            ledger = Path(temp)/'ledger'
            prior.prepare(ledger,core,[])
            withdraw(ledger,'d157',when='2026-11-17T00:00Z')
            row=probe((ledger,case,original_ids,prior.BOUNDS,'exact'))
            answer=row.get('answer',{})
            row['passed']=(answer.get('kind')=='abstain' and not answer.get('claims')
                           and answer['diagnostic']['code'] in {
                              'documentary_response_target_unverified','documentary_subject_target_unverified'})
            write_json(out/(case['id']+'-withdrawn.json.gz'),row)


def grade(row, reference, records, direct, baseline_withhold):
    if 'execution_failure' in row:
        return 'execution_failure'
    ans = row['answer']
    if not all(score.valid(cite,records) for cite in score.citations(ans)):
        return 'citation_error'
    if direct:
        if baseline_withhold and ans['kind']=='abstain' and not ans['claims'] and ans['diagnostic']['code']=='reference_scan_budget':
            return 'baseline_reference_limit'
        return ('exact_link' if ans['kind']=='supported_answer' and score.signature(ans)==score.signature(reference)
                else 'direct_contract_changed')
    return 'exact_preserved' if parts(ans)==parts(reference) else 'paired_comparison_required'


def run_development(packet, out, scratch):
    cases = json.loads(packet.read_bytes())
    for case in cases:
        sources=deepcopy(case['sources'])
        mode=case['mode']
        if mode in {'duplicate-target','withdrawn-duplicate','duplicate-reference'}:
            dup=deepcopy(sources[0 if mode=='duplicate-reference' else 1])
            dup['id']='duplicate'
            sources.append(dup)
        if mode=='absent':
            sources.pop()
        if mode=='wrong-topic':
            sources[1]['text']=sources[1]['text'].replace(case['required'][2],'Unlisted assessment')
        if mode=='wrong-addressee':
            recipient=sources[1]['text'].splitlines()[0].split(' to ')[-1]
            sources[1]['text']=sources[1]['text'].replace(recipient,'Archivist Hayes',1)
        if mode=='wrapped-header':
            sources[1]['text']=sources[1]['text'].replace(' to ','\nto ',1)
        if mode=='quoted-heading':
            sources[1]['text']='Editorial note: '+sources[1]['text']
        if mode=='candidate-limit':
            sources[1]['text']+='\n'+'This is a repeated archival observation.\n'*1000
        bounds=prior.BOUNDS if mode!='display-limit' else {'max_passages':1,'max_chars':8000}
        with TemporaryDirectory(dir=scratch, prefix='control-') as temp:
            ledger=Path(temp)/'ledger'
            records=prior.prepare(ledger, sources, [])
            if mode=='withdrawn-duplicate':
                withdraw(ledger,'duplicate',when='2026-11-17T00:00Z')
            operator={'id':case['id'],'question':case['question']}
            row=probe((ledger,operator,{r['id'] for r in sources},bounds,mode))
        row['grade']=control_grade(case,row,records)
        print(case['id'],row['grade'], flush=True)
        write_json(out/(case['id']+'.json.gz'),row)


def control_grade(case,row, records):
    if 'execution_failure' in row:
        return 'execution_failure'
    ans=row['answer']
    support=ans.get('documentary_support') or {}
    stage=support.get(case['route']+'_stage',ans['diagnostic']['code'])
    expected=case['expected']
    if case['mode']=='duplicate-target':
        if len({'target','duplicate'} & set(row['one_slot_rank_sources']))>=2:
            return 'rank_contrast_failed'
    if expected=='proved':
        citations=score.citations(ans)
        quotes=' '.join(cite['quote'] for cite in citations)
        return ('pass' if ans['kind']=='supported_answer' and stage=='proved'
                and {cite['source_id'] for cite in citations}=={'from',case['target']}
                and all(score.valid(cite,records) for cite in citations)
                and all(required in quotes for required in case['required'])
                and ans['claims'][0]['proposition']['historical_truth_independently_verified'] is False
                else 'positive_contract_changed')
    if expected=='reference_verification' and case['route']=='response':
        expected='response_verification'
    return 'pass' if ans['kind']=='abstain' and not ans['claims'] and stage==expected else f'wrong_stop:{stage}'


def write_json(path, obj):
    with gzip.open(path,'xt',encoding='utf-8') as stream:
        json.dump(obj,stream,ensure_ascii=False,separators=(',',':'))
        stream.write('\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prior',type=Path,required=True)
    parser.add_argument('--scratch',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--phase',choices=('baseline','candidate'))
    parser.add_argument('--tiers',nargs='*',type=int,default=[22,23,58,100,500,1000])
    parser.add_argument('--fixture',type=Path)
    cli=parser.parse_args()
    path=cli.prior.resolve()
    sys.path.insert(0,str(path))
    import run_tier as prior
    import score_tier as score
    cli.out.mkdir()
    if cli.fixture:
        run_development(cli.fixture,cli.out,cli.scratch)
    else:
        run_scale(cli.phase,cli.tiers,cli.out,cli.scratch)
