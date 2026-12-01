"""Read back the authorized reveal and apply the frozen Room to Save a Read gate."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "comparative-tests" / "tartarus-01"))
from turn_gate import TurnGate, digest, encode

STUDY = Path(__file__).resolve().parent
MODES = ("traces", "inline")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(path, expected=None):
    raw = path.read_bytes()
    if expected is not None:
        require(sha256(raw).hexdigest() == expected, f"Checksum differs for {path.name}")
    return json.loads(raw)


def store(root, name):
    config = read(root / "runner" / name / "endpoint.json")
    return TurnGate(config["database"], config["pin"])


def case_score(case, returned, events, key, grade, budget):
    timeline = [item for item in events if item["case"] == case]
    submit = [i for i, item in enumerate(timeline) if item["operation"] == "submit"]
    require(submit == [len(timeline) - 1] and bool(timeline), f"Expected a single terminal submit for {case}")
    reads = [item["trace"] for item in timeline[:submit[0]] if item["operation"] == "trace_open"]
    require(len(reads) <= budget, f"Read budget exceeded for {case}")
    witnesses = key["required_citations"]
    needed = {item["trace"] for item in witnesses}
    first = next((i for i in range(1, len(reads) + 1) if needed <= set(reads[:i])), None)
    extras = sum(item not in witnesses for item in returned["citations"])
    shapes = [encode(item) for item in returned["citations"]]
    exact = sorted(shapes) == sorted(encode(item) for item in witnesses)
    return {"case": case, "judgment_correct": grade[f"{case}:judgment"],
            "exact_citation_set": grade[f"{case}:citation_set"], "exact_set_readback_agrees": exact == grade[f"{case}:citation_set"],
            "first_full_decisive_read": first, "trace_reads": len(reads), "premature_stop": first is None,
            "extra_citations": extras, "duplicate_citations": len(shapes) - len(set(shapes))}


def score(root, score_file):
    freeze = read(STUDY / "freeze.json")
    seal = read(STUDY / "SCORE-SEAL.json")
    reveal = read(root / "runner/reveal-public-receipt.json")
    handoff = read(STUDY / "JUDGE-HANDOFF.json")
    gate = store(root, "judge-a")
    audit = gate.audit()
    require((audit["stage"], audit["version"]) == ("revealed", 4), "The authorized reveal has not completed")
    require(audit["receipts"][-2:] == [seal["seal"], reveal["reveal_receipt"]], "Score or reveal receipt differs")
    released = gate.dispatch("operator", {"op": "read", "artifact": "release"})
    require(released["code"] == "read" and released["sha256"] == reveal["reveal_receipt"]["artifact_sha256"],
            "Release artifact differs")
    grades = read(score_file, seal["score_file_sha256"])
    locked = released["value"]["score:judge-a"]["value"]
    require(grades["run_id"] == freeze["run_id"] and grades["judge_id"] == seal["judge_id"]
            and grades["grades"] == locked["grades"], "Locked judge score differs")
    neutral = read(root / "judge/first-returns.json", handoff["neutral_first_returns_sha256"])["returns"]
    assignments = read(root / "runner/assignments.json", freeze["assignment_sha256"])
    key = read(root / "judge/key.json", freeze["commitments"]["key.json"])["cases"]
    receipts = {row["alias"]: row for row in read(root / "runner/subject-receipts.json")}
    cases = freeze["cases"]
    require(set(assignments) == set(receipts) and len(receipts) == freeze["sessions"], "Subject receipts incomplete")
    require({entry["neutral"] for entry in assignments.values()} == set(neutral) == set(grades["grades"]),
            "Neutral labels differ")

    reviewers, mapping = {}, {}
    for subject, assignment in assignments.items():
        pinned = receipts[subject]
        label = assignment["neutral"]
        require(label == pinned["neutral"], "Subject and neutral receipts disagree")
        subject_audit = store(root, subject).audit()
        require(subject_audit["receipts"][-1] == pinned["seal"], "First subject seal differs")
        raw_first = read(root / "turn" / subject / (pinned["return_sha256"] + ".submitted"), pinned["return_sha256"])
        require({item["case"]: item for item in raw_first["rows"]} == neutral[label], "First return differs from blind bundle")
        sealed_return = {"retained": {case: encode(item).decode() for case, item in neutral[label].items()}}
        require(pinned["seal"]["artifact_sha256"] == digest(sealed_return), "First return hash differs from store seal")
        work = root / "review" / subject / "claimed"
        require(sha256((work / "packet.zip").read_bytes()).hexdigest() == pinned["archive_sha256"], "Claimed ZIP differs")
        raw_log = (work / "events.jsonl").read_bytes()
        require(sha256(raw_log).hexdigest() == pinned["event_log_sha256"], "Trace log differs from handoff")
        events = [json.loads(line) for line in raw_log.splitlines()]
        pair, mode = assignment["pair"], assignment["mode"]
        expected_order = cases if pair == 1 else cases[::-1]
        require(mode in MODES and [row["case"] for row in raw_first["rows"]] == expected_order,
                "Review arm or order differs")
        require((pair, mode) not in reviewers, "Matched assignment duplicated")
        mapping[label] = {"pair": pair, "mode": mode}
        reviewers[pair, mode] = {case: case_score(case, neutral[label][case], events, key[case],
                                                grades["grades"][label], freeze["read_budget_per_case"])
                                  for case in cases}

    pairs = range(1, freeze["pairs"] + 1)
    require(set(reviewers) == {(pair, mode) for pair in pairs for mode in MODES}, "Missing matched arm")
    totals = {}
    for mode in MODES:
        rows = [item for pair in pairs for item in reviewers[pair, mode].values()]
        totals[mode] = {metric: sum(item[metric] for item in rows) for metric in
                        ("judgment_correct", "exact_citation_set", "trace_reads", "premature_stop",
                         "extra_citations", "duplicate_citations", "exact_set_readback_agrees")}
        totals[mode]["returns_with_extra_citations"] = sum(item["extra_citations"] > 0 for item in rows)
        totals[mode]["returns"] = len(rows)
    matches = []
    for pair in pairs:
        for case in cases:
            control = reviewers[pair, "traces"][case]
            eye = reviewers[pair, "inline"][case]
            baseline_read, eye_read = [row["first_full_decisive_read"] for row in (control, eye)]
            relation = ("incomplete" if baseline_read is None or eye_read is None else
                        "earlier" if eye_read < baseline_read else "later" if eye_read > baseline_read else "tie")
            matches.append({"pair": pair, "case": case, "traces": control, "inline": eye,
                            "inline_full_decisive_comparison": relation})
    criteria = freeze["gate"]
    checks = {"both_arms_judgments": all(row["judgment_correct"] == criteria["judgments_per_arm"] for row in totals.values()),
              "both_arms_exact_citation_sets": all(row["exact_citation_set"] == criteria["exact_citation_sets_per_arm"] for row in totals.values()),
              "both_arms_zero_premature_stops": all(row["premature_stop"] == criteria["premature_stops_per_arm"] for row in totals.values()),
              "inline_strictly_fewer_total_trace_reads": totals["inline"]["trace_reads"] < totals["traces"]["trace_reads"]}
    decisive_comparison_counts = {
        relation: sum(match["inline_full_decisive_comparison"] == relation for match in matches)
        for relation in ("earlier", "tie", "later", "incomplete")
    }
    return {"run_id": freeze["run_id"], "judge_id": seal["judge_id"],
            "frozen_gate": criteria, "locked_score_sha256": seal["score_file_sha256"],
            "assignment_sha256": freeze["assignment_sha256"],
            "reveal_artifact_sha256": released["sha256"], "neutral_mode_mapping": mapping,
            "totals": totals, "matched_cases": matches, "decisive_comparison_counts": decisive_comparison_counts,
            "gate_checks": checks, "passed": all(checks.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("custody", type=Path)
    parser.add_argument("locked_score", type=Path)
    args = parser.parse_args()
    print(json.dumps(score(args.custody, args.locked_score), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
