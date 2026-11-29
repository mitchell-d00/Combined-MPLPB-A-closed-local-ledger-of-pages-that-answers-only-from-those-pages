"""Read-only connected-collection worker with durable, bounded resume."""
import argparse
from contextlib import ExitStack
from datetime import date
from itertools import islice
import json
import os
from pathlib import Path
import re
import sys
from time import perf_counter
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'byte-readback'))
from core import (BOUNDS, PROFILE, all_citations, compact_visit, deps, digest, read,
                  source_in_view, view, witnesses)

from mplpb_answers.body_text import body_text
from mplpb_answers.documentary_response import _DAY, _heading
from mplpb_answers.documentary_verify import _date_value
from mplpb_answers.passages import PassageIndex
from mplpb_answers.pipeline import answer_query
from mplpb_work.historical_verifier import verification_snapshot
from mplpb_work.source_mapping import anchor
from test_tools.chronos import Chronos


LOC=Path(__file__).resolve().parent
UNRESOLVED=('delivery','reading','agreement','execution')
DATE_REPORT=re.compile(rf'The visit occurred on (?P<date>{_DAY})\.')


class LimitExhausted(Exception):
    pass


class Meter:
    def __init__(self, limits, ledger, corpus, spent, entered):
        self.limits=limits
        self.spent=dict(spent)
        self.ledger=ledger.resolve()
        self.corpus=corpus.resolve()
        self.start=entered

    def used(self):
        return {**self.spent,'seconds':self.spent['seconds']+perf_counter()-self.start}

    def remaining(self, spent):
        return {k:max(v-spent[k],0) for k,v in self.limits.items()}

    def check_time(self):
        if self.used()['seconds']>self.limits['seconds']:
            raise LimitExhausted('seconds')

    def charge(self,key,amt):
        self.check_time()
        if self.spent[key]+amt>self.limits[key]:
            raise LimitExhausted(key)
        self.spent[key]+=amt

    def reader(self, func):
        def checked(path,*args,**kwargs):
            if path.suffix=='.html':
                resolved=path.resolve()
                kind=('ledger_bytes' if resolved.is_relative_to(self.ledger) else
                      'original_bytes' if resolved.is_relative_to(self.corpus) else None)
                if kind:
                    self.charge(kind,path.stat().st_size)
                    self.charge('read_calls',1)
            return func(path,*args,**kwargs)
        return checked


def choose_check(requested, saved, meter):
    if requested!='reverify_exact_witnesses':
        return {'stage':'effect_retry_withheld','reason':'Only the declared read-only check is available.'}
    if saved is not None and saved['next_check']!=requested:
        return {'stage':'checkpoint_dependency_changed','reason':'Stored next check differs.'}
    if meter.remaining(meter.used())['native_calls']<1:
        return {'stage':'budget_exhausted','reason':'No remaining native proof call.'}
    return None


def cite_line(record,line):
    return anchor({'source_id':record.id,'path':record.path,'hash':record.hash_actual,
                   'body_start':line.start(),'text':line[0]})


class CollectionChronos(Chronos):
    """Use the released Chronos read traversal with an exact HTML source adapter."""

    def __init__(self,index,corpus,imported,observed,seed):
        self.collection=index.root
        self.question=index.question
        self.originals=corpus
        self.imported=imported
        self.snapshot=verification_snapshot(self.collection,self.question,'internal')
        self.events={}
        self.citations={}
        self.pins={}
        self.nodes={'reader':{'id':'reader','label':'Native reader'}}
        self.catalog={'links':[]}
        for record in index.records:
            if record.id not in observed:
                continue
            canonical=body_text(record.body_html)
            lines=list(re.finditer(r'[^\n]+',canonical))
            heading=_heading(record,list(islice(lines,3)))
            if heading:
                _,printed,start=heading
                iso=date(**printed).isoformat()
                role='referring_dateline' if record.id==seed else 'candidate_dateline'
                self.observe(record,lines[start],role,iso)
            for line in lines:
                match=DATE_REPORT.fullmatch(line[0])
                if match:
                    printed=_date_value(match['date'])
                    if printed and printed.get('year') is not None:
                        self.observe(record,line,'event_date_report',date(**printed).isoformat())
        self.index={'snapshot':digest(self.snapshot),'inputs':{'docs/gremlin/map.json':'lab-collection-view'},
                    'coverage':{'source':len(self.events),'project':0},'unresolved':[]}

    def observe(self,record,line,role,literal):
        ident=f'{record.id}:{line.start()}'
        pointer=cite_line(record,line)
        self.citations[ident]=pointer
        self.pins[ident]={'source_id':record.id,'path':record.path,'revision':record.hash_actual,
                          'canonical_start':line.start(),'canonical_end':line.end()}
        self.events[ident]={'id':ident,'timeline':'source','event_kind':'printed_date',
                            'subjects':['reader'],'times':[{'role':role,'literal':literal}],
                            'evidence_refs':[ident],
                            'assessment':{'basis':'exact printed appearance','event_truth_verified':False}}

    def freshness(self):
        current=verification_snapshot(self.collection,self.question,'internal')
        return 'current' if current==self.snapshot else 'stale'

    def _source(self,row,ledger,profile,scope):
        if ledger!=self.collection or profile!='internal' or scope!=self.question:
            return {'status':'scope_or_profile_mismatch'}
        index=PassageIndex(ledger,scope,PROFILE)
        pointer=self.citations[row['id']]
        raw=source_in_view(index,self.originals,self.imported,pointer)
        return {'status':'verified_printed_witness','citation':pointer,'raw':raw,'_snapshot':self.snapshot}


def collection_map(index,directory,appendix):
    records=[{'id':r.id,'path':r.path,'revision':r.hash_actual} for r in index.records]
    entries=[{
        'state':'declared' if row.kind in {'identifier','reference'} else 'suggested',
        'kind':row.kind,'chunk':row.chunk,'terms':row.keys,
        'pointer':anchor({'source_id':row.identity[1],'path':row.identity[0],'hash':row.identity[2],
                          'body_start':row.start,'text':row.quote}),
    } for row in appendix.entries]
    return {'records':records,'chunks':[{'id':c.identity,'members':[m.identity[1] for m in c.members]}
                                      for c in directory.chunks],
            'observations':entries}


def normalized(answer):
    return {k:answer[k] for k in ('kind','text','claims','missing','diagnostic','answer_supported')}


def probe(ledger,corpus,receipt,operator,adapter,meter,pause):
    question=operator['question']
    seed=operator['seed']
    available=meter.remaining(meter.used())['chunks']
    # The existing navigation adapter can spend up to three chunk visits.
    if available<3:
        raise LimitExhausted('chunks')
    index,directory,appendix,observed=view(ledger,question,adapter,seed)
    if observed['status']!='current':
        return {'stage':'coverage_unavailable','answer':None,'claims':[],'raw_witnesses':[]}
    visit=compact_visit(observed)
    meter.charge('chunks',len(visit['chunks']))
    identified={ident for chunk in visit['chunks'] for ident in chunk}
    timeline=CollectionChronos(index,corpus,receipt,identified,seed).read(
        ledger=ledger,profile='internal',scope=question,timeline='source')
    if not index.unchanged() or timeline['status']!='ok':
        return {'stage':'coverage_unavailable','answer':None,'claims':[],'raw_witnesses':[]}
    reports=sorted({time['literal'] for row in timeline['events'] for time in row.get('times',[])
                   if time['role']=='event_date_report'})
    date_state={0:'no_printed_event_date',1:'one_printed_date'}.get(len(reports),'conflicting_printed_dates')
    graph=collection_map(index,directory,appendix)
    findings={'stage':'checkpoint_before_proof','answer':None,'claims':[],'raw_witnesses':[],
              'date_state':date_state,'reported_dates':reports,'timeline':timeline,
              'map':graph,'navigation':visit}
    if pause:
        return findings

    meter.charge('native_calls',1)
    answer=answer_query(ledger,question,PROFILE,**BOUNDS).contract
    stage=(answer.get('documentary_support') or {}).get('response_stage',answer['diagnostic']['code'])
    if not index.unchanged():
        return {'stage':'source_changed','answer':None,'claims':[],'raw_witnesses':[]}
    findings.update(stage=stage,answer=normalized(answer))
    if not answer['answer_supported']:
        assert not answer['claims']
        return findings
    citations=all_citations(answer)
    current={(r.id,r.path,r.hash_actual):body_text(r.body_html) for r in index.records}
    for cite in citations:
        content=current[(cite['source_id'],cite['path'],cite['hash'])]
        assert content[cite['body_start']:cite['body_end']]==cite['quote']
    raw_receipts=[{'canonical':cite,'original':source_in_view(index,corpus,receipt,cite)}
                  for cite in witnesses(answer)]
    if not index.unchanged():
        return {'stage':'source_changed','answer':None,'claims':[],'raw_witnesses':[]}
    findings.update(claims=answer['claims'],raw_witnesses=raw_receipts)
    graph['observations'].append({'state':'native_verified',
        'native_proof_sha256':digest(findings['answer']),
        'snapshot':index.gate.corpus_snapshot,
        'witness_dependencies':raw_receipts})
    return findings


def persist(path,data):
    scratch=path.with_suffix('.pending')
    with scratch.open('xb') as out:
        out.write((json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode())
        out.flush()
        os.fsync(out.fileno())
    os.link(scratch,path)
    scratch.unlink()
    fd=os.open(path.parent,os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def dependency_binding(exported, runtime):
    repository=LOC.parents[3]
    seal=read(LOC/'DEPENDENCIES.json')
    body=exported/'evaluation/archival-inspection'
    observed={}
    matched=seal['runtime_commit']==runtime
    for prefix,root,files in (
        ('released',repository,seal['released_files']),
        ('exported',body,seal['exported_files']),
    ):
        for name,expected in files.items():
            path=root/name
            found=digest(path.read_bytes()) if path.is_file() else None
            observed[f'{prefix}/{name}']=found
            matched &= found==expected
    for name in ('session.py','driver.py','../byte-readback/core.py','DEPENDENCIES.json'):
        observed[f'lab/{name}']=digest((LOC/name).read_bytes())
    for name,module in tuple(sys.modules.items()):
        if name.startswith(('mplpb_answers.','mplpb_combined.','mplpb_work.')) or name in {
                'test_tools.chronos','test_tools.gremlin','tools.source_roundtrip','tools.unprepared_sources'}:
            path=getattr(module,'__file__',None)
            matched &= path is not None and Path(path).resolve().is_relative_to(repository)
    return digest(observed),matched


def run(args):
    entered=perf_counter()
    op=read(LOC/'operator.json')
    case=next(c for c in op['cases'] if c['id']==args.case)
    assert op['profile']=='internal' and op['native_budget']==BOUNDS
    corpus=(LOC.parent/'byte-readback/originals' if case['corpus']=='originals'
            else LOC/'fixtures'/case['corpus'])
    ledger=args.work/'ledger'
    receipt=read(ledger/'import-receipt.json')
    cfg=dict(phase_goal=op['goal'],question=op['question'],profile='internal',runtime=op['runtime'],
             input_manifest=digest((corpus/'corpus-manifest.json').read_bytes()),
             import_receipt=digest(receipt), study_freeze=digest((LOC/'FREEZE.json').read_bytes()),
             operator=digest(op),byte_receipt=digest((LOC.parent/'byte-readback/evidence/first.json').read_bytes()))
    code_pin, trusted=dependency_binding(args.deps,op['runtime'])
    cfg['dependency_sha256']=code_pin
    limits={**op['budgets'],'native_calls':case['native_calls']}
    saved=None
    if args.phase!='first':
        raw=(args.work/'checkpoint.json').read_bytes()
        assert digest(raw)==args.parent
        saved=json.loads(raw)
        assert saved['limits']==limits
        assert saved['remaining']=={k:max(v-saved['spent'][k],0) for k,v in limits.items()}
    meter=Meter(limits,ledger,corpus,saved['spent'] if saved else {key:0 for key in limits},entered)
    decision=choose_check(args.next,saved,meter)
    if not trusted or saved is not None and saved['input']!=cfg:
        decision={'stage':'checkpoint_dependency_changed','reason':'Current dependency bytes do not match the checked identity.'}
    effect_status='indeterminate' if case['retry_marker'] else 'disabled'
    with ExitStack() as hooks:
        for name in ('read_text','read_bytes'):
            hooks.enter_context(patch.object(Path,name,meter.reader(getattr(Path,name))))
        snapshot=None
        try:
            snapshot=verification_snapshot(ledger,op['question'],'internal')
            if saved and snapshot!=saved['snapshot']:
                decision={'stage':'source_changed','reason':'Current eligible snapshot differs.'}
            if decision:
                findings={**decision,'answer':None,'claims':[],'raw_witnesses':[]}
            else:
                if saved:
                    # Reread the saved exact dependencies before relying on the
                    # original findings or spending the final native proof call.
                    index=PassageIndex(ledger,op['question'],PROFILE)
                    for witness in saved['findings']['raw_witnesses']:
                        raw=source_in_view(index,corpus,receipt,witness['canonical'])
                        assert raw==witness['original']
                adapter=deps(args.deps)
                findings=probe(ledger,corpus,receipt,op,adapter,meter,
                               args.phase=='first' and case['pause'])
                if verification_snapshot(ledger,op['question'],'internal')!=snapshot:
                    findings={'stage':'source_changed','answer':None,'claims':[],'raw_witnesses':[]}
                meter.check_time()
        except LimitExhausted as error:
            findings=dict(stage='budget_exhausted',reason=str(error),answer=None,claims=[],raw_witnesses=[])
    spent=meter.used()
    result={'schema':'connected-collection-checkpoint-v1','pid':os.getpid(),'case':case['id'],
            'input':cfg,'snapshot':snapshot,'parent_checkpoint_sha256':args.parent,
            'findings':findings,'unresolved':list(UNRESOLVED),'spent':spent,
            'remaining':meter.remaining(spent),'limits':limits,
            'next_check':'reverify_exact_witnesses',
            'choice':{'selected':'reverify_exact_witnesses','competing':'automatic_effect_retry',
                      'reason':'The exact dependency recheck addresses the documentary goal within the declared read-only scope.'},
            'effects':{'status':effect_status,'automatic_retry':'withheld','attempts':0}}
    out=args.work/('checkpoint.json' if args.phase=='first' else ('resume.json' if args.phase=='resume' else 'effect-denial.json'))
    persist(out,result)
    if case['pause'] and args.phase=='first':
        print('CHECKPOINT_DURABLE_BEFORE_PROOF',flush=True)
        sys.stdin.buffer.read(1)
        raise SystemExit('Interruption driver was expected to stop this worker after checkpoint.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',required=True)
    parser.add_argument('--deps',type=Path,required=True)
    parser.add_argument('--work',type=Path,required=True)
    parser.add_argument('--phase',choices=('first','resume','retry-effect'),required=True)
    parser.add_argument('--parent')
    parser.add_argument('--next',default='reverify_exact_witnesses')
    run(parser.parse_args())
