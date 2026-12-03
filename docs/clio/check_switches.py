"""Check the retained continuation switches without rerunning a model or audit."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def check(root=ROOT):
    root = Path(root)
    m = json.loads((root / "continuation-switches.json").read_text())
    raw = (root / m["first_return_path"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != m["first_return_sha256"]:
        raise ValueError("First-return bytes differ from the retained checksum")
    r = json.loads(raw)
    reads = [e["result"] for e in r["events"] if e["op"] == "read" and "id" in e["result"]]
    records = {v["id"] for v in reads}
    if records != {"DEC-01", "DEC-02", "TASK-03"} or len(reads) != 3:
        raise ValueError("Recovered record inventory differs")
    for record in reads:
        if not all(record.get(k) for k in ("revision", "path", "blob", "source", "evidence_id")):
            raise ValueError("Incomplete verified-read coordinates")
    if any(e["op"] == "audit" for e in r["events"]):
        raise ValueError("The retained audit-off observation changed")
    if r["events"][-1]["op"] != "finish" or r["events"][-1]["arg"] != "audit":
        raise ValueError("Stopping event differs")
    if r["execution_error"] is not None or r["audit_readback"] is not None:
        raise ValueError("Missing-file readback or execution status differs")
    if r["first_return"]["deliverable"] != m["expected_file"]:
        raise ValueError("Reported filename differs from the expected-output boundary")
    states = [(s["id"], s["state"]) for s in m["switches"]]
    if len(states) != 5 or [s for _, s in states] != ["ON", "OFF", "ABSENT", "RETAINED", "AUTHORIZED_FOLLOWUP"]:
        raise ValueError("Incomplete switch map")
    for switch in m["switches"]:
        if not switch["evidence"] or not switch["components"] or not switch["open_work"]:
            raise ValueError("Switch lacks evidence, component or open-work binding")
    return {"case": m["case"], "source_head": m["source_head"],
            "first_return_sha256": m["first_return_sha256"],
            "states": dict(states),
            "scope": "Historical observation replay only. Follow-up authorization is a sourced record, not a new grant or semantic authority decision.",
            "new_model_calls": 0, "audit_executions": 0}

if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
