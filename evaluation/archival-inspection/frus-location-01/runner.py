"""Read-only diagnostic with transparent, recorded native stage observers."""
from argparse import ArgumentParser
from contextlib import ExitStack
import hashlib
import html
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from mplpb_answers import documentary, documentary_verify as kernel, prose_retrieval, source_units
from mplpb_answers.body_text import body_text
from mplpb_answers.passage_admission import Budget
from mplpb_answers.passages import PassageIndex
from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import withdraw, write


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def passages(rows):
    return [{'id':p['source_id'],'start':p['body_start'],'end':p['body_start']+len(p['text']),
             'path':p['path'],'hash':p['hash']} for p in rows]


def certificate(value):
    return {key:value.get(key) for key in ('status','proofs','rejected','scan_complete','limits_reached')}


def observe_normal(root, question):
    index = PassageIndex(root,question)
    trace = {'goals':documentary.plan(question),'index':passages(index.passages),
             'live_sources':[{'id':r.id,'path':r.path,'hash':r.hash_actual,'chars':len(body_text(r.body_html))}
                             for r in index.records],'units':{}}
    for record in index.records:
        body=body_text(record.body_html)
        trace['units'][record.id]=[[start,end] for start,end,_ in kernel.units(body)]
    def observe(module,name,save):
        original = getattr(module,name)
        def wrapper(*args,**kwargs):
            value=original(*args,**kwargs)
            save(value,args)
            return value
        return patch.object(module,name,wrapper)
    with ExitStack() as stack:
        stack.enter_context(observe(prose_retrieval,'retrieve',
            lambda value,args:trace.update(ranked=passages(value['passages']))))
        stack.enter_context(observe(source_units,'expand',
            lambda value,args:trace.update(expanded=passages(value[0]),context_limits=value[1])))
        stack.enter_context(observe(documentary,'propose',
            lambda value,args:trace.update(proposed=value,proposal_input=passages(args[1]))))
        stack.enter_context(observe(kernel,'check',
            lambda value,args:trace.update(native=certificate(value),admitted=args[1])))
        answer = answer_query(root,question,max_passages=12,max_chars=8000).contract
    return {'answer':answer,'trace':trace}


def supplied(root,case):
    index = PassageIndex(root,case['question'])
    spans=[]
    proposals=[]
    for mark in case['spans']:
        records=[r for r in index.records if r.id==mark['source_id']]
        if len(records)!=1:
            continue
        record=records[0]
        body=body_text(record.body_html)
        lo,hi=mark['start'],mark['end']
        if body[lo:hi]!=mark['quote']:
            continue
        span=kernel.citation(record,body,lo,hi)
        spans.append(span)
        proposals.append({'kind':'literal_location','source_id':record.id,'path':record.path,
                          'hash':record.hash_actual,'start':lo,'end':hi,'quote':body[lo:hi]})
    budget=Budget(index,12,8000)
    placed=bool(spans) and budget.offer(spans,'diagnostic_exact_supplied_source_spans')
    result=certificate(kernel.check(index,proposals if placed else []))
    return {'supplied':len(proposals),'admitted':placed,'native':result,
            'verified_question_obligation':any(
                proof['proposition'].get('question_obligations_verified') is True
                and proof['proposition'].get('verified_question')==case['question']
                for proof in result['proofs'] or [])}


def main():
    parser=ArgumentParser(description=__doc__)
    for name in ('corpus','operator','out'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--supplied',action='store_true')
    args=parser.parse_args()
    rows=[]
    sources=json.loads(args.corpus.read_bytes())['sources']
    for case in json.loads(args.operator.read_bytes()):
        try:
            with TemporaryDirectory(prefix='frus-location-ledger-') as root:
                for source in sources:
                    write(root,doc_id=source['id'],title=source['original_path'],
                          scope='original historical document',origin='machine',when='2026-11-16T00:00Z',
                          body_html='<pre>'+html.escape(source['text'])+'</pre>')
                if 'withdraw' in case:
                    withdraw(root,case['withdraw'],when='2026-11-17T00:00Z')
                result=supplied(root,case) if args.supplied else observe_normal(root,case['question'])
            rows.append({'id':case['id'],**result})
        except Exception as error:
            rows.append({'id':case['id'],'error':repr(error)})
    with args.out.open('x') as output:
        json.dump({'schema':'frus-location-trace-v1','phase':'supplied' if args.supplied else 'normal',
                   'operator_sha256':digest(args.operator),'corpus_sha256':digest(args.corpus),'rows':rows},
                  output,ensure_ascii=False)
        output.write('\n')


if __name__=='__main__':
    main()
