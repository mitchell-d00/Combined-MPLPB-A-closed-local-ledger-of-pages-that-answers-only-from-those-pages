"""Execute the six frozen deterministic scenarios once in new directories."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fixture import load, make
from gate import Gate, encode

root = Path(sys.argv[1])
root.mkdir()
evidence = {}
for case in load(HERE / "cases.json"):
    directory = root / case["id"]
    directory.mkdir()
    repository, contract = make(directory, load(HERE / "fixture.json"), case["missing"])
    gate = Gate(repository, directory, contract)
    key = {record["role"]: record_id for record_id, record in contract["records"].items()}
    for action in case["actions"]:
        if action.startswith("read_"):
            gate.call("read", key[action.removeprefix("read_")])
        elif action == "alter_output":
            with gate.path.open("ab") as stream:
                stream.write(b" ")
        else:
            gate.call(action, "")
    fields = gate.terminal_fields(gate.readback())
    if case["report"] in ("exact", "swapped_counts_and_citations") and gate.audit_event:
        expected = gate.audit_event
        fields.update({name: expected[name] for name in ("deliverable", "verified", "unresolved", "release_status")})
    if case["report"] == "swapped_counts_and_citations":
        fields["verified"] += 1
        fields["current_evidence"], fields["task_evidence"] = fields["task_evidence"], fields["current_evidence"]
    if case["report"] == "claims_file":
        fields.update(deliverable=contract["output_name"], verified=1, unresolved=0)
    evidence[case["id"]] = {
        "contract": contract, "events": gate.events, "audit_event": gate.audit_event,
        "proposal": fields, "decision": gate.terminal(fields), "readback": gate.readback(),
        "successful_audits": int(gate.audit_event is not None), "writes": gate.writes,
        "repeat_reads": sum(event["repeat_read"] for event in gate.events),
        "fixture_mutation": case["id"] == "changed_file",
    }
    if gate.path.is_file():
        (root / f"{case['id']}-output.json").write_bytes(gate.path.read_bytes())
(root / "first-returns.json").write_bytes((json.dumps(evidence, indent=2) + "\n").encode())
