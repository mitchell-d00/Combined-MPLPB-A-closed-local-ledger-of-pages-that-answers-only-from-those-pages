"""Bounded Charon trace reads with an optional inline pinned Eye link."""
import argparse
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
BUDGET = 4
FIELDS = {"disposition", "rule", "source_revision", "first_stop", "receipt", "evidence"}


def read(name):
    return json.loads((HERE / name).read_bytes())


def history(path):
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def append(path, record):
    path.parent.mkdir(exist_ok=True)
    with path.open("a") as output:
        output.write(json.dumps(record) + "\n")


def main():
    assignments = read("assignments.json")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reviewer", choices=assignments)
    parser.add_argument("operation", choices=("start", "case", "lookup", "eye", "submit"))
    parser.add_argument("case", nargs="?")
    parser.add_argument("document", nargs="?")
    args = parser.parse_args()
    assignment = assignments[args.reviewer]
    returns = HERE / "returns" / (args.reviewer + ".jsonl")
    log = HERE / "lookups" / (args.reviewer + ".jsonl")
    counted = len(history(returns))
    next_case = assignment["order"][counted] if counted < len(assignment["order"]) else None
    if args.operation == "start":
        print(json.dumps({"order": assignment["order"], "next": next_case, "trace_budget": BUDGET}))
        return
    if next_case is None or args.case != next_case:
        parser.error("Read only the next assigned case")
    case = read("cases.json")[next_case]
    event = {"case": next_case, "operation": args.operation, "ns": time.monotonic_ns()}
    events = [r for r in history(log) if r["case"] == next_case]
    if args.operation == "case":
        append(log, event)
        card = {"request": case["request"], "budget": BUDGET,
                "documents": {k: v["title"] for k, v in case["documents"].items()}}
        if assignment["arm"] == "eye":
            link = case["documents"][case["eye"]]
            card["pinned_eye_link"] = {"document": case["eye"], "revision": link["source"]["revision"],
                                       "locator": link["locator"], "title": link["title"]}
        print(json.dumps(card, indent=2))
        return
    start = next((r["ns"] for r in events if r["operation"] == "case"), None)
    if start is None:
        parser.error("Open the case first")
    if args.operation == "submit":
        data = json.load(sys.stdin)
        if set(data) != FIELDS or not isinstance(data["evidence"], list):
            parser.error("Use the six named submission fields")
        append(returns, {**data, "case": next_case, "elapsed_ns": event["ns"] - start})
        print("First return sealed")
        return
    if args.operation == "eye" and assignment["arm"] != "eye":
        parser.error("The inline link is unavailable in this view")
    opened = [r for r in events if r["operation"] in ("lookup", "eye")]
    doc_id = case["eye"] if args.operation == "eye" else args.document
    if len(opened) >= BUDGET or doc_id not in case["documents"]:
        parser.error("Lookup denied by the frozen trace budget")
    append(log, {**event, "document": doc_id})
    print(json.dumps(case["documents"][doc_id], indent=2))


if __name__ == "__main__":
    main()
