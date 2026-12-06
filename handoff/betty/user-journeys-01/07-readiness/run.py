"""Prepare one synthetic execution, then check exact-host output readiness."""
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from mplpb_combined.ledger import Ledger, write
from mplpb_work import Denied, WorkError, WorkStore
from mplpb_work.api import request
from mplpb_work.store import digest

here = Path(__file__).resolve().parent
plan = json.loads((here/"PLAN.json").read_text())
private, public = (Path(value).resolve() for value in sys.argv[1:3])
private.mkdir(mode=0o700)
public.mkdir(mode=0o700)

def dump(path, data):
    path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")

def file_hash(p):
    return sha256(p.read_bytes()).hexdigest() if p.is_file() else None

def token_file(path, credential):
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"w") as stream:
        json.dump({"credential":credential},stream)

corpus = private/"source"
write(corpus,doc_id="SRC-0001",title="Lantern M-74",scope="Synthetic lantern status",body=plan["source"])
source = Ledger(corpus).by_id["SRC-0001"][0]
store, host = WorkStore.create(private/"matching",{"fixture":corpus})
host_file, seat_file = private/"host.credential", private/"seat.credential"
token_file(host_file,host)
calls = []
staff = ("finder","builder")
credentials = {}
output = store.directory/"artifacts"/"lantern.txt"
output.parent.mkdir(mode=0o700)

def adapter(inputs):
    assert not calls
    calls.append(1)
    with output.open("xb") as f:
        f.write(plan["output"].encode())
    return {"result":"passed","validation":{"output written":True},"artifact":"Synthetic Lantern test output description"}

operation = "fixture.lantern.v1"
store.executors[operation] = {"run":adapter,"side_effect":"local"}
for role in staff:
    contract = {"operations":sorted({"create:task","create:evidence","create:claim","create:action","execute"}),
                "tools":[operation],"scopes":["T1"],"share_with":list(staff),"profile":"internal",
                "expires_at":datetime.now(timezone.utc).timestamp()+3600}
    identity = {"name":"synthetic receipt","provider":"local fixture","version":"1",
                "context_policy_hash":digest({"policy":"synthetic no-model"})}
    assigned = store.assign(host,seat=role,instance=role+"-fixture",model=identity,contract=contract,expected_head=store.head(host)["hash"])
    credentials[role] = assigned["credential"]
token_file(seat_file,credentials["builder"])

def add(role, id, kind, payload, deps):
    credential=credentials[role]
    return store.put(credential,id=id,kind=kind,payload=payload,dependencies=deps,visibility=list(staff),
                     expected_revision=0,expected_head=store.snapshot(credential)["head"])

add("finder","T1","task",{"goal":"Record bounded lantern fixture output","criteria":["output written"],"review_budget":3,"state":"open","acceptance":{}},{})
add("finder","E1","evidence",{"task":"T1","corpus":"fixture","source_id":source.id,"source_hash":source.hash,
    "quote":plan["source"],"query":"Synthetic lantern status"},{})
add("finder","C1","claim",{"task":"T1","proposition":plan["source"],"basis":"inference",
    "assessment":"supported_under_scope","assumptions":[],"alternatives":[],"revisit_when":"Review a changed fixture source"},{"E1":1})
add("builder","A1","action",{"task":"T1","task_revision":1,"operation":operation,"arguments":{"case":"lantern"},
    "side_effect":"local","executor_seat":"builder","state":"proposed","retry_of":{},"retry_reason":""},{"C1":1})
builder=credentials["builder"]
execution=store.execute(builder,id="A1",expected_revision=1,expected_head=store.snapshot(builder)["head"])["receipt"]
assert calls == [1] and execution["status"] == "passed"
storage=store.record_external_receipt(host,receipt=execution["id"],kind="STORE",artifact="Bound synthetic lantern file",
    local_artifact=output.name,expected_artifact_sha256=file_hash(output),expected_head=store.head(host)["hash"])
data={"op":"current_output_report","execution_receipt_id":execution["id"],"storage_receipt_id":storage["id"]}
request_path=public/"request.json"
dump(request_path,data)
dump(public/"execution.json",execution)
dump(public/"storage.json",{k:storage[k] for k in ("id","kind","local_storage")})
for variant in ("changed","absent"):
    shutil.copytree(store.directory,private/variant)
target=private/"changed"/"artifacts"/output.name
target.write_bytes(b"Changed before observation.\n")
(private/"absent"/"artifacts"/output.name).unlink()

def snapshot(selected):
    path=selected.directory/"artifacts"/output.name
    events=selected.audit(host)["events"]
    return {"db_sha256":file_hash(selected.path),"output_sha256":file_hash(path),
            "source_sha256":file_hash(corpus/source.path),"output_mtime_ns":path.stat().st_mtime_ns if path.is_file() else None,
            "event_count":len(events),"event_types":[row["type"] for row in events],"fixture_calls":len(calls)}

def cli(label, selected, credential):
    argv=[sys.executable,"-B","-m","mplpb_work","request",str(selected.directory),"--credential-file",str(credential),"--input",str(request_path)]
    start=datetime.now(timezone.utc).isoformat()
    result=subprocess.run(argv,capture_output=True,timeout=25,check=False)
    for name,raw in (("stdout",result.stdout),("stderr",result.stderr)):
        (public/f"{label}.{name}").write_bytes(raw)
    dump(public/f"{label}.command.json",{"argv":argv,"started":start,"finished":datetime.now(timezone.utc).isoformat(),"exit":result.returncode})
    return result

baseline={}
for variant,expected,reason in (("matching","ready",None),("changed","withheld","output_digest_mismatch"),("absent","withheld","output_unavailable")):
    selected=WorkStore(private/variant)
    before=snapshot(selected)
    result=cli(variant,selected,host_file)
    assert result.returncode==0,result.stderr
    cli_output=json.loads(result.stdout)
    api_output=request(selected,host,data,host_operations=True)
    dump(public/f"{variant}-api.json",api_output)
    after=snapshot(selected)
    baseline[variant]={"before":before,"after":after}
    dump(public/"snapshots.json",baseline)
    assert before==after and before["fixture_calls"]==1 and before["event_types"].count("start")==1
    for report in (cli_output,api_output):
        assert report["schema"]=="mnemosyne-current-output-v1" and report["status"]==expected
        assert report["execution_receipt_id"]==execution["id"] and report["storage_receipt_id"]==storage["id"]
        assert report["historical_execution"]["status"]=="passed"
        assert report["historical_execution"]["artifact_hash"]==execution["artifact_hash"]
        if reason:
            assert report["reasons"]==[{"code":reason}],report["reasons"]
        else:
            assert report["output"]["raw_sha256"]==before["output_sha256"]
            support={r["record_id"]:r for r in report["support"]}
            assert set(support)=={"C1","E1"}
            assert all(r["actual_revision"]==r["expected_revision"]==1 for r in support.values())
            assert support["E1"]["source"]["source_hash"]==source.hash
    stable=lambda row:{key:value for key,value in row.items() if key!="observed_at"}
    assert stable(cli_output)==stable(api_output)

selected=WorkStore(private/"matching")
before=snapshot(selected)
seat=cli("seat-denied",selected,seat_file)
assert seat.returncode==2 and "Credential rejected" in seat.stderr.decode()
denials={}
for host_enabled,error in ((True,Denied),(False,WorkError)):
    try:
        request(selected,builder,data,host_operations=host_enabled)
    except error as exc:
        denials[str(host_enabled)]=type(exc).__name__+": "+str(exc)
    else:
        raise AssertionError("Unexpected seat completion")
after=snapshot(selected)
assert before==after
baseline["seat"]={"before":before,"after":after}
dump(public/"snapshots.json",baseline)
dump(public/"seat-api.json",denials)
print(json.dumps({"host":{k:v["before"]==v["after"] for k,v in baseline.items()},
                  "fixture_executions":len(calls),"historical_status":execution["status"],"denials":denials},indent=2))
