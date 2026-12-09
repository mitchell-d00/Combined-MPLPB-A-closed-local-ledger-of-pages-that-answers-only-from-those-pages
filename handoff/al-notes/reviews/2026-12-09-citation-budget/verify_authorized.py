"""Separate post-authorization verification of the frozen PR280 retained population."""
from pathlib import Path
import copy,hashlib,json,datetime,re,runpy,zipfile
from tools.bubble_wrap_trial import normal

BASE=Path('/workspace/al-citation-budget-review')
ROOT=Path('/workspace/al-9b-conversation-review')
expected_proposal='2bc06fc3ac940b73d9417aac294de65942fbe1f8d71cf64682dc226848f13ee9'
raw=(BASE/'PROPOSED-DECISION.json').read_bytes();assert hashlib.sha256(raw).hexdigest()==expected_proposal
policy=json.loads(raw);authorization=json.loads((BASE/'APPROVAL.json').read_bytes());publication=json.loads((BASE/'APPROVAL-PUBLICATION.json').read_bytes())
assert authorization['approved_by']=='Mitchell' and authorization['proposal_sha256']==expected_proposal
assert authorization['reporting_head']==policy['reporting_head'] and authorization['tested_runtime']==policy['tested_runtime']
assert json.loads(re.search(r'```json\s*(.*?)\s*```',publication['body'],re.S)[1])==authorization
started=datetime.datetime.now(datetime.timezone.utc);assert started>datetime.datetime.fromisoformat(publication['created_at'].replace('Z','+00:00'))
for name,key in [('tools/bubble_wrap_trial.py','normalizer_sha256'),('evaluation/egyptian-gods/thoth/verify_release_replay.py','comparator_sha256')]:
 assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==policy[key]
def sha(value):return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
artifact=Path('/workspace/thoth-replacements-280.zip');assert hashlib.sha256(artifact.read_bytes()).hexdigest()==policy['candidate_artifact_sha256']
rows={};exact=diagnostics=0;exceptions={(e['arm'],e['case_id']):e for e in policy['exceptions']};seen=set()
with zipfile.ZipFile(artifact) as candidate:
 assert candidate.testzip() is None and len(candidate.namelist())==len(set(candidate.namelist()))
 comparison=json.loads(candidate.read('comparison.json'));assert comparison['candidate_commit']==policy['reporting_head'];assert comparison['planned']==comparison['executed']==96 and comparison['same_contract']==87
 assert len(comparison['rows'])==96 and all(row['executed'] and row['runner_exit']==0 for row in comparison['rows'])
 for directory,count,arm,phase in runpy.run_path(str(ROOT/'evaluation/egyptian-gods/thoth/verify_release_replay.py'))['ARMS']:
  registry=(ROOT/directory/'registry.json').read_bytes();cases=json.loads(registry)['cases'];assert len(cases)==count
  reference_path=ROOT/policy['reference_archives'][phase]['path'];assert hashlib.sha256(reference_path.read_bytes()).hexdigest()==policy['reference_archives'][phase]['sha256']
  with zipfile.ZipFile(reference_path) as reference:
   for case in cases:
    ident=case['id'];pair=(arm,ident);assert pair not in seen;seen.add(pair);key=arm+'/'+ident
    before=normal(json.loads(reference.read(key+'/result.json'))['answer']);after=normal(json.loads(candidate.read(key+'/result.json'))['answer'])
    assert sha(after)==policy['required_complete_normalized_sha256_by_arm_case'][key]
    if pair in exceptions:
     item=exceptions[pair];assert hashlib.sha256(registry).hexdigest()==item['registry_sha256'];assert sha(before)==item['baseline_normalized_sha256'];assert sha(after)==item['candidate_normalized_sha256'];assert sha(after['diagnostic'])==item['candidate_diagnostic_sha256']
     assert {k for k in set(before)|set(after) if before.get(k)!=after.get(k)}=={'diagnostic'}
     assert before['kind']==after['kind']=='abstain' and not before['answer_supported'] and not after['answer_supported'] and not before['claims'] and not after['claims'];diagnostics+=1
    else:assert before==after;exact+=1
    rows[key]=after
assert len(rows)==96 and exact==87 and diagnostics==9
expected=policy['required_complete_normalized_sha256_by_arm_case']
def accepts(value):return set(value)==set(expected) and all(sha(value[k])==expected[k] for k in expected)
assert accepts(rows);rejected=0
for item in policy['exceptions']:
 key=item['arm']+'/'+item['case_id']
 for change in [lambda c:c.update(claims=[{'text':'unsupported'}]),lambda c:c.update(answer_supported=True),lambda c:c.update(kind='supported_answer'),lambda c:c.update(text='new text'),lambda c:c['diagnostic'].update(message='different message'),lambda c:c['diagnostic'].update(code='different_code'),lambda c:c.pop('sources'),lambda c:c.update(extra='extra field')]:
  altered=copy.deepcopy(rows);change(altered[key]);assert not accepts(altered);rejected+=1
for mode in ['missing','unknown']:
 altered=copy.deepcopy(rows)
 if mode=='missing':altered.pop(next(iter(altered)))
 else:altered['unknown-case']={}
 assert not accepts(altered);rejected+=1
assert rejected==74
receipt={'schema':'mplpb-pr280-authorized-prospective-verification-v1','status':'PASS','started_at':started.isoformat(),'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'authorization_comment':publication['id'],'authorization_published_at':publication['created_at'],'authorization_sha256':hashlib.sha256((BASE/'APPROVAL.json').read_bytes()).hexdigest(),'proposal_sha256':expected_proposal,'reporting_head':policy['reporting_head'],'tested_runtime':policy['tested_runtime'],'artifact_sha256':policy['candidate_artifact_sha256'],'original_exact':{'status':'FAILED','exact':87,'total':96},'authorized_acceptance':{'accepted':96,'exact':87,'pinned_diagnostic_only':9,'failed_executions':0,'unexpected_changes':0,'mutation_probes_rejected':rejected},'scope':'Separate post-approval verification of already executed frozen public records, not a new engine run, fresh/blind study or permanent comparator change.','merge_authorized_by_this_receipt':False,'other_holds_changed':False}
with (BASE/'PROSPECTIVE-VERIFICATION.json').open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
