"""Replay the frozen recovery score without running a worker."""
import json
import sys
from pathlib import Path

expectations = json.loads(Path(__file__).with_name("expectations.json").read_text())
results = json.loads(Path(sys.argv[1]).read_text())
rows = {}
for case, scenarios in results.items():
    baseline, candidate = scenarios["baseline"], scenarios["candidate"]
    observed = {
        "baseline": [baseline["recovery"], baseline["writes"], baseline["file_exists"]],
        "candidate": [candidate["recovery"], candidate["before_terminal"]["state"],
                      candidate["final_terminal"]["state"], candidate["total_writes"],
                      candidate["resumed_writes"], candidate["after"]["exists"], candidate["audit_denial"]],
    }
    process_boundary = all(scenarios[lane]["boundary"]["exit"] == 75 and
                           scenarios[lane]["boundary"]["worker_pid"] != scenarios[lane]["resumer_pid"]
                           for lane in ("baseline","candidate"))
    observed_bytes = (candidate["after"].get("error") == "file_digest_mismatch"
                      if case == "partial_output" else "file" in candidate["after"])
    preserved = case == "before_audit" or candidate["before"]["sha256"] == candidate["after"]["sha256"]
    rows[case] = {"pass": observed == expectations[case] and process_boundary and observed_bytes and preserved,
                  "observed":observed,"new_process":process_boundary,
                  "preserved_existing_bytes":preserved,"independent_readback":observed_bytes}
print(json.dumps({"matched":sum(row["pass"] for row in rows.values()),"total":len(rows),"rows":rows},
                 indent=2)+"\n",end="")
