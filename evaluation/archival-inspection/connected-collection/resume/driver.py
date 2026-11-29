"""Launch independent workers and apply only the frozen disposable fixture controls."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import select
import subprocess
import sys

from mplpb_combined.ledger import withdraw, write
from tools.unprepared_sources import import_corpus, projected, verify


HERE=Path(__file__).resolve().parent


def run(args):
    operator=json.loads((HERE/'operator.json').read_bytes())
    args.out.mkdir()
    for case in operator['cases']:
        work=(args.out/case['id']).resolve()
        work.mkdir()
        corpus=(HERE.parent/'byte-readback/originals' if case['corpus']=='originals'
                else HERE/'fixtures'/case['corpus'])
        ledger=work/'ledger'
        import_corpus(corpus,ledger)
        command=[sys.executable,str(HERE/'session.py'),'--deps',str(args.deps.resolve()),
                 '--work',str(work),'--case',case['id']]
        if case['pause']:
            with (work/'first.log').open('x') as log:
                child=subprocess.Popen(command+['--phase','first'],stdout=subprocess.PIPE,stdin=subprocess.PIPE,
                                       stderr=log,text=True)
                try:
                    assert select.select([child.stdout],[],[],30)[0]
                    ready=child.stdout.readline().strip()
                    assert ready=='CHECKPOINT_DURABLE_BEFORE_PROOF',ready
                    assert child.poll() is None
                    digest=sha256((work/'checkpoint.json').read_bytes()).hexdigest()
                    child.terminate()
                    exit_status=child.wait(timeout=10)
                    assert exit_status<0
                finally:
                    if child.poll() is None:
                        child.terminate()
                        child.wait()
                (work/'interruption.json').write_text(json.dumps({
                    'checkpoint_sha256':digest,'child_pid':child.pid,'exit_status':exit_status,
                    'readiness':ready,'status':'interrupted_after_checkpoint_before_proof'},indent=2)+'\n')
        else:
            with (work/'first.log').open('x') as log:
                subprocess.run(command+['--phase','first'],stdout=log,stderr=subprocess.STDOUT,check=True,timeout=30)
        parent=sha256((work/'checkpoint.json').read_bytes()).hexdigest()
        if case['mutation']=='withdraw':
            withdraw(ledger,'ORIGINAL-0002',when='2026-11-17T00:00Z')
        elif case['mutation']=='revision':
            revision=HERE.parent/'byte-readback/revised'
            manifest=verify(revision)
            _,body,_=projected(manifest['sources'][1],(revision/'memo-2.html').read_bytes())
            write(ledger,title='Same-visible revision',scope='fictional rare topic controls',
                  doc_id='REVISED-TARGET',supersedes=['ORIGINAL-0002'],body_html=body,origin='machine',
                  when='2026-11-17T00:00Z')
        if case['retry_marker']:
            with (work/'effect-denial.log').open('x') as log:
                subprocess.run(command+['--phase','retry-effect','--parent',parent,'--next','retry_effect'],
                               stdout=log,stderr=subprocess.STDOUT,check=True,timeout=30)
        with (work/'resume.log').open('x') as log:
            subprocess.run(command+['--phase','resume','--parent',parent],stdout=log,stderr=subprocess.STDOUT,
                           check=True,timeout=30)
        assert parent==sha256((work/'checkpoint.json').read_bytes()).hexdigest()
        print(case['id'],json.loads((work/'resume.json').read_bytes())['findings']['stage'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--deps',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    run(parser.parse_args())
