import hashlib
import json
from pathlib import Path
import sys

d=Path(sys.argv[1])
clio=Path('docs/clio')
def read(file):
    return json.loads(file.read_bytes())
switches=read(clio/'continuation-switches.json')
timeline=read(clio/'chronos-events.json')
result=read(d/'reconstructed.stdout')
source=read(d/'original.body')
pr=read(d/'pr.body')
assert pr['number']==196 and pr['head']['sha']==switches['source_head']==result['source_head']
assert hashlib.sha256((d/'original.body').read_bytes()).hexdigest()==result['first_return_sha256']==switches['first_return_sha256']
assert source['audit_readback'] is None and source['events'][-1]['op']=='finish' and source['events'][-1]['arg']=='audit'
assert result['new_model_calls']==result['audit_executions']==0
assert list(result['states'].values())==['ON','OFF','ABSENT','RETAINED','AUTHORIZED_FOLLOWUP']
assert 'local-only interface preflight' in (d/'note.body').read_text()
assert 'No preflight result' in (d/'note.body').read_text()
assert 'kept the publication hold' in (d/'results.body').read_text()
assert 'First-return bytes differ from the retained checksum' in (d/'changed.stderr').read_text()
assert (d/'changed.exit').read_text().strip()=='1'
followup=next(e for e in timeline['events'] if e['id']=='CONT-196-S05')
assert 'no exact action time inferred' in followup['date_role'] and followup['recorded_start_utc'] is None
print(json.dumps({'pr_created_utc':pr['created_at'],'source_run_reported_start_utc':switches['model_run_started_utc'],
    'followup_record_pin':'10f40db1835832df512a9984c2d85412063bacfd','followup_action_time':'not inferred',
    'milestone_recognized_utc':switches['milestone']['recognized_at'],'states':result['states'],
    'original_bytes_sha256':result['first_return_sha256'],'altered_copy':'rejected',
    'new_model_calls':0,'audit_runs':0},indent=2))
