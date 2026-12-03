"""Score exact first codec returns against the frozen native-reference inputs."""
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
packet=json.loads((here/'packet.json').read_bytes()); evidence=json.loads(Path(sys.argv[1]).read_bytes())
rows=[]
assert [c['id'] for c in evidence['cases']]==[c['id'] for c in packet['cases']]
for expected,raw in zip(packet['cases'],evidence['cases']):
    if raw['exit']!=0 or raw['timeout'] or raw['stderr']:
        rows.append({'id':raw['id'],'pass':False,'outcome':'execution_error'});continue
    returned=json.loads(raw['stdout']); domain=expected['domain']
    files={'contract.json':expected['contract'],'terminal-event.json':expected['envelope']} if domain=='native' else {}
    checks={'exact_frozen_input':json.loads(raw['stdin'])==expected and raw['before']==files,
            'independent_scope':returned['root']['path'].startswith('/dev/shm/betty-0074-fixtures/') and returned['root']['device']==packet['device'],
            'fresh_process':returned['pid']!=evidence['runner_pid'], 'correct_result':returned['result']==expected['expected'],
            'verification_read_only':raw['after']==files and not raw['unexpected_entries']}
    rows.append({'id':raw['id'],'pass':all(checks.values()),'outcome':returned['result']['status'],'checks':checks})
assert len(rows)==10
print(json.dumps({'cases':len(rows),'matched':sum(r['pass'] for r in rows),'positives':sum(r['outcome']=='accepted' for r in rows),
                 'negatives':sum(r['outcome']=='rejected' for r in rows),'pass':all(r['pass'] for r in rows),'rows':rows},indent=2))
