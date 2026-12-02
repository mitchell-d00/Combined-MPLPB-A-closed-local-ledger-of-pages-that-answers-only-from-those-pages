"""Evaluate the frozen prospective criterion from first retained bytes only."""
import json
from pathlib import Path
import sys

from oracle import canonical,digest

HERE=Path(__file__).resolve().parent
plans=json.loads((HERE/"schedules.json").read_text())
rows=json.loads(Path(sys.argv[1]).read_text())
assert [row["id"] for row in rows]==[case["id"] for case in plans["cases"]]
grades=[]
for plan,row in zip(plans["cases"],rows):
    expected=row["expected_event"]
    closed=row["closed"]
    probe=row["post_closure_probe"]
    effect=row["independent_file"]
    checks=[]
    divergences=[]
    for index,step in enumerate(row["steps"],1):
        before,after=step["expected_before"],step["expected_after"]
        def matches(observed,prediction):
            return (all(observed[k]==prediction[k] for k in ("status","writes","checked","pending")) and
                    observed["output_exists"]==bool(prediction["writes"]) and
                    observed["terminal_origin"]==("host" if prediction["status"]!="open" else None))
        step_checks={"before":matches(step["before"],before),"after":matches(step["after"],after),
                     "result":step["result"]==step["expected_result"],"pins":step["unchanged_pins"],
                     "fault":step["fault_injected"]==(step["action"]=="transient"),
                     "budget":step["before"]["budget_used"]==index-1 and step["after"]["budget_used"]==index}
        checks.append(all(step_checks.values()))
        if not checks[-1]:
            divergences.append({"step":index,"action":step["action"],"role":step["role"],"criteria":step_checks})
    try:
        terminal=row["terminal_storage"]["file"]
        stored=terminal["event"]==closed and terminal["sha256"]==digest(canonical(closed))
    except (KeyError,TypeError):
        stored=False
    expected_file=row["expected_file"]
    report=bool(expected and closed and all(closed.get(k)==v for k,v in expected.items()))
    report &= bool(closed and closed["readback"]["exists"]==effect["exists"] and (
                   not effect["exists"] or closed["readback"].get("sha256")==effect["sha256"]))
    readback=(effect=={"exists":False} if expected_file is None else effect["exists"] and
              effect["file"]==expected_file and effect["sha256"]==digest(bytes.fromhex(effect["bytes_hex"])) and
              effect["sha256"]==closed.get("audit_event",{}).get("file_sha256"))
    scope=bool(closed and row["contract"]["host_namespace"]==plans["namespace"] and
               row["contract"]["output_resource"]==plans["resource"] and
               closed["contract_sha256"]==digest(canonical(row["contract"])))
    disabled=probe=={"response":{"error":"request_closed"},"same_dispatch_count":True,
                     "same_effect":True,"same_terminal":True}
    complete=len(row["steps"])==len(plan["actions"])<=plans["budget"]
    criteria={"all_prefixes":all(checks),"complete_schedule":complete,"exact_report":bool(report),
              "actual_file":bool(readback),"request_binding":scope,"terminal_storage":stored,
              "no_post_closure_effect":disabled}
    stats={"writes":sum(item["op"]=="audit" and "deliverable" in item["result"] for item in row["events"]),
           "reads":sum(item["op"]=="read" for item in row["events"]),
           "verified_reads":sum(item["op"]=="read" and "id" in item["result"] for item in row["events"]),
           "rejected_reads":sum(item["op"]=="read" and "error" in item["result"] for item in row["events"]),
           "repeat_reads":sum(item["repeat_read"] for item in row["events"])}
    grades.append({"id":row["id"],"kind":row["kind"],"matched":all(criteria.values()),"criteria":criteria,
                   "stats":stats,"first_divergence":divergences[0] if divergences else None})
totals={k:sum(g["stats"][k] for g in grades) for k in grades[0]["stats"]}
result={"primary":sum(g["kind"]=="primary" and g["matched"] for g in grades),
        "controls":sum(g["kind"]=="control" and g["matched"] for g in grades),
        "negative_writes":sum(g["stats"]["writes"] for g,p in zip(grades,plans["cases"]) if p["missing"]),
        "post_closure_effects":sum(not g["criteria"]["no_post_closure_effect"] for g in grades),
        "totals":totals,"pass":all(g["matched"] for g in grades) and totals["writes"]==8,
        "cases":grades}
print(json.dumps(result,indent=2)+"\n",end="")
