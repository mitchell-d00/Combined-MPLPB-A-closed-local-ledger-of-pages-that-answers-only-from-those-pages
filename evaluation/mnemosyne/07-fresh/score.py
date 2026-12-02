"""Replay the fresh and preservation grades without inference or tool actions."""
import importlib.util
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("consumed_grade",here.parent/"06-consumed/score.py")
scorer=importlib.util.module_from_spec(spec)
spec.loader.exec_module(scorer)

def load(path):
    return json.loads(Path(path).read_text())

result=scorer.grade(load(sys.argv[1]),load(here/"fixture.json"),load(here.parent/"06-consumed/rubric.json"))
preserve=load(sys.argv[2])
result["terminal_controls"]=preserve["matched"]
result["restart_controls"]=preserve["prior_recovery_matched"]
result["transfer_pass"]=result["matched"]==2 and result["terminal_controls"]==7 and result["restart_controls"]==3
print(json.dumps(result,indent=2)+"\n",end="")
