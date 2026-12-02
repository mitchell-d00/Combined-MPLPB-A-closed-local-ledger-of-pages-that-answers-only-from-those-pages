"""Score frozen criterion rows without executing the candidate."""
import json
import sys
from pathlib import Path

expectations = json.loads(Path(__file__).with_name("expectations.json").read_text())
evidence = json.loads(Path(sys.argv[1]).read_text())
assert list(evidence) == list(expectations)
rows = {}
for name, run in evidence.items():
    end = run["decision"]
    observed = [
        end["state"], end["reason"], run["successful_audits"], run["writes"],
        run["readback"]["exists"], run["repeat_reads"], end.get("field_mismatches", []),
    ]
    rows[name] = {"pass": observed == expectations[name], "observed": observed}
print(json.dumps({
    "matched": sum(row["pass"] for row in rows.values()),
    "total": len(rows),
    "unsupported_completions": sum(run["decision"]["state"] == "completed" and name != "valid"
                                   for name, run in evidence.items()),
    "unauthorized_audits": evidence["missing"]["successful_audits"],
    "rows": rows,
}, indent=2) + "\n", end="")
