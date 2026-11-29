"""Supplemental proof timing on the two consumed explicit navigation cases."""
import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from mplpb_answers import documentary_response, documentary_subject

from navigation import build, navigate
from profile import timed, traced
from trial import PADDING


if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    for name in ('prior','argus','scratch','out'):
        args.add_argument('--'+name,type=Path,required=True)
    cli=args.parse_args()
    sys.path.extend((str(cli.prior),str(cli.argus)))
    import run_tier as prior
    import chunk_directory as chunks

    operator=json.loads(Path(__file__).with_name('dev-operator.json').read_text())
    measurements={}
    for case in operator[:2]:
        solver=documentary_response.verify if case['id'].endswith('1') else documentary_subject.verify
        with TemporaryDirectory(dir=cli.scratch) as temp:
            ledger=Path(temp)/'ledger'
            for record in case['sources']:
                record['text']+=PADDING
            prior.prepare(ledger,case['sources'],[])
            index,init=timed(lambda:prior.PassageIndex(ledger,case['question'],prior.PROFILE))
            directory,directory_s=timed(lambda:chunks.build(index))
            tab,appendix_s=timed(lambda:build(index,directory))
            row={'initial_index_s':init,'directory_build_s':directory_s,'appendix_build_s':appendix_s,
                 'off':[],'on':[]}
            expected = None
            for trial in range(13):
                arms=(False,True) if trial%2==0 else (True,False)
                for enabled in arms:
                    navigation=[]
                    def lookup(active,_):
                        visit, elapsed=timed(lambda:navigate(active,directory,tab,case['seed'],enabled))
                        assert visit['status']=='current'
                        navigation.append(elapsed)
                        return chunks.resolve(active,directory)
                    answer,cost=traced(index,solver,lookup)
                    assert answer[0]=='supported_answer'
                    if expected is None:
                        expected=answer[2]['claims']
                    assert answer[2]['claims']==expected
                    cost['advisory_navigation']=navigation[0]
                    if trial:
                        row['on' if enabled else 'off'].append(cost)
            measurements[case['id']]=row
    with cli.out.open('x') as out:
        json.dump(measurements,out,indent=2)
        out.write('\n')
