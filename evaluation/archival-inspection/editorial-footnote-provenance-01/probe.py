"""Observe the unchanged mapper on the three frozen pre-reader cases."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_bytes())


def run(runtime, fixture):
    sys.path[:0] = [str(runtime), str(runtime/'dependencies')]
    from run_tier import PROFILE, prepare
    from transfer_run import PROJECTOR, load_mapper

    mapper = load_mapper()
    expected = read(fixture/'key.json')['P-MATCH']['binding']
    original = (HERE/'volume.xml').read_bytes()
    report = {}
    for case in ('matching','wrong-revision','changed-bytes'):
        raw = (fixture/'changed-volume.xml').read_bytes() if case=='changed-bytes' else original
        folder = fixture / ('wrong-revision' if case=='wrong-revision' else 'matching')
        stock = read(folder/'source-map.json')
        source = next(row for row in stock['sources'] if row['id']=='d821')
        rows = read(folder/'corpus.json')['sources']
        row = next(row for row in rows if row['id']=='d821')
        pin = mapper.SourcePin('frus2089v01', row['original_ref'], row['id'], source['url'],
                               stock['volume_url'], stock['volume_sha256'], source['volume_byte_start'],
                               source['volume_byte_end'], source['sha256'], source['projection_sha256'],
                               sha256(PROJECTOR.read_bytes()).hexdigest())
        with TemporaryDirectory(prefix='lab-provenance-') as scratch:
            ledger = Path(scratch)/'ledger'
            prepare(ledger,rows,[])
            try:
                receipt=mapper.make_receipt(raw,pin,PROJECTOR,row['text'],ledger,
                                            'Which document does Footnote 1 in Document 821 point to?',PROFILE)
                status = 'verified'
            except mapper.Rejected as exc:
                status, receipt = str(exc), None
        report[case]={'status':status,'exact_selected_note':bool(receipt and receipt['notes']==[expected]),
                      'original_ref':row['original_ref'],'native_reached':False}
    return report


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('runtime','fixture','output'):
        p.add_argument(name,type=Path)
    args=p.parse_args()
    report=run(args.runtime,args.fixture)
    with args.output.open('x',encoding='utf8') as out:
        json.dump(report,out,indent=2)
        out.write('\n')
    assert [r['status'] for r in report.values()]==['verified','publisher_revision_mismatch','original_revision_mismatch']
    assert report['matching']['exact_selected_note']
