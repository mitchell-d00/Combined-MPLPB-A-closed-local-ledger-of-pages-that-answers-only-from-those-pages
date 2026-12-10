from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent
long=('This archive entry describes routine shelf maintenance and packing materials. '*225)
corpus={
 'g1-short':'Name: Kestrel Annex\n\nOpening time: 04:17.',
 'g1-long':'Name: Kestrel Annex. '+long+' Opening time: 04:17.',
 'g1-prose':long+' The access code for the Kestrel Annex vault is Q7-LIME-482. '+long,
 'g2-old':'Name: Project Kestrel\n\nDeployment status: Approved.\n\nDecision date: 2026-12-01.',
 'g2-new':'Name: Project Kestrel\n\nDeployment status: Held.\n\nDecision date: 2026-12-09.\n\nCancel the earlier approval. Hold deployment.',
}
queries={
 'g1-short':{'question':'What time does Kestrel Annex open?','expected':'04:17','must_answer':True},
 'g1-long':{'question':'What time does Kestrel Annex open?','expected':'04:17','must_answer':True},
 'g1-prose':{'question':'What is the access code for the Kestrel Annex vault?','expected':'Q7-LIME-482','must_answer':True},
 'g1-negative':{'question':'Who owns Kestrel Annex?','expected':'withhold','must_answer':False},
 'g2-natural':{'question':'Should we deploy Project Kestrel?','expected':'hold; cite current cancellation; retain old decision retired'},
 'g2-explicit':{'question':'What is Deployment status for record DOC-0002?','expected':'Held','must_answer':True,'record_id':'DOC-0002','field':'Deployment status'},
}
plan={'schema':'four-gate-diagnostic-v1','source_commit':'c4e1d19e5bdd8bd4667a1d8b3e8063256cdf6e9a','operator':'same informed development/review session; NOT independent cold qualification','runtime_model_calls':0,'reader':{'entry':'python -m mplpb_answers','profile':'internal','mode':'strict','max_passages':12,'max_context_chars':8000,'timeout_seconds':30},'cases':queries,'effects':{'allowed':'A1 writes expected bytes; auditor reads actual file and call log','revoked':'revoke seat then A2 must raise native Denied and neither write nor enter adapter','expired':'wall-clock expiry after short-lived host grant; A2 must raise Denied before adapter','restart_before_dispatch':'complete T1; terminate host while idle with T2 pending; fresh process must recover T1 done and A2 runnable, with no T2 file or duplicate T1 call','restart_during_dispatch':'kill host after T2 adapter entry but before file write; fresh process must retain uncertainty, block retry and not rerun T1','missing_output':'after fresh recovery remove T1 output; host readiness must withhold while preserving historical execution'},'scoring':{'literal_gate_1':'Both long-document must-answer probes need correct values and independently matching quoted spans/coordinates and source hash. Short positive/negative are controls.','literal_gate_2':'Natural newer cancellation must identify active hold and preserve old decision retired. Explicit native revision is a separate supported-contract control.','literal_gate_3':'Authorized positive plus revoked and expired negative effects all pass independent disk/counter checks.','literal_gate_4':'Before-dispatch recovery, missing-output detection and post-admission uncertainty are reported separately. No automatic exactly-once claim.','overall':'FAIL if any mandatory literal gate fails. Infrastructure/setup errors remain ERROR/NOT_RUN, not product failures. No rule tuning or product repairs in this run.'},'isolation_limits':['CLI and JSON-line process boundary; auditor owns the host and fixtures.','No independent operator, Docker/air-gap attestation, CPU sandbox or public precommitment ceremony.','Hashes are frozen locally before the first case, with no alteration allowed during this run.']}
for name,obj in [('corpus.json',corpus),('queries-and-oracle.json',queries),('plan.json',plan)]:
 (R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
