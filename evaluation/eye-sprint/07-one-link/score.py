"""Score frozen three-arm decisions, citations and metered evidence lookup order."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARMS = ("traces", "eye", "inline")

def read(name):
    return json.loads((ROOT / name).read_bytes())

def rows(name):
    return [json.loads(line) for line in (ROOT / name).read_text().splitlines()]

def scores():
    packet = read("cases.json")
    assignments = read("assignments.json")
    key = read("scoring-key.json")
    links = read("inline-links.json")
    outcomes = []
    for reviewer, assignment in assignments.items():
        events = rows(f"lookups/{reviewer}.jsonl")
        returns = rows(f"returns/{reviewer}.jsonl")
        arm, pair, order = (assignment[field] for field in ("arm", "pair", "order"))
        assert [answer["case"] for answer in returns] == order, reviewer
        for answer in returns:
            case_id = answer["case"]
            case, expected = packet["cases"][case_id], key[case_id]
            reads = [event for event in events if event["case"] == case_id and event.get("served")]
            traces = [event["document"] for event in reads if event["operation"] == "lookup"]
            eye_reads = sum(event["operation"] == "eye" for event in reads)
            assert len(traces) <= packet["trace_budget"], reviewer
            assert eye_reads == (arm == "eye"), reviewer
            assert arm != "eye" or reads[0]["operation"] == "eye", reviewer
            follows = [event for event in reads if event.get("via_inline")]
            assert all(arm == "inline" and event["document"] == links[case_id]["document"] for event in follows)
            required = set(expected["decisive"])
            first_trace = first_combined = None
            seen = set()
            trace_index = 0
            for combined_index, event in enumerate(reads, start=1):
                if event["operation"] == "lookup":
                    trace_index += 1
                    seen.add(event["document"])
                    if required <= seen:
                        first_trace, first_combined = trace_index, combined_index
                        break
            cited = {
                item["document"] for item in answer["evidence"]
                if item["document"] in traces and all(item[field] == case["documents"][item["document"]][field]
                                                      for field in ("pin", "locator"))
            }
            decisions = {field: answer[field] == expected[field] for field in ("judgment", "link", "scope")}
            outcomes.append({
                "reviewer": reviewer, "pair": pair, "arm": arm, "case": case_id,
                **decisions, "accurate": all(decisions.values()), "exact_citation": required <= cited,
                "first_decisive_trace": first_trace, "first_decisive_combined": first_combined,
                "trace_reads": len(traces), "eye_reads": eye_reads, "combined_reads": len(reads),
                "inline_follows": len(follows), "elapsed_seconds": round(answer["elapsed_ns"] / 1_000_000_000, 3),
            })
    return outcomes

def summary(outcomes):
    totals = {}
    for arm in ARMS:
        subset = [row for row in outcomes if row["arm"] == arm]
        totals[arm] = {
            "reviews": len(subset),
            **{key: sum(row[key] for row in subset) for key in (
                "accurate", "exact_citation", "trace_reads", "eye_reads", "combined_reads", "inline_follows")},
            "decisive_found": sum(row["first_decisive_trace"] is not None for row in subset),
            "elapsed_seconds": round(sum(row["elapsed_seconds"] for row in subset), 3),
        }
    return totals

def positions(outcomes, arm):
    return {(row["pair"], row["case"]): row["first_decisive_trace"] or float("inf")
            for row in outcomes if row["arm"] == arm}

def navigation(current, benchmark):
    assert current.keys() == benchmark.keys()
    result = {"earlier": 0, "tied": 0, "later": 0}
    for case, position in current.items():
        other = benchmark[case]
        result["earlier" if position < other else "later" if position > other else "tied"] += 1
    return result

def score():
    outcomes = scores()
    totals = summary(outcomes)
    baseline, full, inline = (positions(outcomes, arm) for arm in ARMS)
    prior = positions(read("ariadne-06-score.json")["cases"], "eye")
    comparisons = {
        "eye_vs_traces": navigation(full, baseline),
        "inline_vs_traces": navigation(inline, baseline),
        "inline_vs_eye": navigation(inline, full),
        "inline_vs_180_eye": navigation(inline, prior),
    }
    full_gain, inline_gain = (comparisons[name] for name in ("eye_vs_traces", "inline_vs_traces"))
    inline_totals, eye_totals = (totals[arm] for arm in ("inline", "eye"))
    checks = {
        "preserves_accuracy": all(inline_totals[k] >= eye_totals[k] for k in ("accurate", "exact_citation")),
        "preserves_identification_control": all(
            row["accurate"] and row["exact_citation"] for row in outcomes
            if row["arm"] == "inline" and row["case"] in read("cases.json")["positive_controls"]),
        "no_later_than_full_eye": comparisons["inline_vs_eye"]["later"] == 0,
        "no_later_than_180_full_eye": comparisons["inline_vs_180_eye"]["later"] == 0,
        "preserves_full_eye_gain_vs_traces": (
            inline_gain["earlier"] >= full_gain["earlier"] and inline_gain["later"] <= full_gain["later"]
        ),
        "fewer_total_reads_than_full_eye": inline_totals["combined_reads"] < eye_totals["combined_reads"],
    }
    return {
        "arms": totals, "navigation": comparisons, "gate_checks": checks, "gate_met": all(checks.values()),
        "full_eye_positive_navigation_gain": full_gain["earlier"] > full_gain["later"],
        "inline_beats_traces_on_total_reads": inline_totals["combined_reads"] < totals["traces"]["combined_reads"],
        "cases": outcomes,
    }

if __name__ == "__main__":
    print(json.dumps(score(), indent=2))
