"""Run sealed questions on one read-only Pantheon tier using the native reader."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
import gzip
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import resource
import shutil
import tempfile
from time import perf_counter, process_time
from unittest.mock import patch

from mplpb_answers import documentary, documentary_verify as kernel, prose_retrieval
from mplpb_answers.body_text import body_text
from mplpb_answers.passages import PassageIndex
from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import Ledger, write
from mplpb_combined.reader import PROFILES

PROFILE=PROFILES['internal']
BOUNDS={'max_passages':12,'max_chars':8000}


def digest(raw):
    return sha256(raw).hexdigest()


def pack_spans(passages):
    return [[p['source_id'],p['body_start'],p['body_start']+len(p['text'])] for p in passages]


def snapshot(ledger):
    return {p.name:digest(p.read_bytes()) for p in ledger.glob('*.html')}


def prepare(ledger, core, additions):
    records={}
    ledger.mkdir()
    for row,scope in (
        *((row,'original historical document') for row in core),
        *((row,'original religious edition page') for row in additions),
    ):
        with tempfile.TemporaryDirectory(prefix='pantheon-import-') as folder:
            record=write(folder,doc_id=row['id'],title=row['original_path'],scope=scope,
                         origin='machine',when='2026-11-16T00:00Z',body_html='<pre>'+escape(row['text'])+'</pre>')
            projection=body_text(record.body_html)
            assert record.id not in records
            assert not (ledger/record.path).exists()
            shutil.copyfile(Path(folder)/record.path,ledger/record.path)
            records[record.id]={'path':record.path,'revision':record.hash_actual,
                                'body_sha256':digest(projection.encode()),'body':projection}
    errors=[finding.message for finding in Ledger(ledger).findings() if finding.level=='error']
    if errors:
        raise ValueError(f'Pantheon ledger findings: {errors}')
    return records


def probe(args):
    root,case,core=args
    trace={'indices':[],'ranking':[],'native_proposals':0,'native_admitted':0,
           'limits':[],'proof_checks':[]}
    init,retrieve=PassageIndex.__init__,PassageIndex.retrieve
    prose,propose,check=prose_retrieval.retrieve,documentary.propose,kernel.check

    def observe_index(index,*args,**kwargs):
        init(index,*args,**kwargs)
        trace['indices'].append({
            'records':len(index.records),'indexed_passages':len(index.passages),
            'indexed_characters':sum(len(p['text']) for p in index.passages),
            'core_eligible':[rec.id for rec in index.records if rec.id in core],
            'core_spans':pack_spans(p for p in index.passages if p['source_id'] in core),
        })

    def rank_pack(pack):
        trace['ranking'].append({'rule':pack.get('ranking'),'spans':pack_spans(pack['passages'])})
        return pack

    def observe_rank(index,*args,**kwargs):
        return rank_pack(retrieve(index,*args,**kwargs))

    def observe_prose(*args,**kwargs):
        return rank_pack(prose(*args,**kwargs))

    def observe_proposals(*args,**kwargs):
        result=propose(*args,**kwargs)
        trace['native_proposals']+=len(result)
        return result

    def observe_check(index,proposals,**kwargs):
        result=check(index,proposals,**kwargs)
        trace['native_admitted']+=len(proposals)
        trace['limits'].extend(result.get('limits_reached',[]))
        trace['proof_checks'].append({'status':result.get('status'),'proof_count':len(result.get('proofs',[])),
                                     'scan_complete':result.get('scan_complete')})
        return result

    began,cpu=perf_counter(),process_time()
    result={'id':case['id'],'trace':trace}
    try:
        assert case.get('bounds',BOUNDS)==BOUNDS
        with ExitStack() as stack:
            for obj,name,observer in (
                (PassageIndex,'__init__',observe_index), (PassageIndex,'retrieve',observe_rank),
                (prose_retrieval,'retrieve',observe_prose), (documentary,'propose',observe_proposals),
                (kernel,'check',observe_check),
            ):
                stack.enter_context(patch.object(obj,name,observer))
            result['answer']=answer_query(root,case['question'],PROFILE,**BOUNDS).contract
    except Exception as error:
        result['execution_failure']=repr(error)
    result['wall_seconds']=perf_counter()-began
    result['cpu_seconds']=process_time()-cpu
    result['process_peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tier',type=int,choices=(17,100,500,1000),required=True)
    parser.add_argument('--track',choices=('frus','religious'),required=True)
    parser.add_argument('--spec',type=Path,required=True)
    parser.add_argument('--scratch',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    here,tier=args.spec,args.tier
    core=json.loads((here/'frus-core.json').read_bytes())['sources']
    additions=json.loads(gzip.decompress((here/'religious-pages.json.gz').read_bytes()))['sources'][:tier-17]
    row_path=here/f'{args.track}-operator.json'
    questions=json.loads(row_path.read_bytes())
    args.scratch.mkdir()
    ledger=args.scratch/'ledger'
    started=perf_counter()
    records=prepare(ledger,core,additions)
    import_seconds=perf_counter()-started
    first=snapshot(ledger)
    representative=PassageIndex(ledger,questions[0]['question'],PROFILE)
    label={
        'tier_target':tier,'printed_pages':17+len(additions),'records':len(records),'track':args.track,
        'operator_sha256':digest(row_path.read_bytes()),'runtime_release':json.loads((here/'released-runtime.json').read_bytes())['main'],
        'import_seconds':import_seconds,'ledger_html_bytes':sum(p.stat().st_size for p in ledger.glob('*.html')),
        'bounds':BOUNDS,'profile':PROFILE.name,'diagnostic_index':{
         'question':questions[0]['id'],'eligible_records':len(representative.records),
         'passages':len(representative.passages),'canonical_passage_characters':sum(len(p['text']) for p in representative.passages),
        },
        'records_by_id':{ident:{k:v for k,v in info.items() if k!='body'} for ident,info in records.items()},
    }
    core_ids={row['id'] for row in core}
    with gzip.open(args.out,'xt',encoding='utf-8') as out:
        out.write(json.dumps({'tier':label},separators=(',',':'))+'\n')
        out.flush()
        with ProcessPoolExecutor(max_workers=3) as pool:
            for row in pool.map(probe,((ledger,q,core_ids) for q in questions)):
                out.write(json.dumps(row,ensure_ascii=False,separators=(',',':'))+'\n')
                out.flush()
        assert first==snapshot(ledger),'Native query modified its source ledger'
        out.write(json.dumps({'completed':len(questions),'wall_seconds':perf_counter()-started,'ledger_unchanged':True})+'\n')
    # Full canonical projections support detached coordinate check without reopening answers.
    with gzip.open(args.scratch/'projections.json.gz','xt',encoding='utf-8') as output:
        json.dump(records,output,ensure_ascii=False,separators=(',',':'))
    print(json.dumps({'track':args.track,'tier':tier,'printed_pages':17+len(additions),'queries':len(questions),
                      'wall_seconds':perf_counter()-started}))


if __name__=='__main__':
    main()
