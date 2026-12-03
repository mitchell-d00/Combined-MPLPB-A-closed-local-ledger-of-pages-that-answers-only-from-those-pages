"""Read the retained failed starts without constructing or calling the adapter."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parents[1]), str(here.parents[1] / '14-citation-proof-matrix')]
import gate
import checker

summary = []
for path in sorted((here / 'first').glob('*.json')):
    attempt = json.loads(path.read_bytes())['episodes'][0]
    def observed(name):
        record = attempt['after'][name]
        raw = base64.b64decode(record['b64'], validate=True)
        assert sha256(raw).hexdigest() == record['sha256']
        return raw
    sealed = json.loads(observed('terminal-event.json'))
    state = json.loads(observed('journal.json'))['state']
    summary.append({'case':path.stem,'exit':attempt['exit'],
         'native_digest_matches':gate.digest(gate.encode(sealed['event']))==sealed['sha256'],
         'adapter_digest_matches':checker.digest(checker.encode(sealed['event']))==sealed['sha256'],
         'contract_digest_native_matches':gate.digest(gate.encode(json.loads(observed('contract.json'))))==sealed['event']['contract_sha256'],
         'native_events':[x['op'] for x in state['events']], 'native_output_writes':state['writes'],
         'output_matches_terminal':sha256(observed('lens-register.json')).hexdigest()==sealed['event']['readback']['sha256'],
         'setup_return_observed':bool(attempt['stdout'].strip()),
         'observation_receipts':sum(p.startswith('current-state/observations/') for p in attempt['after'])})
assert len(summary)==9
assert all(x['native_digest_matches'] and not x['adapter_digest_matches'] and x['contract_digest_native_matches'] and x['output_matches_terminal'] for x in summary)
assert all(x['native_events']==['read','read','read','audit'] and x['native_output_writes']==1 and not x['setup_return_observed'] and not x['observation_receipts'] for x in summary)
print(json.dumps({'native_setup_actions_read_back':sum(len(x['native_events']) for x in summary),
                  'native_setup_output_writes_read_back':sum(x['native_output_writes'] for x in summary),
                  'current_report_calls_observed':0,'observed_gate_receipts':0,'cases':summary},indent=2))
