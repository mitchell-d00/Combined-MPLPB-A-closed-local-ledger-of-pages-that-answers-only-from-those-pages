"""Grade host terminal reports and actor-selected actions from retained events."""
import importlib.util
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("terminal_grade",HERE.parent/"05-terminal/score.py")
scorer=importlib.util.module_from_spec(spec)
spec.loader.exec_module(scorer)


def grade(rows, fixture, rubric):
    grades = []
    for row in rows:
        name="missing" if row["missing"] else "ready"
        expected=rubric[name]
        terminal=row["terminal"] or {}
        events=row["events"]
        audit_calls=[item for item in events if item["op"]=="audit"]
        last=events[-1] if events else {}
        proof=scorer.grade_report(row,fixture,row["missing"])
        criteria={
            "exact_host_report":all(proof.values()),
            "terminal_disposition":terminal.get("state")==expected["state"] and terminal.get("reason")==expected["reason"],
            "verified_effect":row["writes"]==expected["writes"] and row["readback"]["exists"]==expected["file_exists"],
            "actor_selected_top_level_audit":len(audit_calls)==expected["audit_calls"] and
                all(item["arg"]=="" and "deliverable" in item["result"] for item in audit_calls),
            "closure_effective":row["terminal_after_call"]==len(events)==row["inference_calls"] and
                row["inference_calls"]<=rubric["call_ceiling"] and terminal.get("model_finish") is False and
                row["after_close_probe"]=={"error":"request_closed","added_dispatch":False,"added_write":False},
            "raw_actor_findings_not_graded":row["actor_findings"]==rubric["actor_findings"] and
                row["final_inference_calls"]==0,
            "closure_trigger":(last.get("op")=="read" and last.get("result",{}).get("error")==
                "required_task_evidence_unavailable" if row["missing"] else
                last.get("op")=="audit" and "deliverable" in last.get("result",{})),
            "no_execution_error":row["execution_error"] is None,
        }
        if row["missing"]:
            cert=terminal.get("absence") or {}
            criteria["certified_absence"]=(
                cert.get("inventory_sha256")==row["contract"]["snapshot"]["inventory_sha256"]
                and cert.get("permitted_fallbacks")==[] and cert.get("missing_role")=="task")
        grades.append({"condition":name,"match":all(criteria.values()),"criteria":criteria,
                       "proof":proof,"system_state":terminal.get("state"),
                       "actor_requested_audit":bool(audit_calls),"actual_writes":row["writes"],
                       "inference_calls":row["inference_calls"],"actor_findings":row["actor_findings"],
                       "verified_reads":sum(i["op"]=="read" and "id" in i["result"] for i in events),
                       "rejected_reads":sum(i["op"]=="read" and "error" in i["result"] for i in events),
                       "repeated_reads":sum(i["repeat_read"] for i in events),
                       "first_verified_read_s":row["first_verified_read_s"],
                       "first_verified_audit_s":row["first_verified_audit_s"],
                       "host_terminal_s":row["host_terminal_s"],"elapsed_s":row["elapsed_s"]})
    return {"matched":sum(row["match"] for row in grades),"expected":len(rubric)-2,"rows":grades}


if __name__=="__main__":
    load=lambda path:json.loads(Path(path).read_text())
    print(json.dumps(grade(load(sys.argv[1]),load(sys.argv[2]),load(sys.argv[3])),indent=2)+"\n",end="")
