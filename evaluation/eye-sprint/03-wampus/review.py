"""Serve the next frozen case and retain the first response and timed reads."""
import argparse
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parent

def read(name):
    return json.loads((ROOT / name).read_bytes())

def append(path, row):
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(row, ensure_ascii=False) + "\n")

def history(path):
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reviewer", choices=read("assignments.json"))
    parser.add_argument("operation", choices=["start", "case", "lookup", "eye", "submit"])
    parser.add_argument("case", nargs="?")
    parser.add_argument("document", nargs="?")
    args = parser.parse_args()
    assignment = read("assignments.json")[args.reviewer]
    event_path = ROOT / "lookups" / f"{args.reviewer}.jsonl"
    return_path = ROOT / "returns" / f"{args.reviewer}.jsonl"
    submitted = history(return_path)
    order = assignment["order"]
    next_case = order[len(submitted)] if len(submitted) < len(order) else None
    if args.operation == "start":
        print(json.dumps({"arm": assignment["arm"], "order": order, "next": next_case}))
        return
    if next_case is None or args.case != next_case:
        parser.error("Only the next case can be reviewed")
    packet = read("cases.json")
    case = packet["cases"][next_case]
    events = [row for row in history(event_path) if row["case"] == next_case]
    start = next((row["ns"] for row in events if row["operation"] == "case"), None)
    event = {"case": next_case, "operation": args.operation, "ns": time.monotonic_ns()}
    if args.operation == "case":
        append(event_path, event)
        print(json.dumps({
            "question": packet["question"], "case": case["card"],
            "choices": packet["choices"], "trace_budget": packet["trace_budget"],
            "eye_budget": 1 if assignment["arm"] == "eye" else 0,
            "documents": {key: doc["label"] for key, doc in case["documents"].items()},
        }, indent=2))
        return
    if start is None:
        parser.error("Open the case first")
    if args.operation == "submit":
        answer = json.load(sys.stdin)
        if set(answer) != {"judgment", "link", "scope", "evidence", "reason"}:
            parser.error("Provide all five required fields")
        if any(answer[key] not in packet["choices"][key] for key in ("judgment", "link", "scope")):
            parser.error("Use the choices on the case card")
        if (not isinstance(answer["evidence"], list) or
                any(not isinstance(row, dict) or set(row) != {"document", "pin", "locator"}
                    for row in answer["evidence"]) or
                not isinstance(answer["reason"], str) or not answer["reason"].strip()):
            parser.error("Supply citation records and a short reason")
        if assignment["arm"] == "eye" and not any(row["operation"] == "eye" and row["served"] for row in events):
            parser.error("The Eye arm must open its report before submitting")
        append(return_path, {**answer, "case": next_case, "elapsed_ns": event["ns"] - start})
        print("First response sealed")
        return
    reads = sum(row["operation"] == args.operation and row["served"] for row in events)
    if args.operation == "eye":
        allowed = assignment["arm"] == "eye" and reads == 0
        content = read("report.json")[next_case] if allowed else None
    else:
        event["document"] = args.document
        allowed = reads < packet["trace_budget"] and args.document in case["documents"]
        content = case["documents"][args.document] if allowed else None
    append(event_path, {**event, "served": allowed})
    if not allowed:
        parser.exit(1, "Lookup denied\n")
    print(json.dumps(content, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
