import hashlib
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
paper = (root/'paper.body').read_text()
evidence = json.loads((root/'evidence.body').read_bytes())
handoff = (root/'candidate-handoff.body').read_text()
run = json.loads((root/'archived-ci.body').read_bytes())
answer = evidence['replay_collection_answers']['recipe-water']
report = answer['collection_filter']
assert run['head_sha']==evidence['candidate_revision']
assert run['status']=='completed' and run['conclusion']=='success' and run['id']==44767918075
assert evidence['candidate_revision'] in paper and evidence['baseline_revision'] in handoff
assert evidence['merged_revision']!=evidence['candidate_revision']
assert answer['kind']=='partial_answer' and answer['answer_supported'] is False
assert (report['evaluated_records'],report['verified_matches'],report['unresolved_records'])==(1000,334,333)
assert report['complete'] is False and report['evaluation_complete'] is False
assert report['predicates']==[{'field':'water','operation':'is explicitly absent','value':''}]
assert 'difference between evidence of absence and an absent field' in paper
assert 'Independent replication would require another evaluator' in paper
for name in ('paper','evidence','candidate-handoff','archived-ci'):
    assert (root/f'{name}.stdout').read_text().splitlines()[0]=='200'
result = {'author_statement':'An absent field and evidence of absence are different.',
    'retained_execution':report,'candidate':run['head_sha'],'archive_first':'recorded success',
    'merge_revision':evidence['merged_revision'],
    'proposed_unrun_here':'Independent replication with an evaluator’s own cases.',
    'scope':'Read-only evidence trace. This turn did not execute the recipe cases.',
    'public_digests':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in root.glob('*.body')}}
print(json.dumps(result,indent=2))
