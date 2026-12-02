"""Score archived unchanged-host traces only."""
import json
from pathlib import Path
import sys

expect=json.loads(Path(__file__).with_name("expectations.json").read_text())
results=json.loads(Path(sys.argv[1]).read_text())
assert set(results["cases"])==set(expect)
rows={}
for name,case in results["cases"].items():
    observed=[case["status"],case["reason"],case["intervention_writes"],case["valid_positive"]]
    rows[name]={"match":observed==expect[name] and case["original_retained"] and
                        not case["foreign_report_accepted"],"observed":observed}
print(json.dumps({"matched_observations":sum(x["match"] for x in rows.values()),
                  "total":len(rows),"namespace_policy":"NOT_SUPPORTED","cases":rows},indent=2)+"\n",end="")
