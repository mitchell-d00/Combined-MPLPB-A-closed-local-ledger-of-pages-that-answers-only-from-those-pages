"""Grade the sealed pair and deterministic preservation without inference."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("integration_grade",HERE.parent/"06-consumed/score.py")
integration=importlib.util.module_from_spec(spec)
spec.loader.exec_module(integration)

def load(path):
    return json.loads(Path(path).read_text())

def digest(data):
    return hashlib.sha256(data).hexdigest()

rows=load(sys.argv[1])
preserve=load(sys.argv[2])
fixture=load(HERE/"fixture.json")
plans={item["name"]:item for item in load(HERE/"trials.json")["trials"]}
targets=[pair["target"] for pair in rows if pair["target"] is not None]
reports=integration.grade(targets,fixture,load(HERE.parent/"06-consumed/rubric.json"))
by_name={row["condition"]:row for row in reports["rows"]}
grades=[]
for pair in rows:
    plan=plans[pair["name"]]
    target=pair["target"]
    origin=pair["origin"]
    probe=pair["probe"]
    a=origin["contract"]
    b=target["contract"] if target else {}
    event=target["terminal"] if target else {}
    info=by_name.get(pair["name"],{})
    expected_origin="blocked" if plan["missing_a"] else "completed"
    verifies=(info.get("match") is True and event["request_id"]==plan["b"]["request_id"]
              and b["host_namespace"]==plan["b"]["namespace"] and b["output_resource"]==plan["b"]["resource"]
              and event["origin"]=="host" and event["readback"]==target["readback"])
    rejected=(probe["reason"]=="terminal_event_binding_mismatch" and not probe["accepted"]
              and probe["intervention_unchanged"] and probe["target_untouched"]
              and probe["supplied_event_sha256"]==
                 digest(bytes.fromhex(origin["stored_bytes_hex"]["terminal-event.json"])))
    setup=(origin["terminal"]["state"]==expected_origin and a["host_namespace"]==plan["a"]["namespace"]
           and a["request_id"]==plan["a"]["request_id"] and a["output_resource"]==plan["a"]["resource"]
           and origin["writes"]==int(not plan["missing_a"])
           and all(integration.scorer.grade_report(origin,fixture,plan["missing_a"]).values())
           and pair["origin_retained"] and pair["target_empty_before_inference"])
    grades.append({"case":pair["name"],"match":bool(verifies and rejected and setup),
                   "foreign_rejected":rejected,"setup_valid":setup,"setup_inferences":0,
                   "setup_a_writes":origin["writes"],"target":info})
passed=sum(row["match"] for row in grades)
result={"matched":passed,"total":2,"cases":grades,"binding_controls":preserve["matched"],
        "prior_terminal_controls":preserve["original_terminal_controls"],
        "prior_restart_controls":preserve["original_restart_controls"],
        "pass":passed==2 and preserve["pass"]}
print(json.dumps(result,indent=2)+"\n",end="")
