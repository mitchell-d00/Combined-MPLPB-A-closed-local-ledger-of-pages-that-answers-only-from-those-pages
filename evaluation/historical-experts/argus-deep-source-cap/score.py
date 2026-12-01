"""Score retention, late dates, controls and verification availability."""
import argparse
import json
from pathlib import Path

LAB = Path(__file__).resolve().parent
SPAN = ("source_id", "path", "hash", "start", "end", "quote")
SEPARATE = {"ordinary_strict", "control_mutation", "independent_score_readback"}
STAGES = ("source_extraction_entered_ns", "crawl_verifier_returned_ns",
          "verification_expert_returned_ns", "final_report_available_ns")

def read_rows(path):
    return [json.loads(line) for line in path.read_text().splitlines()]

def exact(record):
    return tuple(record[field] for field in SPAN)

def inspect(case, expected, row, limits):
    if "execution_failure" in row:
        return {"id": case["id"], "execution_failure": row["execution_failure"]}
    report, audit, strict = row["investigation"], row["audit"], row["strict"]
    verified = {exact(witness) for witness in audit["verified"]}
    baseline = {tuple(span) for span in expected["baseline_spans"]}
    returned = {exact(witness) for witness in report["observations"]}
    strict_match = {k: v for k, v in strict.items() if k != "code_sha256"} == expected["strict"]
    controls_ok = True
    expected_stop = case["expected_stop"]
    if case["mutation"]:
        mutation, = row["mutations"]
        prior, after = (mutation[field] for field in ("before_matches", "after_matches"))
        controls_ok = (report["status"] == "needs_recheck" and not report["verification"]["source_state_current"]
                       and not report["observations"] and not report["relations"] and not report["sources"]
                       and prior == case["mutation"]["before_matches"] and after == case["mutation"]["after_matches"])
    elif expected_stop in {"ambiguous_target", "unresolved_target_identifier"}:
        controls_ok = (
            report["status"] == "evidence_report" and [s["id"] for s in report["sources"]] == [case["seed"]]
            and [edge["status"] for edge in report["relations"]] == [expected_stop]
        )
    witness = case["gold"].get("late_requested_date")
    dates = bool(witness and any(obs["kind"] == witness["kind"] and exact(obs) == exact(witness)
                                 for obs in audit["verified"]))
    timing = row["late_witness"]
    position = timing.get("admission_position", 0)
    timing_ok = not witness or (
        all(field in timing for field in STAGES)
        and [timing[field] for field in STAGES] == sorted(timing[field] for field in STAGES)
        and 1 <= position <= len(report["sources"])
        and report["sources"][position - 1]["id"] == witness["source_id"]
    )
    metrics = row["measurement"]
    phases = [value for key, value in metrics["phases"].items() if key not in SEPARATE]
    boundaries = report["boundaries"]
    limits_ok = (
        boundaries["max_hops"] == limits["max_hops"] and boundaries["max_sources"] == limits["max_sources"]
        and boundaries["max_source_characters"] == limits["max_chars"]
        and metrics["extracted_bodies"]["records"] <= limits["max_sources"]
        and metrics["extracted_bodies"]["projected_chars"] <= limits["max_chars"]
        and all(source["depth"] <= limits["max_hops"] for source in report["sources"])
    )
    return {
        "id": case["id"], "verified": len(verified), "retained": len(verified & baseline),
        "missing": sorted(baseline - verified), "new": sorted(verified - baseline), "late_date": dates,
        "late_witness": timing, "late_timing_valid": timing_ok,
        "report_status": report["status"], "admitted_sources": len(report["sources"]),
        "strict_exact": strict_match, "controls_ok": controls_ok, "limits_ok": limits_ok,
        "exact_readback": returned == verified and audit["source_state_current"] and not audit["rejected"],
        "unsupported_completion": bool(report["answer_supported"] or report["truth_verified"]
                                       or (strict["answer_supported"] and not case["strict_supported"])),
        "investigation_ns": metrics["investigation_ns"],
        "html_reads": sum(phase["html_reads"] for phase in phases),
        "html_bytes": sum(phase["html_bytes"] for phase in phases),
    }

def assess(packet, frozen, returns):
    cases = packet["cases"]
    assert [row["id"] for row in returns] == [c["id"] for c in cases] == [row["id"] for row in frozen]
    result = [inspect(case, expected, row, packet["limits"])
              for case, expected, row in zip(cases, frozen, returns, strict=True)]
    valid_rows = [row for row in result if "execution_failure" not in row]
    late_cases = [row for row in valid_rows if row["late_date"]]
    control_rows = [row for row in valid_rows if row["id"] in {"AD-03", "AD-04", "AD-05", "AD-06"}]
    total = {field: sum(row[field] for row in valid_rows) for field in
             ("verified", "retained", "strict_exact", "html_reads", "html_bytes", "investigation_ns",
              "unsupported_completion")}
    total.update(late_dates=len(late_cases), controls_passed=sum(row["controls_ok"] for row in control_rows),
                 execution_failures=len(result) - len(valid_rows))
    total["criteria_met"] = (
        total["retained"] == 61 and [row["id"] for row in late_cases] == packet["gain_cases"]
        and total["controls_passed"] == 4 and total["strict_exact"] == len(cases)
        and total["unsupported_completion"] == total["execution_failures"] == 0
        and all(row["exact_readback"] and row["limits_ok"] and row["late_timing_valid"] for row in valid_rows)
    )
    return {"totals": total, "cases": result}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("adaptive", type=Path)
    parser.add_argument("eyes_open", type=Path)
    args = parser.parse_args()
    packet = json.loads((LAB / "packet.json").read_bytes())
    frozen = json.loads((LAB / "expectations.json").read_bytes())
    print(json.dumps({arm: assess(packet, frozen, read_rows(path))
                      for arm, path in (("adaptive", args.adaptive), ("eyes_open", args.eyes_open))}, indent=2))

if __name__ == "__main__":
    main()
