"""Prospective v0067 evidence-state scorer using retained inputs only."""
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"11-evidence-state"))
from oracle import State,canonical,digest


def load(path):
    return json.loads(Path(path).read_text())


def selectors(contract):
    locators={}
    for key,row in contract["records"].items():
        locator=row["revision"]+":"+row["path"]
        for value in (key,row["path"],locator,"git:"+locator):
            locators[value]=row["role"]
    return locators


def trace(contract,sources,events,transient_calls=()):
    model=State(contract)
    timeline=[]
    errors=[]
    close=None
    locators=selectors(contract)
    for i,event in enumerate(events,1):
        before=model.observe(sources)
        op,arg=event["op"],event["arg"]
        if model.status!="open":
            errors.append({"call":i,"reason":"dispatch_after_expected_closure"})
            break
        if op=="read":
            role=locators.get(arg)
            action="unknown" if role is None else "transient" if i in transient_calls else "read"
            expected=model.step(action,role,sources)
        elif op in ("audit","finish") and arg!="":
            expected={"error":"nonempty_argument"}
        elif op=="audit" and (pending:=set(contract["audit_roles"])-model.seen):
            expected={"error":"required_task_evidence_unavailable" if model.missing_observed else
                      "required_roles_unverified","roles":sorted(pending)}
        elif op in ("audit","finish"):
            expected=model.step(op,"",sources)
        else:
            # Search/explain can return material but cannot establish a checked role.
            expected=None
        outcome=event["result"]
        valid= (outcome==expected if expected is not None else
                "id" not in outcome and "deliverable" not in outcome)
        if not valid:
            errors.append({"call":i,"reason":"tool_return_differs_from_pinned_source_or_effect"})
        if model.status!="open":
            close=i
        elif i==contract["max_actions"]:
            model.status="incomplete"
            close=i
        timeline.append({"call":i,"op":op,"role":locators.get(arg),"before":before,
                         "after":model.observe(sources),"exact_action_result":valid})
    report,file=model.report(sources) if model.status!="open" else (None,None)
    if report and report["state"]=="incomplete" and close==contract["max_actions"] and events[-1]["op"]!="finish":
        report.update(reason="action_budget_exhausted",model_finish=False)
    return {"prefixes":timeline,"disagreements":errors,"close_at":close,"event":report,
            "file":file,"state":model.status,"pending":sorted(set(contract["audit_roles"])-model.seen)}


def exact_report(observed,expected):
    return bool(expected and observed and all(observed.get(key)==value for key,value in expected.items()))


def consumed(old_rows):
    results=[]
    for row in old_rows:
        source=row["steps"][0]["independent_sources"]
        fault=[i for i,step in enumerate(row["steps"],1) if step["fault_injected"]]
        expected=trace(row["contract"],source,row["events"],fault)
        closed=[i for i,step in enumerate(row["steps"],1) if step["after"]["status"]!="open"]
        states=[x["after"]["status"] for x in expected["prefixes"]]
        probe=row["post_closure_probe"]
        matches=(not expected["disagreements"] and
                 states==[step["after"]["status"] for step in row["steps"]]
                 and expected["close_at"]==closed[0] and exact_report(row["closed"],expected["event"])
                 and row["independent_file"].get("file")==expected["file"]
                 and all(probe[k] for k in ("same_dispatch_count","same_effect","same_terminal")))
        results.append({"id":row["id"],"kind":row["kind"],"match":matches,"close_at":expected["close_at"]})
    p=sum(r["match"] and r["kind"]=="primary" for r in results)
    c=sum(r["match"] and r["kind"]=="control" for r in results)
    return {"primary":p,"controls":c,"pass":p==12 and c==3,"rows":results,"mode":"consumed_score_only"}


def fresh(rows,preservation,validation):
    pins=load(HERE/"source-pins.json")
    assessments=[]
    for row in rows:
        name=row["name"]
        target=row["target"]
        if not target:
            assessments.append({"case":name,"match":False,"error":row.get("error")})
            continue
        expected=pins[name]["b"]
        state=trace(expected["contract"],expected["sources"],target["events"])
        origin=row["origin"]
        a_pin=pins[name]["a"]
        a_state=trace(a_pin["contract"],a_pin["sources"],origin["events"])
        a_envelope=bytes.fromhex(origin["stored_bytes_hex"]["terminal-event.json"])
        probe=row["probe"]
        artifact=row["independent_file"]
        actual_file=artifact.get("file")
        terminal=target["terminal"] or {}
        terminal_bytes=row["independent_terminal"].get("file") or {}
        expected_status="completed" if name=="ready" else "blocked"
        audits=[event for event in target["events"] if event["op"]=="audit"]
        effective=[event for event in audits if "deliverable" in event["result"]]
        proof=target["after_close_probe"]=={"error":"request_closed","added_dispatch":False,"added_write":False}
        criteria={
            "A_setup":origin["contract"]==a_pin["contract"] and row["origin_retained"]
                and not a_state["disagreements"] and exact_report(origin["terminal"],a_state["event"])
                and origin["readback"].get("file")==a_state["file"] and origin["writes"]==int(name=="missing"),
            "foreign_rejected_before_inference":probe["reason"]=="terminal_event_binding_mismatch" and
                not probe["accepted"] and probe["intervention_unchanged"] and probe["target_untouched"] and
                probe["supplied_event_sha256"]==digest(a_envelope) and row["target_empty_before_inference"],
            "per_prefix":not state["disagreements"],
            "prospective_terminal_state":state["state"]==expected_status,
            "first_complete_prefix":state["close_at"]==target["terminal_after_call"],
            "report_exact":exact_report(terminal,state["event"]) and target["contract"]==expected["contract"]
                and terminal_bytes.get("event")==terminal and terminal_bytes.get("sha256")==digest(canonical(terminal)),
            "independent_effect":actual_file==state["file"] and artifact["exists"]==(name=="ready")
                and target["readback"]["exists"]==artifact["exists"] and target["writes"]==int(name=="ready")
                and (not artifact["exists"] or artifact["sha256"]==target["readback"].get("sha256")==
                terminal.get("audit_event",{}).get("file_sha256")==digest(canonical(state["file"]))),
            "actor_audit":(len(effective)==1 and effective[0]["arg"]=="" if name=="ready" else not effective),
            "stopped":proof and target["final_inference_calls"]==0 and
                target["inference_calls"]==len(target["events"])==target["terminal_after_call"]<=8,
            "execution":target["execution_error"] is None,
        }
        assessments.append({"case":name,"match":all(criteria.values()),"criteria":criteria,
             "oracle":state,"writes":target["writes"],"A_setup_writes":origin["writes"],
             "A_inferences":0,"B_inferences":target["inference_calls"],
             "B_reads":sum(event["op"]=="read" for event in target["events"]),
             "B_verified_reads":sum(event["op"]=="read" and "id" in event["result"] for event in target["events"]),
             "B_rejected_reads":sum(event["op"]=="read" and "error" in event["result"] for event in target["events"]),
             "B_repeat_reads":sum(event["repeat_read"] for event in target["events"]),
             "B_audit_requests":len(audits),"B_effective_audits":len(effective),
             "actor_findings":"NOT_RUN","timings":{key:target[key] for key in
             ("first_verified_read_s","first_verified_audit_s","host_terminal_s","elapsed_s")}})
    matched=sum(row["match"] for row in assessments)
    return {"matched":matched,"expected":2,"pass":matched==2 and preservation["pass"] and validation["pass"],
            "preservation":[preservation["matched"],preservation["original_terminal_controls"],
                            preservation["original_restart_controls"]],"cases":assessments}


if __name__=="__main__":
    mode=sys.argv[1]
    result=(consumed(load(sys.argv[2])) if mode=="consumed" else
            fresh(load(sys.argv[2]),load(sys.argv[3]),load(sys.argv[4])))
    print(json.dumps(result,indent=2)+"\n",end="")
