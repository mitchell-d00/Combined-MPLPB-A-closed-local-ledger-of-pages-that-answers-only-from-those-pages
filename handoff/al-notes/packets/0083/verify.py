from pathlib import Path
import hashlib,json,re
p=Path(__file__).resolve().parent;m=json.loads((p/'SHA256SUMS.json').read_text())
assert {f.name for f in p.iterdir() if f.is_file()}==set(m)|{'SHA256SUMS.json'}
for n,h in m.items():assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
v=json.loads((p/'PINS.json').read_text());j=json.loads((p/'MEMBERS.json').read_text());c=json.loads((p/'PREPARATION-CHECK.json').read_text())
assert v['task']==j['task']=='user-journeys-01' and v['note']=='0083'
assert j['count']==len(j['journeys'])==10 and len({x['task_id'] for x in j['journeys']})==10
assert all(x['position']==i and x['status']=='NOT_RUN' and x['first_result'] is None for i,x in enumerate(j['journeys'],1))
assert c['journeys_run']==0
assert hashlib.sha256((p/'NABU-CATALOG.json').read_bytes()).hexdigest()==v['nabu_catalog_observation']['sha256']
catalog=json.loads((p/'NABU-CATALOG.json').read_text());projects={x['slug']:x for x in catalog['projects']}
for x in v['external_components']:
 assert re.fullmatch('[0-9a-f]{40}',x['commit'])
 assert any(a.get('revision')==x['commit'] for a in projects[x['nabu_slug']]['archive'])
assert hashlib.sha256((p/'HANDOFF-CONTRACT.md').read_bytes()).hexdigest()=='95bb11c74a30041de8c14a06b8d4ff0bedbc9387585dd6a54bb8ecae34ee29f6'
print(f'Verified {len(m)} assignment payload hashes, ten NOT_RUN journeys, external catalog pins and shared contract; no journey executed.')
