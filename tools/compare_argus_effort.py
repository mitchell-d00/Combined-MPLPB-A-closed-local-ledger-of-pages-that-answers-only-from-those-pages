"""Same-input engineering comparison of Standard and Argus investigation budgets.

Authored development fixtures, not an independent or held benchmark. Never reads
private experimental material, calls a provider, or promotes an inspection answer.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import html
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from mplpb_answers.advanced import advanced_query
from mplpb_combined.ledger import write

QUESTION = 'How should an operator inspect harbor evidence safely?'


def fixture(root, shape, count):
    for n in range(1, count + 1):
        lines = [f'Document ID: HARBOR-{n:03}', f'Updated: 1931-03-{n:02} v1']
        targets = ([n+1] if shape == 'chain' and n < count else
                   list(range(2, count+1)) if shape == 'branches' and n == 1 else [])
        if targets:
            lines.append('Related: '+', '.join(f'HARBOR-{i:03} v1' for i in targets))
        write(root, doc_id=f'SRC-{n:04}', title='Harbor archive', scope='harbor archive records',
              body_html='<pre>'+html.escape('\n'.join(lines))+'</pre>')


def selected(result):
    detail = (result.get('inspection') or {}).get('detail', {})
    return {'strict': result['strict'], 'answer_supported': result['answer_supported'],
            'sources': detail.get('sources', []), 'observations': detail.get('observations', []),
            'verified': detail.get('verification', {}).get('verified', []),
            'declared_dates': detail.get('chronology', {}).get('dates', []),
            'stops': detail.get('stops', []), 'status': detail.get('status'),
            'receipt_statuses': [r['status'] for r in detail.get('receipts', [])]}


def compare(output, baseline_runtime=None):
    rows = []
    for name, shape, count in [('linked-chain', 'chain', 18), ('branching-records', 'branches', 11),
                               ('small-ledger', 'chain', 3), ('already-answered', 'answer', 1)]:
        with TemporaryDirectory(prefix='mplpb-effort-') as directory:
            root = Path(directory) / 'ledger'
            question, follow_up = QUESTION, 'investigate'
            if shape == 'answer':
                write(root, doc_id='KETTLE-1', title='Kettle', scope='kettle color', body='The kettle color is blue.')
                question, follow_up = 'What is the kettle color?', 'auto'
            else:
                fixture(root, shape, count)
            pins = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in root.rglob('*') if p.is_file()}
            outcomes = {}
            for effort in ('standard', 'argus'):
                start = time.perf_counter()
                result = advanced_query(root, question, effort=effort, follow_up=follow_up)
                elapsed = time.perf_counter() - start
                outcomes[effort] = {'elapsed_seconds': elapsed, **selected(result)}
            old = None
            if baseline_runtime:
                code = '''import json,sys,time
sys.path.insert(0,sys.argv[1])
from mplpb_answers.advanced import advanced_query
start=time.perf_counter()
r=advanced_query(sys.argv[2],sys.argv[3],follow_up=sys.argv[4])
print(json.dumps({'elapsed_seconds':time.perf_counter()-start,'result':r}))'''
                raw = json.loads(subprocess.check_output([sys.executable, '-B', '-c', code,
                    str(baseline_runtime), str(root), question, follow_up], cwd=baseline_runtime, text=True))
                old = {'elapsed_seconds': raw['elapsed_seconds'], **selected(raw['result'])}
                # The new coordinator and CLI have new identity pins; retain
                # both maps, but compare the entire decision/evidence otherwise.
                def without_identity(item):
                    item = json.loads(json.dumps(item))
                    item.pop('elapsed_seconds', None)
                    item['strict'].pop('code_sha256', None)
                    return item
                assert without_identity(old) == without_identity(outcomes['standard'])
            assert outcomes['standard']['strict'] == outcomes['argus']['strict']
            assert pins == {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                            for p in root.rglob('*') if p.is_file()}
            for item in outcomes.values():
                assert item['observations'] == item['verified']
                assert all(r == 'passed' for r in item['receipt_statuses'])
            rows.append({'case': name, 'shape': shape, 'question': question, 'follow_up': follow_up,
                         'corpus_pins': pins, 'outcomes': outcomes, 'original_standard': old,
                         'strict_unchanged': True, 'source_bytes_unchanged': True})
    result = {'schema': 'argus-effort-comparison-v1', 'observed_at': datetime.now(timezone.utc).isoformat(),
              'scope': 'Four authored engineering fixtures; one timed observation per effort/case, not a performance distribution.',
              'source_revision': subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
              'implementation_sha256': {n: hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in
                  ('mplpb_answers/advanced.py','mplpb_work/investigation.py','tools/compare_argus_effort.py')},
              'live_inference_calls': 0, 'independent_assessment': False, 'rows': rows}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps([{'case':r['case'], **{e:{'sources':len(o['sources']),'dates':len(o['declared_dates']),
          'seconds':o['elapsed_seconds']} for e,o in r['outcomes'].items()}} for r in rows], indent=2))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--baseline-runtime', type=Path)
    args = parser.parse_args()
    compare(args.output, args.baseline_runtime)
