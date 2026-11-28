"""Compare observed phases with the independently supplied frozen outcomes."""
import json
from pathlib import Path
import sys

raw, expected, out=map(Path,sys.argv[1:])
rows=json.loads(raw.read_bytes())
key=json.loads(expected.read_bytes())
assert [row['id'] for row in rows]==list(key)
scores=[]
for row in rows:
    wanted=key[row['id']]
    observed={k:row['after']['marker'] if k=='marker' else row[k] for k in wanted}
    extra=(row['native_proof'] and (row['record_verified'] is not False)
           and (row['replay'] is None or
                row['replay']['execution']=='not_run' and row['replay']['readback']==row['after']))
    trace=[e['event'] for e in row['event_trace']]
    scenario=row['scenario']
    if scenario=='pre-check':
        extra=extra and trace.index('revoked:2') < trace.index('final-read-sequence:3:revoked')
    if scenario=='post-check':
        extra=extra and (trace.index('final-read-sequence:3:active') < trace.index('revoked:2')
                         < trace.index('writer-attempt') < trace.index('durable-completion'))
    if scenario in ('invalid-signature','binding-mismatch'):
        extra=extra and row['verification']==scenario.replace('-','_').replace('invalid_signature','signature_invalid')
    if not wanted['attempts']:
        extra=extra and row['before']==row['after']
    scores.append({'id':row['id'],'pass':observed==wanted and extra,'expected':wanted,'observed':observed})
with out.open('x') as f:json.dump(scores,f,indent=2);f.write('\n')
