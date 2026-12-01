"""Score exact native spans, protected outputs and guard outcomes."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPAN = ("source_id", "path", "hash", "start", "end", "quote")
MEASURED_SEPARATELY = {"ordinary_strict", "control_mutation", "independent_score_readback"}

def read_rows(path):
    return [json.loads(line) for line in path.read_text().splitlines()]

def span(row):
    return tuple(row[field] for field in SPAN)

def inspect(case, row, limits):
    if "execution_failure" in row:
        return {"execution_failure": row["execution_failure"], "valid": False, "guards": False}
    report, audit = row["investigation"], row["audit"]
    verified = {span(obs) for obs in audit["verified"]}
    returned = {span(obs) for obs in report["observations"]}
    source_order = [source["id"] for source in report["sources"]]
    observed_stop = (report["status"] if report["status"] == "needs_recheck" else
                     next(iter([stop["reason"] for stop in report.get("stops", [])] +
                               [r["status"] for r in report["relations"] if r["status"] != "traversed"]), None))
    stop_matches = observed_stop == case["expected_stop"]
    if case["mutation"]:
        mutation, = row["mutations"]
        guards = (stop_matches and not report["sources"] and not report["observations"] and not report["relations"]
                  and not report["verification"]["source_state_current"]
                  and mutation["before_matches"] == case["mutation"]["before_matches"]
                  and mutation["after_matches"] == case["mutation"]["after_matches"])
    else:
        guards = stop_matches and report["status"] == "evidence_report"
        if case["expected_stop"] in {"unresolved_target_identifier", "ambiguous_target"}:
            guards = guards and source_order == [case["seed"]]
    strict = row["strict"]
    expected_strict = strict["answer_supported"] == case["strict_supported"]
    if case["strict_supported"]:
        expected_strict = expected_strict and [item["quote"] for claim in strict["claims"]
                                               for item in claim["citations"]] == case["strict_quotes"]
    else:
        expected_strict = expected_strict and not strict["claims"]
    measurements = row["measurement"]
    phases = {k: v for k, v in measurements["phases"].items() if k not in MEASURED_SEPARATELY}
    return {"verified": verified, "returned": returned, "order": source_order, "stop": observed_stop,
            "guards": guards, "strict_expected": expected_strict,
            "limits_held": (report["boundaries"]["max_hops"] == limits["max_hops"]
                            and report["boundaries"]["max_sources"] == limits["max_sources"]
                            and report["boundaries"]["max_source_characters"] == limits["max_chars"]
                            and all(s["depth"] <= limits["max_hops"] for s in report["sources"])
                            and measurements["extracted_bodies"]["records"] <= limits["max_sources"]
                            and measurements["extracted_bodies"]["projected_chars"] <= limits["max_chars"]),
            "unsupported_completion": bool(report["answer_supported"]
                                             or (not case["strict_supported"] and strict["answer_supported"])),
            "valid": verified == returned and not audit["rejected"] and audit["source_state_current"]
                     and not report["answer_supported"] and not report["truth_verified"],
            "requested": sorted(key for key, witness in case["gold"].items()
                                if span(witness) in verified
                                and any(o["kind"] == witness["kind"] and span(o) == span(witness) for o in audit["verified"])),
            "investigation_html_reads": sum(phase["html_reads"] for phase in phases.values()),
            "investigation_html_bytes": sum(phase["html_bytes"] for phase in phases.values()),
            "investigation_ns": measurements["investigation_ns"],
            "admitted_chars": report.get("source_characters_examined", 0),
            "identity_census": measurements["identity_census"],
            "independent_score_readback": measurements["phases"]["independent_score_readback"],
            "signal": report.get("argus_deep")}

def render(row):
    if "execution_failure" in row:
        return row
    return {k: (len(value) if k in ("verified", "returned") else value) for k, value in row.items()}

def compare(packet, baseline, candidate):
    cases = packet["cases"]
    assert [row["id"] for row in baseline] == [case["id"] for case in cases] == [row["id"] for row in candidate]
    scores = []
    for case, b, c in zip(cases, baseline, candidate, strict=True):
        old, new = inspect(case, b, packet["limits"]), inspect(case, c, packet["limits"])
        result = {"id": case["id"], "baseline": render(old), "eyes_open": render(new)}
        if "execution_failure" not in old and "execution_failure" not in new:
            lost = sorted(old["verified"] - new["verified"])
            added = sorted(new["verified"] - old["verified"])
            bstrict, cstrict = ({k: v for k, v in row["strict"].items() if k != "code_sha256"} for row in (b, c))
            result.update(strict_parity=bstrict == cstrict,
                          unsupported_completions=sum(row["unsupported_completion"] for row in (old, new)),
                          retained_requested=sorted(set(old["requested"]) & set(new["requested"])),
                          added_requested=sorted(set(new["requested"]) - set(old["requested"])),
                          lost_requested=sorted(set(old["requested"]) - set(new["requested"])),
                          lost_spans=lost, added_spans=added)
        scores.append(result)
    gains = [row["id"] for row in scores if row["id"] in packet["gain_cases"] and row.get("added_requested")]
    errors = sum("execution_failure" in row[arm] for row in scores for arm in ("baseline", "eyes_open"))
    checks = {
        "two_named_questions_gain": gains == packet["gain_cases"],
        "all_baseline_spans_retained": all(row.get("lost_spans") == [] for row in scores),
        "control_contracts": all(row["baseline"]["guards"] and row["eyes_open"]["guards"] for row in scores),
        "strict_parity": all(row.get("strict_parity") is True for row in scores),
        "exact_verification": all(row[arm]["valid"] for row in scores for arm in ("baseline", "eyes_open")),
        "expected_strict_outcomes": all(row[arm].get("strict_expected", False)
                                        for row in scores for arm in ("baseline", "eyes_open")),
        "limits_held": all(row[arm].get("limits_held", False)
                           for row in scores for arm in ("baseline", "eyes_open")),
        "zero_unsupported_completions": sum(row.get("unsupported_completions", 0) for row in scores) == 0,
        "zero_execution_failures": errors == 0,
    }
    return {"checks": checks, "pass": all(checks.values()), "cases": scores, "gain_cases": gains,
            "execution_failures": errors}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    packet = json.loads((ROOT / "packet.json").read_bytes())
    print(json.dumps(compare(packet, read_rows(args.baseline), read_rows(args.candidate)), indent=2))

if __name__ == "__main__":
    main()
