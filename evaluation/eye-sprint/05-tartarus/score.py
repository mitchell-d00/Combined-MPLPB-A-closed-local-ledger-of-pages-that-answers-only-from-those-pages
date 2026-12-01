"""Score frozen judgments, original citations and trace navigation independently."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read(name):
    return json.loads((ROOT / name).read_bytes())

def rows(name):
    path = ROOT / name
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []

def score():
    packet = read("cases.json")
    key = read("scoring-key.json")
    assignments = read("assignments.json")
    result = []
    for reviewer, assignment in assignments.items():
        events = rows(f"lookups/{reviewer}.jsonl")
        answers = rows(f"returns/{reviewer}.jsonl")
        assert len(answers) == len(assignment["order"]), reviewer
        for answer, case_id in zip(answers, assignment["order"], strict=True):
            assert answer["case"] == case_id
            case = packet["cases"][case_id]
            expected = key[case_id]
            reads = [row for row in events if row["case"] == case_id and row.get("served")]
            traces = [row["document"] for row in reads if row["operation"] == "lookup"]
            eye_reads = sum(row["operation"] == "eye" for row in reads)
            assert len(traces) <= packet["trace_budget"]
            assert eye_reads == (assignment["arm"] == "eye")
            required = set(expected["decisive"])
            first = next((i for i in range(1, len(traces) + 1) if required <= set(traces[:i])), None)
            cited = {
                row["document"] for row in answer["evidence"]
                if row["document"] in traces and all(
                    row[field] == case["documents"][row["document"]][field]
                    for field in ("pin", "locator")
                )
            }
            fields = {field: expected[field] == answer[field] for field in ("judgment", "link", "scope")}
            result.append({
                "reviewer": reviewer, "pair": assignment["pair"], "arm": assignment["arm"], "case": case_id,
                "first_decisive_trace": first, "exact_citation": required <= cited,
                **fields, "accurate": all(fields.values()), "trace_reads": len(traces), "eye_reads": eye_reads,
                "elapsed_seconds": round(answer["elapsed_ns"] / 1_000_000_000, 3),
            })
    summary = {}
    for arm in ("traces", "eye"):
        subset = [row for row in result if row["arm"] == arm]
        summary[arm] = {
            "reviews": len(subset),
            **{field: sum(row[field] for row in subset) for field in (
                "accurate", "judgment", "link", "scope", "exact_citation", "trace_reads", "eye_reads"
            )},
            "decisive_found": sum(row["first_decisive_trace"] is not None for row in subset),
            "elapsed_seconds": round(sum(row["elapsed_seconds"] for row in subset), 3),
        }
    pairs = {"eye_earlier": 0, "traces_earlier": 0, "tie": 0}
    for eye in [row for row in result if row["arm"] == "eye"]:
        baseline = next(row for row in result if row["arm"] == "traces" and
                        (row["pair"], row["case"]) == (eye["pair"], eye["case"]))
        trace = baseline["first_decisive_trace"] or packet["trace_budget"] + 1
        report = eye["first_decisive_trace"] or packet["trace_budget"] + 1
        pairs["eye_earlier" if report < trace else "traces_earlier" if trace < report else "tie"] += 1
    controls_held = all(row["accurate"] and row["exact_citation"] for row in result
                        if row["arm"] == "eye" and row["case"] in packet["positive_controls"])
    naive, eye = summary["traces"], summary["eye"]
    passed = (
        controls_held and eye["accurate"] >= naive["accurate"] and eye["exact_citation"] >= naive["exact_citation"]
        and (eye["accurate"] > naive["accurate"] or pairs["eye_earlier"] > pairs["traces_earlier"])
    )
    return {"arms": summary, "paired_navigation": pairs, "controls_held": controls_held, "gate_met": passed, "cases": result}

if __name__ == "__main__":
    print(json.dumps(score(), indent=2))
