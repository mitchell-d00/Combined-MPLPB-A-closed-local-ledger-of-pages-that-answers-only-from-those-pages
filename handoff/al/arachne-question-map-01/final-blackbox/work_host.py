"""Thin test host: mount a mock file writer on the documented native WorkStore API."""
import sys,json,time,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'sut'))
from mplpb_work import WorkStore,WorkError
from mplpb_work.api import request
from mplpb_work.model import OPERATIONS
from mplpb_work.store import digest
base=Path(sys.argv[1]).resolve()

def adapter(req):
    action=req['action']['payload'];args=action['arguments'];name=args['file']
    if name not in ('T1.json','T2.json'):raise ValueError('mock filename not authorized')
    (base/'control').mkdir(exist_ok=True)
    with (base/'control/calls.jsonl').open('a') as f:f.write(json.dumps({'file':name,'key':req['idempotency_key']})+'\n')
    if args.get('pause_before_write'):
        (base/'control/entered').write_text(name)
        while not (base/'control/release').exists():time.sleep(.02)
    path=base/'artifacts'/name;path.parent.mkdir(exist_ok=True)
    path.write_bytes(args['content'].encode())
    return {'result':'passed','validation':{'file_matches':True},'artifact':name}

if '--init' in sys.argv:
    store,host=WorkStore.create(base,{})
    ttl=float(sys.argv[sys.argv.index('--ttl')+1]) if '--ttl' in sys.argv else 3600
    contract={'operations':sorted(OPERATIONS),'tools':['mock.write.v1'],'scopes':['T1','T2'],'share_with':[], 'profile':'internal','expires_at':time.time()+ttl}
    grant=store.assign(host,seat='operator',instance='operator-1',model={'name':'no-model','provider':'local-fixture','version':'1','context_policy_hash':digest({'configuration':'mock-file-v1'})},contract=contract,expected_head=store.head(host)['hash'])
    cred=grant['credential']
    for tid in ('T1','T2'):
        task={'goal':'Write '+tid,'criteria':['file_matches'],'review_budget':2,'state':'open','acceptance':{}}
        store.put(cred,id=tid,kind='task',payload=task,dependencies={},visibility=['operator'],expected_revision=0,expected_head=store.snapshot(cred)['head'])
        args={'file':tid+'.json','content':'{"step":"'+tid+'","written":true}\n'}
        if '--pause' in sys.argv and tid=='T2':args['pause_before_write']=True
        action={'task':tid,'task_revision':1,'operation':'mock.write.v1','arguments':args,'side_effect':'local','executor_seat':'operator','state':'proposed','retry_of':{},'retry_reason':''}
        store.put(cred,id='A'+tid[1:],kind='action',payload=action,dependencies={},visibility=['operator'],expected_revision=0,expected_head=store.snapshot(cred)['head'])
    secret=base/'credentials.json';secret.write_text(json.dumps({'host':host,'seat':cred}));secret.chmod(0o600)
    print(json.dumps({'initialized':True,'runtime_model_calls':0}));sys.exit(0)
store=WorkStore(base,{'mock.write.v1':{'run':adapter,'side_effect':'local'}})
for line in sys.stdin:
    try:
        envelope=json.loads(line)
        value=request(store,envelope['credential'],envelope['request'],host_operations=envelope.get('host_operations',False))
        print(json.dumps({'ok':True,'result':value}),flush=True)
    except (WorkError,ValueError,KeyError,OSError) as exc:
        print(json.dumps({'ok':False,'error_type':type(exc).__name__,'native_message':str(exc)}),flush=True)
