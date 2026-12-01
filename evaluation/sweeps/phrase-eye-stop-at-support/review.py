"""Serve questions and meter up to three trace openings per case."""
import argparse
import json
from pathlib import Path
import sys
from time import monotonic_ns


def read(path):
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def append(path, value):
    with path.open("a", encoding="utf-8") as out:
        out.write(json.dumps(value, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path)
    parser.add_argument("operation", choices=["start", "card", "open", "follow", "submit"])
    parser.add_argument("case", nargs="?")
    parser.add_argument("document", nargs="?")
    args = parser.parse_args()
    root = args.session
    rules = json.loads((root / "assignment.json").read_text())
    bank = json.loads((root / "deck.json").read_text())["cases"]
    log = root / "events.jsonl"
    returns = root / "returns.jsonl"
    prior = read(returns)
    order = rules["order"]
    next_case = order[len(prior)] if len(prior) < len(order) else None
    if args.operation == "start":
        print(json.dumps({"order": order, "budget": 3, "next": next_case}))
        return
    if not next_case or args.case != next_case:
        parser.error("Use the next case in order")
    case = bank[next_case]
    events = [row for row in read(log) if row["case"] == next_case]
    openings = [row for row in events if row["operation"] == "trace_open"]
    common = {"case": next_case, "ns": monotonic_ns()}
    if args.operation == "card":
        append(log, dict(common, operation="card"))
        card = {"question": case["question"], "choices": case["choices"], "budget": 3,
                "traces": {name: case["traces"][name]["label"] for name in case["order"]}}
        link = rules.get("links", {}).get(next_case)
        if link:
            card["pinned_link"] = dict(case["traces"][link]["citation"],
                                       command=f"follow {next_case}")
        print(json.dumps(card, ensure_ascii=False, indent=2))
        return
    if not any(row["operation"] == "card" for row in events):
        parser.error("Open the case card first")
    if args.operation == "submit":
        value = json.load(sys.stdin)
        if (set(value) != {"judgment", "reason", "citations"}
                or value["judgment"] not in case["choices"]
                or not isinstance(value["reason"], str) or not value["reason"].strip()
                or not isinstance(value["citations"], list)
                or any(not isinstance(cite, dict) or set(cite) != {"trace", "revision", "locator"}
                       for cite in value["citations"])):
            parser.error("Submit a card judgment, a reason and exact trace citations")
        # Preserve the first response even if its citations are incomplete.
        append(returns, {"case": next_case, **value})
        append(log, dict(common, operation="submit"))
        print("First return retained")
        return
    if len(openings) >= 3:
        parser.error("Trace-opening budget is exhausted")
    trace_id = (rules.get("links", {}).get(next_case) if args.operation == "follow"
                else args.document)
    if trace_id not in case["traces"]:
        parser.error("Unknown trace or pinned link")
    trace = case["traces"][trace_id]
    append(log, dict(common, operation="trace_open", trace=trace_id))
    print(json.dumps(trace, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
