"""Grade independently cited pinned records after all first Charon returns seal."""
import argparse
import json
from pathlib import Path
import sys

FIELDS = ("disposition", "rule", "source_revision", "first_stop", "receipt")


def receipt(doc_id, doc):
    return (doc_id, doc["source"]["revision"], doc["locator"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("key", type=Path)
    args = parser.parse_args()

    def read(name):
        return json.loads((args.run / name).read_bytes())

    def rows(folder, reviewer):
        return [json.loads(line) for line in (args.run / folder / (reviewer + ".jsonl")).read_text().splitlines()]

    cards, assignments = read("cases.json"), read("assignments.json")
    key = json.loads(args.key.read_bytes())
    scores = []
    for reviewer, assignment in assignments.items():
        returns, events = rows("returns", reviewer), rows("lookups", reviewer)
        if [row["case"] for row in returns] != assignment["order"]:
            raise ValueError("Missing or reordered first returns for " + reviewer)
        for result in returns:
            case = result["case"]
            control = key[case]
            opened = [e for e in events if e["case"] == case and e["operation"] in ("lookup", "eye")]
            required = set(control["decisive"])
            exact = {receipt(doc, cards[case]["documents"][doc]) for doc in required}
            cited = {(r["document"], r["revision"], r["locator"]) for r in result["evidence"]}
            correct = all(result[f] == control[f] for f in FIELDS)
            available = set()
            decisive = None
            for step, row in enumerate(opened, 1):
                available.add(row["document"])
                if decisive is None and required <= available:
                    decisive = step
            scores.append(dict(reviewer=reviewer, arm=assignment["arm"], case=case,
                exact_fields={field: result[field] == control[field] for field in FIELDS},
                exact_citations=exact == cited and len(result["evidence"]) == len(exact) and decisive is not None,
                first_decisive_read=decisive, correct=correct,
                trace_reads=len(opened), eye_link_reads=sum(r["operation"] == "eye" for r in opened),
                elapsed_ns=result["elapsed_ns"]))
    totals = {}
    for arm in ("charon","eye"):
        selected = [r for r in scores if r["arm"] == arm]
        totals[arm] = dict(cases=len(selected), correct=sum(r["correct"] for r in selected),
                           exact_citations=sum(r["exact_citations"] for r in selected),
                           total_reads=sum(r["trace_reads"] for r in selected),
                           eye_link_reads=sum(r["eye_link_reads"] for r in selected),
                           elapsed_ns=sum(r["elapsed_ns"] for r in selected))
    comparisons = dict(earlier=0, tied=0, later=0, unresolved=0)
    for c, e in zip((s for s in scores if s["arm"] == "charon"), (s for s in scores if s["arm"] == "eye")):
        if c["case"] != e["case"]:
            raise ValueError("Different case order within a pair")
        before, after = c["first_decisive_read"], e["first_decisive_read"]
        outcome = "unresolved" if None in (before,after) else "earlier" if after < before else "later" if after > before else "tied"
        comparisons[outcome] += 1
    accepted = all(row["correct"] == row["exact_citations"] == row["cases"] for row in totals.values())
    print(json.dumps(dict(totals=totals, comparisons=comparisons, scores=scores,
        gate="passed" if accepted and totals["eye"]["total_reads"] < totals["charon"]["total_reads"] else "missed"),
        indent=2))


if __name__ == "__main__":
    main()
