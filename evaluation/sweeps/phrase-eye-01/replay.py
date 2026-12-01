"""Meter a deterministic matched review of phrase-to-proof traces."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import monotonic_ns


def view(document, root):
    raw = (root / document["path"]).read_bytes()
    if sha256(raw).hexdigest() != document["sha256"]:
        raise ValueError(f"Trace bytes differ: {document['path']}")
    rows = json.loads(raw)["rows"]
    row = rows[document["index"]]
    if row["id"] != document["case"]:
        raise ValueError("Trace locator points to a different case")
    return row


def decide(trace, proposal):
    if trace is None:
        return None
    request = trace["verified_request"]
    contract = trace["native"]
    if (request and request["rule"] == "admission_hours"
            and request["original_question"] == request["eligibility_question"] == contract["question"]
            and contract["kind"] == "supported_answer"
            and any("Ticketed visitors are admitted from" in citation["quote"]
                    for claim in contract["claims"] for citation in claim["citations"])):
        return "supported_entry"
    if (not request and contract["claims"] == []
            and trace["unresolved"] and trace["state"] == "unresolved_clauses"):
        return "unresolved_time_condition"
    if not request and not contract["claims"] and len(trace["alternatives"]) > 1:
        return "competing_labels"
    if (not request and not contract["claims"] and trace["state"] == "unresolved_rule"
            and "confirmed change" in trace["unresolved"] and proposal
            and proposal["source"].startswith("Please move ")
            and "No change has been confirmed." in proposal["source"]):
        return "proposed_reschedule_unconfirmed"
    return None


def review(case, arm, root, budget):
    docs = case["documents"]
    # The card is common to both arms. The inline locator carries no trace text.
    order = list(case["trace_order"])
    if arm == "inline":
        link = case["inline_link"]
        order = [link] + [name for name in order if name != link]
    started = monotonic_ns()
    events = []
    judgment, citations = None, []
    seen = {}
    for key in order[:budget]:
        document = docs[key]
        seen[key] = view(document, root)
        decision = decide(seen.get("binding"), seen.get("map"))
        events.append({"document": key, "decisive": decision is not None,
                       "elapsed_ns": monotonic_ns() - started})
        if decision is not None:
            judgment = decision
            cited = ["binding", "map"] if decision == "proposed_reschedule_unconfirmed" else ["binding"]
            citations = [{field: docs[key][field] for field in ("revision", "path", "locator", "sha256")}
                         for key in cited]
            break
    return {"case": case["id"], "arm": arm, "judgment": judgment, "citations": citations,
            "reads": len(events), "first_decisive_read": len(events) if judgment else None,
            "eye_report_reads": 0, "events": events, "elapsed_ns": monotonic_ns()-started}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("freeze", type=Path)
    parser.add_argument("returns", type=Path)
    args = parser.parse_args()
    packet = json.loads(args.freeze.read_bytes())
    root = args.freeze.resolve().parent
    findings = [review(case, arm, root, packet["trace_budget"]) for arm in ("traces", "inline")
                for case in packet["cases"]]
    with args.returns.open("x", encoding="utf-8") as out:
        json.dump(findings, out, indent=2)
        out.write("\n")


if __name__ == "__main__":
    main()
