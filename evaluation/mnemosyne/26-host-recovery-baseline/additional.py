"""Independently verify newly durable interrupted observations and binding stimuli."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys


def sha(raw): return sha256(raw).hexdigest()
def canonical(v): return json.dumps(v,sort_keys=True,separators=(',',':')).encode()
def from_inventory(inv,path):
    row=inv[path]; raw=base64.b64decode(row['b64'],validate=True)
    assert sha(raw)==row['sha256']
    return raw

here=Path(sys.argv[1]); evidence=Path(sys.argv[2]); packet=json.loads((here/'packet.json').read_bytes())
observed=[]
for case in packet['cases']:
    record=json.loads((evidence/(case['id']+'.json')).read_bytes())
    for position, episode in enumerate(record['episodes']):
        expected=case['episodes'][position]
        if episode['exit']!=expected.get('exit',0): continue
        for line in episode['stdout'].splitlines():
            event=json.loads(line)
            if not event.get('interrupted'):continue
            point=event['interrupted']; after=episode['after']; before=episode['before']
            change=[k for k in after if k not in before and k.startswith('current-state/observations/')]
            assert point in ('after_read','after_durable') and event['trace'][-1]==point
            assert event['before_exit']==after and 'result' not in event
            assert len(change)==(point=='after_durable')
            detail={'case':case['id'],'cut':point,'exit':episode['exit'],'durable_observations':len(change)}
            if change:
                raw=from_inventory(after,change[0]); envelope=json.loads(raw); receipt=envelope['record']
                setup=json.loads(from_inventory(after,'current-state/setup.json'))
                assert sha(canonical(receipt))==envelope['sha256'] and receipt['scope']==setup['scope']
                assert receipt['policy']=='covered-current-host-v1' and receipt['gate_policy']=='current-at-report-v1'
                assert receipt['checked']['status']=='verified' and receipt['historical_terminal_sha256']==setup['historical_terminal_sha256']
                native=receipt['checked']['file_readback']; assert sha(from_inventory(after,native['path']))==native['sha256']
                assert receipt['snapshot_receipt_sha256']==setup['snapshot_receipt_sha256']
                assert change[0].endswith('/'+receipt['id']+'.json')
                detail['receipt_sha256']=sha(raw)
            observed.append(detail)
        offered=json.loads(episode['stdin'])['actions']
        for action in offered:
            if action.get('scope'):
                scope=json.loads(from_inventory(episode['after'],'current-state/setup.json'))['scope']
                assert len(action['scope'])==1
                field,value=next(iter(action['scope'].items()))
                assert scope[field]!=value
                observed.append({'case':case['id'],'foreign_single_field':field})
            if action.get('presented_receipt',{}).get('passed'):
                fake=action['presented_receipt']['id']
                assert all(not name.endswith('/'+fake+'.json') for name in episode['before'].keys()|episode['after'].keys())
                observed.append({'case':case['id'],'caller_receipt_absent_from_host':True})
print(json.dumps({'observations':observed},indent=2))
