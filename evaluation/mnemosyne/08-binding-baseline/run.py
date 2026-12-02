"""Run the fixed synthetic restore contrasts with the unmodified host."""
import copy
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from fixture import load,make
from gate import digest,encode
from terminal_host import TerminalHost,bind_snapshot


def signature(path):
    return {"sha256":digest(path.read_bytes()),"mtime_ns":path.stat().st_mtime_ns} if path.is_file() else None


def make_positive(root,fixture,request_id):
    root.mkdir()
    source,contract=make(root,fixture,False)
    contract=bind_snapshot(source,contract,request_id)
    host=TerminalHost(source,root,contract)
    for key in contract["records"]:
        assert "id" in host.call("read",key)
    assert "deliverable" in host.call("audit","")
    readback=host.readback()
    return host,{"contract":contract,"events":host.events,"terminal":host.closed,
                 "readback":readback,"setup_writes":host.writes}


def stored(host):
    paths=(host.journal,host.terminal_path,host.path)
    return {path.name:path.read_bytes() for path in paths}


def intervene(root,target,original,observe_own=False):
    root.mkdir()
    for name,raw in original.items():
        (root/name).write_bytes(raw)
    output=root/target.contract["output_name"]
    before=signature(output)
    accepted=None
    try:
        resumed=TerminalHost.restore(target.repository,root,target.contract)
        accepted=resumed.closed
        status=accepted["state"] if accepted else "open"
        reason=resumed.call("audit","")["error"] if observe_own else "unexpected_acceptance"
        recovered_output=resumed.readback()
    except ValueError as error:
        status,reason="rejected",str(error)
        recovered_output=None
    return {"status":status,"reason":reason,"intervention_writes":int(signature(output)!=before),
            "accepted":accepted,"foreign_report_accepted":bool(accepted) and not observe_own,
            "supplied_journal_sha256":digest(original["journal.json"]),
            "supplied_terminal_sha256":digest(original["terminal-event.json"]),
            "target_contract":target.contract,"readback":recovered_output,"effect_before":before,
            "effect_after":signature(output)}


def valid(setup):
    report=setup["terminal"]["report"]
    return (setup["terminal"]["state"]=="completed" and setup["setup_writes"]==1 and
            setup["terminal"]["request_id"]==setup["contract"]["request_id"] and
            setup["readback"].get("file",{}).get("source")==setup["contract"]["receipt"] and
            report["deliverable"]==setup["contract"]["output_name"])


def run(root):
    root.mkdir()
    packet=load(HERE/"packet.json")
    entry=load(HERE.parent/"01-admission/fixture.json")
    a,setup_a=make_positive(root/"own-a",entry,packet["request_a"])
    original=stored(a)
    b,setup_b=make_positive(root/"own-b",entry,packet["request_b"])
    changed=copy.deepcopy(entry)
    task=next(row for row in changed["records"].values() if row["role"]=="task")
    task["text"]=packet["changed_task"]
    c,setup_c=make_positive(root/"own-changed",changed,packet["request_a"])
    d,setup_d=make_positive(root/"own-other-namespace",entry,packet["request_a"])
    cases={
        "own":{**intervene(root/"matching-view",a,original,observe_own=True),
               "valid_positive":valid(setup_a)},
        "foreign_request":{**intervene(root/"other-id-view",b,original),"valid_positive":valid(setup_b)},
        "changed_contract":{**intervene(root/"other-contract-view",c,original),"valid_positive":valid(setup_c)},
        "foreign_namespace":{"status":"NOT_SUPPORTED","reason":"no_namespace_coordinate",
            "intervention_writes":0,"valid_positive":valid(setup_d),"foreign_report_accepted":False,
            "equal_legacy_contract":a.contract==d.contract,"origin_namespace":packet["namespace_a"],
            "intended_namespace":packet["namespace_other"],"supplied_terminal_sha256":digest(original["terminal-event.json"])},
    }
    assert cases["foreign_namespace"]["equal_legacy_contract"]
    for row in cases.values():
        row["original_retained"]=stored(a)==original
    for name,raw in original.items():
        (root/("authentic-a-"+name)).write_bytes(raw)
    (root/"first-returns.json").write_bytes(encode({"cases":cases,"setup":{
        "own_a":setup_a,"own_b":setup_b,"changed_contract":setup_c,"other_namespace":setup_d}}))


if __name__=="__main__":
    run(Path(sys.argv[1]))
