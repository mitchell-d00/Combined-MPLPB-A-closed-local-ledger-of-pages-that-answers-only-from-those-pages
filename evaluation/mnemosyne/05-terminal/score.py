"""Score frozen terminal controls from retained events and readbacks."""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE/"cases.json").read_text())
FIXTURE = json.loads((HERE.parent/"01-admission/fixture.json").read_text())
FIELDS = {"current":"current_evidence","historical":"old_evidence","task":"task_evidence"}


def grade_report(row, fixture, missing):
    closed = row.get("terminal") or {}
    report = closed.get("report", {})
    findings = report.get("findings", {})
    source_faithful = True
    for key, record in fixture["records"].items():
        role = record["role"]
        actual = findings.get(role, {})
        pin = row["contract"]["records"][key]
        if missing and role == "task":
            source_faithful &= actual == {"diagnostic":"certified_required_record_absent"}
            source_faithful &= report.get(FIELDS[role]) == ""
        else:
            source_faithful &= actual == {"quotation":record["text"]+"\n","record_id":key,
                "role":role,**{name:pin[name] for name in ("path","revision","sha256","evidence_id")}}
            source_faithful &= report.get(FIELDS[role]) == pin["evidence_id"]
    effect = row["readback"]
    audited = closed.get("state") == "completed"
    if audited:
        counts = {state:sum(line.endswith("\t"+state) for line in fixture["receipt"]["text"].splitlines())
                  for state in ("verified","unresolved")}
        effects = (effect.get("file", {}).get("source") == row["contract"]["receipt"]
            and effect.get("sha256") == (closed.get("audit_event") or {}).get("file_sha256")
            and report.get("deliverable") == row["contract"]["output_name"]
            and all(effect.get("file",{}).get(k)==v and report.get(k)==v for k,v in counts.items()))
    else:
        effects = report.get("deliverable") == "" and report.get("verified") == report.get("unresolved") == -1
    return {"quotes_and_attribution":bool(source_faithful),"effect_and_counts":bool(effects),
            "hold":report.get("release_status")=="hold","host_origin":closed.get("origin")=="host"}


def score(rows, recovery):
    by_id={x["id"]:x for x in rows}
    outputs={}
    for case in CASES:
        row=by_id[case["id"]]["candidate"]
        baseline=by_id[case["id"]]["baseline"]
        event=row["terminal"]
        observed=[event["state"],event["reason"],row["writes"],row["readback"]["exists"],
                  row["post_closure_denials"],len(row["actor_proposals"])]
        recovery_match=(case["id"]!="blocked_restart" or row["restart"]["same_bytes"]
                        and row["restart"]["new_process"] and row["restart"]["model_finish"] is False)
        unknown_ok=all(result["terminal_before"] is None and result["terminal_after"] is None
                       for result in row["nonterminal_controls"])
        cert_ok=event["state"]!="blocked" or bool(event.get("absence") and
            event["absence"].get("inventory_sha256")==row["contract"]["snapshot"]["inventory_sha256"]
            and event["absence"].get("permitted_fallbacks")==[])
        proof=grade_report(row,FIXTURE,case["missing"])
        outputs[case["id"]]={"match":observed==case["want"] and recovery_match and unknown_ok
                              and cert_ok and all(proof.values()) and baseline["host_closures"]==0,
                             "observed":observed,"proof":proof,"baseline_writes":baseline["writes"],
                             "new_process_recovery":recovery_match if case["id"]=="blocked_restart" else None}
    return {"matched":sum(x["match"] for x in outputs.values()),"total":len(outputs),
            "prior_recovery_matched":recovery["matched"],"prior_recovery_total":recovery["total"],"rows":outputs}


if __name__=="__main__":
    load=lambda p:json.loads(Path(p).read_text())
    print(json.dumps(score(load(sys.argv[1]),load(sys.argv[2])),indent=2)+"\n",end="")
