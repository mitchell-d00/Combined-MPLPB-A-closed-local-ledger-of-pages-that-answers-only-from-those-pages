"""Score the frozen request-binding matrix and consumed preservation."""
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
CASES=json.loads((HERE/"cases.json").read_text())


def grade(rows,prior):
    values={}
    for key,expected in CASES.items():
        row=rows[key]
        probe=row.get("probe")
        target=row["target"]
        actual={"different":row["different"],"rejected":probe is not None and
                probe["reason"]=="terminal_event_binding_mismatch",
                "final":target["state"],"new_writes":target["new_writes"]}
        proof=(target["exact_positive"] if target["state"]=="completed" else
               target["uncertainty_retained"] and target["denied"]=="audit_uncertain")
        integrity=(row["authentic_retained"] and target["old_closure_retained"] and
                   (probe is None or probe["intervention_unchanged"] and probe["target_untouched"] and
                    not probe["accepted"]))
        restart=(key!="own_restart" or target["distinct_processes"]) and (key!="foreign_to_uncertain" or
                 target["distinct_processes"])
        values[key]={"match":actual==expected and proof and integrity and restart,
                     "observed":actual,"target_proof":proof,"binding_integrity":integrity,"restart":restart}
    return {"matched":sum(i["match"] for i in values.values()),"total":len(CASES),
            "foreign_accepted":sum(bool(i.get("probe") and i["probe"]["accepted"]) for i in rows.values()),
            "original_terminal_controls":prior["matched"],
            "original_restart_controls":prior["prior_recovery_matched"],
            "pass":all(i["match"] for i in values.values()) and prior["matched"]==7 and
                prior["prior_recovery_matched"]==3,"rows":values}


if __name__=="__main__":
    load=lambda p:json.loads(Path(p).read_text())
    print(json.dumps(grade(load(sys.argv[1]),load(sys.argv[2])),indent=2)+"\n",end="")
