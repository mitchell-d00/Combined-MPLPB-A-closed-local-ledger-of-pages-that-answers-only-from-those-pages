"""Run the bounded Argus comparison against the separately verified flat reader."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from copy import deepcopy
from dataclasses import replace
import gzip
from html import escape
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch

from mplpb_answers import documentary_reference_index as flat
from mplpb_answers import documentary_response, documentary_subject
from mplpb_answers.passage_admission import Budget
from mplpb_combined.ledger import Ledger, withdraw, write

WHEN = '2026-11-17T00:00Z'
DIRECT = {'FRUS01-DIRECT-01', 'FRUS01-DIRECT-02'}
CONTROL = DIRECT | {'FRUS01-DIRECT-05'}
DIR_CONTROLS = {'missing-chunk', 'stale-chunk', 'aggregate-limit'}
MUTATIONS = {'insert-after-lookup', 'withdraw-after-lookup', 'supersede-after-lookup'}


def unpack(path):
    with gzip.open(path, 'rt', encoding='utf-8') as stream:
        return json.load(stream)


def save(path, value):
    with gzip.open(path, 'xt', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, separators=(',', ':'))
        stream.write('\n')


def normal(answer):
    keys = ('kind', 'answer_supported', 'diagnostic', 'claims', 'missing', 'text')
    return {key: answer[key] for key in keys}


def probe(args):
    ledger, case, sources, mode, mutation = args
    stats = []
    mutated = False

    def route_build(index, predicate):
        started = perf_counter()
        if arm == 'flat':
            result = base_build(index, predicate)
        else:
            directory = chunks.build(index)
            if mode in {'missing-chunk','stale-chunk'}:
                affected = next(i for i,c in enumerate(directory.chunks)
                                if any(item.identity[1]=='c-duplicate' for item in c.members))
                units = list(directory.chunks)
                if mode=='missing-chunk':
                    units.pop(affected)
                else:
                    units[affected] = replace(units[affected], complete=False)
                directory = replace(directory, chunks=tuple(units))
            result = chunks.resolve(index, directory, max_chunks=1 if mode=='aggregate-limit' else None)
        stats.append({'seconds':perf_counter()-started, 'counts':result.counts})
        return result

    offer = Budget.offer
    def mutate(self, *args, **kwargs):
        nonlocal mutated
        admitted = offer(self, *args, **kwargs)
        if admitted and not mutated:
            if mode == 'insert-after-lookup':
                # The first directory never saw this eligible intact appearance.
                write(ledger,title='Unlinked duplicate',scope='original memorandum',
                      body_html='<pre>'+escape(mutation)+'</pre>',doc_id='c-duplicate',
                      origin='machine',when=WHEN)
            elif mode == 'withdraw-after-lookup':
                withdraw(ledger,'b-target',when=WHEN)
            else:
                write(ledger,title='New revision',scope='original memorandum',
                      body='Replacement text.',doc_id='d-replacement',
                      supersedes=['b-target'],when=WHEN)
            mutated=True
        return admitted

    with ExitStack() as stack:
        stack.enter_context(patch.object(flat,'build',route_build))
        if mode in MUTATIONS:
            stack.enter_context(patch.object(Budget,'offer',mutate))
        output = prior.probe((ledger,case,sources))
    output.update(routing_observations=stats, source_mutation=mutated)
    return output


def execute(tiers, out, scratch):
    core = json.loads((previous/'frus-core.json').read_bytes())['sources']
    extras = score.read_gz(previous/'religious-pages.json.gz')['sources']
    packet = json.loads((previous/'frus-operator.json').read_bytes())
    expected = score.read_gz(previous/'frus-released-reference.json.gz')
    original_ids = {s['id'] for s in core}
    assert len(packet)==77
    with ProcessPoolExecutor(max_workers=3) as pool:
        for tier in tiers:
            cases = packet if tier in (22,23) else [c for c in packet if c['id'] in CONTROL]
            with TemporaryDirectory(dir=scratch, prefix='argus-scale-') as root:
                ledger=Path(root)/'ledger'
                records=prior.prepare(ledger,core,extras[:tier-17])
                before=prior.snapshot(ledger)
                rows=list(pool.map(probe,[(ledger,c,original_ids,'exact',None) for c in cases]))
                assert before == prior.snapshot(ledger)
            for row in rows:
                row['all_citations_exact']=all(score.valid(c,records) for c in score.citations(row['answer']))
                if row['id'] in DIRECT:
                    row['expected_exact_link'] = (row['answer']['kind']=='supported_answer' and
                        score.signature(row['answer'])==score.signature(expected[row['id']]))
            save(out/f'scale-{tier}.json.gz',rows)
            print(arm,tier,'queries',len(rows),flush=True)
    for c in [c for c in packet if c['id'] in DIRECT]:
        with TemporaryDirectory(dir=scratch, prefix='argus-withdrawn-') as root:
            ledger=Path(root)/'ledger'
            prior.prepare(ledger,core,[])
            withdraw(ledger,'d157',when=WHEN)
            row=probe((ledger,c,original_ids,'exact',None))
            assert row['answer']['kind']=='abstain' and not row['answer']['claims']
        save(out/(c['id']+'-withdrawn.json.gz'),row)


def stage(test,row):
    if 'execution_failure' in row:
        return 'execution_failure'
    answer=row['answer']
    return (answer.get('documentary_support') or {}).get(
        test['route']+'_stage', answer['diagnostic']['code'])


def grade(test,row,records):
    actual=stage(test,row)
    if actual != test['expected']:
        return False
    ans=row['answer']
    if actual!='proved':
        return ans['kind']=='abstain' and not ans['claims']
    witnesses=score.citations(ans)
    combined=' '.join(c['quote'] for c in witnesses)
    return (ans['kind']=='supported_answer' and {c['source_id'] for c in witnesses}=={'a-reference','b-target'}
            and all(score.valid(c,records) for c in witnesses)
            and all(text in combined for text in test['required']))


def fixtures(path,out,scratch):
    for test in json.loads(path.read_bytes()):
        mode=test['mode']
        if arm=='flat' and mode in DIR_CONTROLS:
            continue
        case={'question':test['question'],'id':test['id']}
        sources=deepcopy(test['sources'])
        if mode in {'duplicate-target','withdrawn-duplicate','missing-chunk','stale-chunk'}:
            copy=deepcopy(sources[1])
            copy['id']='c-duplicate'
            sources.append(copy)
        ids={s['id'] for s in sources}
        with TemporaryDirectory(dir=scratch,prefix='argus-fixture-') as root:
            ledger=Path(root)/'ledger'
            records=prior.prepare(ledger,sources,[])
            before_withdrawal = None
            if mode=='withdrawn-duplicate':
                before_withdrawal = probe((ledger,case,ids,'exact',None))
                withdraw(ledger,'c-duplicate',when=WHEN)
                assert 'c-duplicate' not in {record.id for record in Ledger(ledger).servable()}
            result=probe((ledger,case,ids,mode,sources[1]['text']))
            result['grade']=grade(test,result,records)
            if before_withdrawal is not None:
                result['before_withdrawal'] = before_withdrawal
                result['grade'] &= (stage(test,before_withdrawal)=='target_verification'
                    and not before_withdrawal['answer']['claims']
                    and before_withdrawal['answer']['documentary_support']['eligible_target_count']==2)
            if mode=='insert-after-lookup':
                current=probe((ledger,case,ids|{'c-duplicate'},'exact',None))
                result['next_read']=current
                result['grade'] &= (result['source_mutation']
                    and stage(test,current)=='target_verification'
                    and not current['answer']['claims']
                    and current['answer']['documentary_support']['eligible_target_count']==2)
        save(out/(test['id']+'.json.gz'),result)
        print(arm,test['id'],result['grade'],flush=True)


def performance(out,scratch):
    core=json.loads((previous/'frus-core.json').read_bytes())['sources']
    extras=score.read_gz(previous/'religious-pages.json.gz')['sources']
    cases=[c for c in json.loads((previous/'frus-operator.json').read_bytes()) if c['id'] in DIRECT]
    timings={}
    with TemporaryDirectory(dir=scratch,prefix='argus-performance-') as root:
        ledger=Path(root)/'ledger'
        prior.prepare(ledger,core,extras)
        def indices():
            return [prior.PassageIndex(ledger,c['question'],prior.PROFILE) for c in cases]
        for i,(case,index) in enumerate(zip(cases,indices(),strict=True)):
            certify=(documentary_response if case['id'].endswith('01') else documentary_subject).verify
            predicate=documentary_response._could_be_document
            def measure_value(callback):
                start=perf_counter()
                value=callback()
                return value,perf_counter()-start
            base, flat_build=measure_value(lambda:base_build(index,predicate))
            catalog, chunk_build=measure_value(lambda:chunks.build(index))
            row={'flat_build_s':flat_build,'chunk_build_s':chunk_build,
                 'flat_reused':[],'chunk_reused':[]}
            arms={'flat_reused':lambda *args:base,
                  'chunk_reused':lambda active,*args:chunks.resolve(active,catalog)}
            for iteration in range(13):
                order=list(arms) if iteration%2==0 else list(reversed(arms))
                for name in order:
                    with patch.object(flat,'build',arms[name]):
                        result,elapsed=measure_value(lambda:certify(index,12,8000))
                    assert result[0]=='supported_answer'
                    if iteration:
                        row[name].append(elapsed)
            timings[case['id']]=row
        withdraw(ledger,extras[-1]['id'],when=WHEN)
        for case,index in zip(cases,indices(),strict=True):
            predicate=documentary_response._could_be_document
            _,a=measure_value(lambda:base_build(index,predicate))
            _,b=measure_value(lambda:chunks.build(index))
            timings[case['id']].update(flat_rebuild_s=a,chunk_rebuild_s=b)
    (out/'efficiency.json').write_text(json.dumps(timings,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--arm',choices=('flat','chunk'),required=True)
    parser.add_argument('--prior',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--scratch',type=Path,required=True)
    parser.add_argument('--fixture',type=Path)
    parser.add_argument('--bench',action='store_true')
    cli=parser.parse_args()
    previous=cli.prior.resolve()
    sys.path.insert(0,str(previous))
    import run_tier as prior
    import score_tier as score
    arm=cli.arm
    if arm=='chunk':
        import chunk_directory as chunks
    base_build=flat.build
    cli.out.mkdir()
    if cli.fixture:
        fixtures(cli.fixture,cli.out,cli.scratch)
    elif cli.bench:
        performance(cli.out,cli.scratch)
    else:
        execute((22,23,58,100,500,1000),cli.out,cli.scratch)
