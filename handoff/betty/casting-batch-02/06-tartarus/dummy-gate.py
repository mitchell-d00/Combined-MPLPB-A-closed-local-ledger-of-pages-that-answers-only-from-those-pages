import importlib.util,json,sys
from pathlib import Path
root=Path(sys.argv[1]);root.mkdir()
gate_path=Path('evaluation/comparative-tests/tartarus-01/turn_gate.py')
spec=importlib.util.spec_from_file_location('local_turn_gate',gate_path)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
artifacts={'packet':{'story':'Public dummy passage.'},'key':{'dummy':'No secret.'},
           'mapping':{'dummy-item':'public dummy mapping'}}
manifest={'pins':{n:module.digest(v) for n,v in artifacts.items()},
          'roles':{'preparer':'fixture-preparer','runner':'fixture-runner','operator':'fixture-operator',
                   'judges':['fixture-judge'],'watchers':['fixture-observer']}}
commitment=module.digest(manifest)
with (root/'inputs.json').open('w') as f: json.dump({'artifacts':artifacts,'manifest':manifest},f,indent=2)
path=root/'store/gate.sqlite'
gate=module.TurnGate(path,commitment)
gate.prepare(manifest,**artifacts)
initial=gate.audit()
request={'op':'freeze','id':'public-dummy-freeze','version':0,'sha256':commitment}
refused=gate.dispatch('fixture-observer',request)
wrong_pin=gate.dispatch('fixture-preparer',request|{'sha256':'0'*64})
assert refused['code']=='access_denied' and wrong_pin['code']=='digest_mismatch'
assert initial==gate.audit()
frozen=gate.dispatch('fixture-preparer',request)
assert frozen['code']=='frozen' and frozen['stage']=='run'
receipt=frozen['receipt']
assert receipt=={'id':request['id'],'actor':'fixture-preparer','action':'freeze','version':1,
                 'manifest_sha256':commitment,'artifact_sha256':commitment,'previous':commitment}
reopened=module.TurnGate(path,commitment)
audit=reopened.audit()
assert audit['receipts']==[receipt] and audit['stage']=='run'
duplicate=reopened.dispatch('fixture-preparer',request)
assert duplicate['code']=='duplicate_request' and audit==reopened.audit()
print(json.dumps({'request':request,'initial':initial,'wrong_actor':refused,'wrong_pin':wrong_pin,
    'allowed':frozen,'audit_from_new_instance':audit,'duplicate':duplicate,
    'scope':'Local state machine using caller-supplied synthetic role names. No actor authentication or disclosure claim.'},indent=2))
