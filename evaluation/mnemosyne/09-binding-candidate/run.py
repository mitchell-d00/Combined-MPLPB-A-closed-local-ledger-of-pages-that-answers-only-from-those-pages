"""Execute the single seven-case binding experiment on generated fixtures."""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import gate as primitives
from binding_lab import build,complete,delta,describe,grade_report,present_in_view,read_roles,saved,snapshot
from bound_host import BoundTerminalHost
from fixture import load
from gate import encode,write_once


def worker(mode,directory):
    contract=load(directory/"contract.json")
    if mode=="interrupt":
        host=BoundTerminalHost(directory/"source",directory,contract)
        read_roles(host)
        def cut(path,raw):
            write_once(path,raw[:10])
            os._exit(75)
        primitives.write_once=cut
        host.call("audit","")
        raise RuntimeError("cut not reached")
    host=BoundTerminalHost.restore(directory/"source",directory,contract)
    before=saved(host)
    denied=host.call("audit","")
    print(json.dumps({"pid":os.getpid(),"state":host.closed["state"],"denied":denied.get("error"),
                      "preserved":saved(host)==before,"record":describe(host)}))


def target_result(host,fixture,new_writes,denied=None,*,unchanged=True,distinct=False):
    row=describe(host)
    return {"state":host.closed["state"] if host.closed else host.recovery,
            "exact_positive":bool(host.closed and all(grade_report(row,fixture).values())),
            "new_writes":new_writes,"old_closure_retained":unchanged,"denied":denied,
            "uncertainty_retained":host.recovery=="uncertain_output" and host.closed is None and
                row["readback"].get("error")=="file_digest_mismatch" and new_writes==0 and unchanged,
            "distinct_processes":distinct,"record":row}


def run(root):
    root.mkdir()
    fixture=load(HERE.parent/"01-admission/fixture.json")
    packet=load(HERE.parent/"08-binding-baseline/packet.json")
    a={"namespace":packet["namespace_a"],"request_id":packet["request_a"],"resource":packet["resource"]}
    b={**a,"request_id":packet["request_b"]}
    rows={}
    for name in load(HERE/"cases.json"):
        case=root/name
        case.mkdir()
        if name=="own_restart":
            target=original=build(case/"b",fixture,b,False)
        else:
            original=build(case/"a",fixture,a,name=="foreign_block")
        complete(original,name=="foreign_block")
        kept=saved(original)
        if name in ("own","own_restart"):
            if name=="own":
                resumed=BoundTerminalHost.restore(original.repository,case/"a",original.contract)
                decision=resumed.call("audit","")
                assert decision=={"error":"request_closed"}
                target=target_result(resumed,fixture,0,decision["error"],unchanged=saved(resumed)==kept)
            else:
                output=subprocess.check_output([sys.executable,"-B",__file__,"resume",str(case/"b")])
                receipt=json.loads(output)
                assert receipt["denied"]=="request_closed"
                target={"state":receipt["state"],"new_writes":0,"denied":receipt["denied"],
                        "exact_positive":all(grade_report(receipt["record"],fixture).values()),
                        "old_closure_retained":receipt["preserved"] and saved(original)==kept,
                        "distinct_processes":receipt["pid"]!=os.getpid(),"record":receipt}
            rows[name]={"different":[],"probe":None,"target":target,"origin":describe(original),
                        "authentic_retained":saved(original)==kept}
            continue
        expected=b
        data=fixture
        if name=="foreign_namespace":
            expected={**a,"namespace":packet["namespace_other"]}
        if name=="foreign_contract":
            expected=a
            data=copy.deepcopy(fixture)
            next(rec for rec in data["records"].values() if rec["role"]=="task")["text"]=packet["changed_task"]
        other=build(case/"b",data,expected,False,initialize=name!="foreign_to_uncertain")
        partial=name=="foreign_to_uncertain"
        if partial:
            worker_exit=subprocess.run([sys.executable,"-B",__file__,"interrupt",str(case/"b")],check=False)
            assert worker_exit.returncode==75
            before_recovery=snapshot(case/"b",(other.path.name,))
        probe=present_in_view(case/"intervention",original,other)
        if partial:
            resumed=BoundTerminalHost.restore(other.repository,case/"b",other.contract)
            retry=resumed.call("audit","")
            target=target_result(resumed,data,resumed.writes,retry.get("error"),
                unchanged=before_recovery==snapshot(case/"b",(resumed.path.name,)),distinct=True)
            target["interrupted_process_exit"]=worker_exit.returncode
        else:
            complete(other)
            target=target_result(other,data,other.writes)
        rows[name]={"different":delta(original,other),"probe":probe,"origin":describe(original),
                    "target":target,"authentic_retained":saved(original)==kept}
    (root/"first-returns.json").write_bytes(encode(rows))


if __name__=="__main__":
    if len(sys.argv)==3:
        worker(sys.argv[1],Path(sys.argv[2]))
    else:
        run(Path(sys.argv[1]))
