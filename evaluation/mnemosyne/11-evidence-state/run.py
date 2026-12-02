"""Run the one frozen, unchanged-host sequence without inference."""
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from binding_lab import build
from fixture import load
import gate as primitives
from oracle import State, file_receipt, recheck


def observe(host):
    return {"status":host.closed["state"] if host.closed else "open","writes":host.writes,
            "checked":{role:proof["evidence_id"] for role,proof in host.checked.items()},
            "pending":sorted(set(host.contract["audit_roles"])-host.checked.keys()),
            "blocker":host.blocker,"terminal_origin":host.closed["origin"] if host.closed else None,
            "budget_used":len(host.events),"output_exists":host.path.is_file()}


def run_case(path,fixture,identity,case):
    host=build(path,fixture,identity,case["missing"],initialize=False)
    contract=host.contract
    contract["snapshot"]["permitted_fallbacks"]=case["fallbacks"]
    host=type(host)(host.repository,path,contract)
    model=State(contract)
    proof=recheck(host.repository,contract)
    steps=[]
    keys={rec["role"]:key for key,rec in contract["records"].items()}
    for action,role in case["actions"]:
        if host.closed or model.status!="open":
            break
        before=observe(host)
        predicted_before=model.observe(proof)
        expected=model.step(action,role,proof)
        call="read" if action in ("read","unknown","transient") else action
        arg={"read":keys.get(role,""),"unknown":"unknown-required-task","transient":keys.get(role,"")}.get(action,"")
        if action=="transient":
            original=primitives.git
            pin=contract["records"][keys[role]]
            target=pin["revision"]+":"+pin["path"]
            injection=[]
            def fail_one(repo,*args):
                if args==("show",target) and not injection:
                    injection.append(True)
                    return subprocess.CompletedProcess(args,128,b"",b"frozen transient source-transport failure")
                return original(repo,*args)
            primitives.git=fail_one
        try:
            result=host.call(call,arg)
        finally:
            if action=="transient":
                primitives.git=original
        current_proof=recheck(host.repository,contract)
        steps.append({"action":action,"role":role,"call":{"op":call,"arg":arg},
                      "before":before,"expected_before":predicted_before,"result":result,
                      "expected_result":expected,"after":observe(host),
                      "expected_after":model.observe(current_proof),
                      "independent_sources":current_proof,"unchanged_pins":current_proof==proof,
                      "fault_injected":bool(injection) if action=="transient" else False})
    observed_effect=file_receipt(host.path)
    expect_event,expect_file=model.report(proof) if model.status!="open" else (None,None)
    terminal=file_receipt(host.terminal_path)
    after=None
    if host.closed:
        before_count=len(host.events)
        response=host.call("audit","")
        after={"response":response,"same_dispatch_count":before_count==len(host.events),
               "same_effect":observed_effect==file_receipt(host.path),
               "same_terminal":terminal==file_receipt(host.terminal_path)}
    return {"id":case["id"],"contract":contract,"kind":case["kind"],"steps":steps,
            "closed":host.closed,"expected_event":expect_event,"expected_file":expect_file,
            "independent_file":observed_effect,"terminal_storage":terminal,
            "post_closure_probe":after,"events":host.events}


root=Path(sys.argv[1])
root.mkdir()
fixture=load(HERE.parent/"10-binding-fresh/fixture.json")
plan=load(HERE/"schedules.json")
assert plan["budget"]==fixture["max_actions"]
rows=[run_case(root/case["id"],fixture,{"namespace":plan["namespace"],
                "request_id":"order-"+str(index),"resource":plan["resource"]},case)
      for index,case in enumerate(plan["cases"],1)]
(root/"first-returns.json").write_text(json.dumps(rows,indent=2)+"\n")
