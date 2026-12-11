"""Diagnostic of existing calendar and declared correction-window APIs; no product patch."""
from pathlib import Path
import json,sys,html,hashlib
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,'/workspace/blackbox-four-gates-2026-12-10/sut')
from mplpb_combined.ledger import write,Ledger
from mplpb_answers.pipeline import answer_query
from mplpb_answers.d6 import compile_plan,SCHEMA
ledger=ROOT/'declared-window-ledger';ledger.mkdir(exist_ok=False)
old=write(ledger,doc_id='ISSUE-OLD',title='Warehouse decision',scope='warehouse deployment',body_html='<pre>'+html.escape('Record-ID: HARBOR-8\nDeployment status: Approved\nDecision date: 2026-12-01\nIssuer: Harbor Operations')+'</pre>')
new=write(ledger,doc_id='ISSUE-NEW',title='Warehouse cancellation',scope='warehouse deployment',body_html='<pre>'+html.escape('Record-ID: HARBOR-8\nDeployment status: Held\nDecision date: 2026-12-09\nIssuer: Harbor Operations')+'</pre>',supersedes=[old.id+'@'+old.hash],corrects_field='Deployment status',valid_from='2026-12-09T09:00:00Z')
rows=[]
for at,expected in [('2026-12-09T08:59:59Z','Approved'),('2026-12-09T09:00:00Z','Held'),('2026-12-10T00:00:00Z','Held'),('2026-12-20T00:00:00Z','Held')]:
 c=answer_query(ledger,'What is Deployment status for record HARBOR-8?',as_of=at).contract
 rows.append({'as_of':at,'expected':expected,'answer_supported':c['answer_supported'],'text':c['text'],'passed':c['answer_supported'] and expected in c['text'],'contract':c})
# Preserve a wrong/ambiguous request time as an explicit rejection, not a guessed timezone.
try:answer_query(ledger,'What is Deployment status for record HARBOR-8?',as_of='2026-12-10T12:00:00')
except ValueError as e:rows.append({'case':'timezone_missing','passed':True,'error':str(e)})
else:rows.append({'case':'timezone_missing','passed':False})
# Source-bound arithmetic on normalized complete dates, with request time declared separately.
clock=ROOT/'calendar-context';clock.mkdir()
write(clock,doc_id='CONTEXT',title='Clock roles',scope='time comparison',body_html='<pre>'+html.escape('Record-ID: CLOCK-8\nDecision Date: 2026-12-01\nEffective Date: 2026-12-09\nRequest Date: 2026-12-10')+'</pre>')
selector=lambda field:{'record_id':'CLOCK-8','field':field}
plan={'schema':SCHEMA,'steps':[{'op':'day_difference','left':selector(a),'right':selector(b),'calendar':'proleptic_gregorian','mode':'elapsed'} for a,b in [('Decision Date','Request Date'),('Effective Date','Request Date')]]}
calc=compile_plan(clock,plan)
(ROOT/'role-calendar-plan.json').write_text(json.dumps(plan,indent=2)+'\n');(ROOT/'role-calendar-output.json').write_text(json.dumps(calc,indent=2)+'\n')
values=[s.get('value') for s in calc['compiled']['steps']]
rows.append({'case':'decision_effective_request_roles','passed':calc['answer_supported'] and values==[9,1],'elapsed_days':values})
rows.append({'case':'read_did_not_rewrite_predecessor','passed':Ledger(ledger).by_id[old.id][0].hash_actual==old.hash})
(ROOT/'declared-window-results.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps([{k:v for k,v in x.items() if k!='contract'} for x in rows],indent=2))
