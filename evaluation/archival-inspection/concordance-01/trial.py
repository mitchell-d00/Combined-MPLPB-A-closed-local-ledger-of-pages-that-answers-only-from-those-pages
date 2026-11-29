"""Execute frozen navigation queries separately from detached witness scoring."""
import argparse
from copy import deepcopy
from dataclasses import replace
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch

from mplpb_answers import documentary_reference_index as flat
from mplpb_combined.ledger import withdraw


PADDING = '\nSupplemental register: ' + 'archival material ' * 925


def write(path, value):
    with gzip.open(path, 'xt', encoding='utf-8') as stream:
        json.dump(value,stream,ensure_ascii=False)
        stream.write('\n')


def execute(operator, out, prior, chunks, appendix, scratch):
    for case in json.loads(operator.read_bytes()):
        src=deepcopy(case['sources'])
        for record in src:
            record['text']+=PADDING
        logs={}
        with TemporaryDirectory(dir=scratch, prefix='navigation-') as temp:
            ledger=Path(temp)/'ledger'
            prior.prepare(ledger,src,[])
            source_state=prior.snapshot(ledger)
            def make_view():
                started=perf_counter()
                index=prior.PassageIndex(ledger,case['question'],prior.PROFILE)
                initial=perf_counter()-started
                started=perf_counter()
                directory=chunks.build(index)
                directory_seconds=perf_counter()-started
                started=perf_counter()
                tab=appendix.build(index,directory)
                construction=perf_counter()-started
                return index,directory,tab,dict(initial_passage_index_s=initial,
                    chunk_build_s=directory_seconds,appendix_build_s=construction,
                    appendix_entries=len(tab.entries),appendix_projection_characters=tab.projected)
            if case['withdraw']:
                old_index, old_directory, old_appendix, old_cost=make_view()
                for ident in case['withdraw']:
                    withdraw(ledger,ident,when='2026-11-17T00:00Z')
                assert not old_index.unchanged()
                logs['before_withdrawal_build']=old_cost
                logs['old_view_refused']=appendix.navigate(
                    prior.PassageIndex(ledger,case['question'],prior.PROFILE),
                    old_directory,old_appendix,case['seed'],True)['status']
                source_state=prior.snapshot(ledger)
            index,directory,tab,logs['current_build']=make_view()
            for hints in (False,True):
                mark='on' if hints else 'off'
                started=perf_counter()
                logs[mark]=appendix.navigate(index,directory,tab,case['seed'],hints)
                logs[mark]['navigation_s']=perf_counter()-started
                # Put the advisory lookup on the real native path without
                # changing its complete eligible candidate census.
                with patch.object(flat,'build',appendix.advisory_builder(chunks,case['seed'],hints)):
                    logs[mark]['native']=prior.probe((ledger,case,{r['id'] for r in src}))
            assert source_state==prior.snapshot(ledger)
        write(out/(case['id']+'.json.gz'),logs)


def safety_packet(args, argus, prior, chunks, appendix):
    argus.previous,args.out=args.prior,args.out.resolve()
    argus.prior,argus.score,argus.chunks=prior,score,chunks
    argus.base_build=flat.build
    fixtures=json.loads((args.argus/'development.json').read_bytes())
    for case in fixtures:
        seed,target=case['sources'][:2]
        seed['text']+='\nSee archive record GUARD-TARGET.'
        target['text']+='\nArchive identifier: GUARD-TARGET'
    (args.out/'guard-operator.json').write_text(json.dumps(fixtures,indent=2)+'\n')
    # Both advisory arms and the already released flat path use the same packet.
    original=chunks.build
    for label in ('flat','off','on'):
        argus.arm='flat' if label=='flat' else 'chunk'
        output=args.out/label
        output.mkdir()
        hook=appendix.directory_observer(chunks,original,'a-reference',label=='on')
        with patch.object(chunks,'build',hook if label!='flat' else original):
            argus.fixtures(args.out/'guard-operator.json',output,args.scratch)
        if label!='flat':
            hook=appendix.directory_observer(chunks,original,'d158',label=='on')
        with patch.object(chunks,'build',hook if label!='flat' else original):
            argus.execute((23,1000),output,args.scratch)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prior',type=Path,required=True)
    parser.add_argument('--argus',type=Path,required=True)
    parser.add_argument('--op',type=Path)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--scratch',type=Path,required=True)
    cli=parser.parse_args()
    sys.path.extend((str(cli.prior),str(cli.argus)))
    import run_tier as prior
    import score_tier as score
    import replay as argus
    import chunk_directory as chunks
    import navigation as appendix
    cli.out.mkdir()
    if cli.op:
        execute(cli.op,cli.out,prior,chunks,appendix,cli.scratch)
    else:
        safety_packet(cli,argus,prior,chunks,appendix)
