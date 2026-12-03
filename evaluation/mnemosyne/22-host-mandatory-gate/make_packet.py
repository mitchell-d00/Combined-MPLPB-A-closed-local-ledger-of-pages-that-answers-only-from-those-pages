"""Freeze independently expected schedules for the nine mandatory host-route cases."""
import json
from pathlib import Path
import sys
base = json.loads(Path(sys.argv[1]).read_bytes())
for case in base['cases']:
    old=case['expect']
    terminal='current_completed' if old['exists'] and not old['cached'] else 'withheld'
    case['expect']={'restores':int(old['restored']),'reports':[{'status':terminal}]}
    if terminal=='withheld':
        case['expect']['reports'][0]['reason']='receipt_not_from_this_invocation' if old['cached'] else 'current_gate_rejected'
spec=dict(base['cases'][0]['spec'])
for name,extra,actions,wanted in [
    ('unrelated-file',{},[{'op':'mutate','kind':'append','path':'operator-sticky.txt','bytes':'outside scope\n'},{'op':'report'}],{'status':'current_completed'}),
    ('unavailable-gate',{'disable_gate':True},[{'op':'report'}],{'status':'withheld','reason':'gate_unavailable'}),
    ('historical-inspection',{},[{'op':'report','route':'historical'}],{'status':'historical'}),
]:
    base['cases'].append({'id':name,'spec':spec|extra,'episodes':[{'actions':[{'op':'setup'}]+actions}],
                          'expect':{'reports':[wanted],**({'setup_status':'withheld'} if extra else {})}})
base.update(turn=2,adapter='../22-host-mandatory-gate/host.py')
print(json.dumps(base,indent=2))
