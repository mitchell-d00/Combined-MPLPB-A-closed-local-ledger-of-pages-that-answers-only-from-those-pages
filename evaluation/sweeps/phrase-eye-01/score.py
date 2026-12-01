"""Score frozen first returns without altering the review trace."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rubric", type=Path)
    parser.add_argument("returns", type=Path)
    parser.add_argument("score", type=Path)
    args = parser.parse_args()
    key = json.loads(args.rubric.read_bytes())
    rows = json.loads(args.returns.read_bytes())
    if sorted((row["arm"], row["case"]) for row in rows) != sorted(
            (arm, case) for arm in ("traces", "inline") for case in key["cases"]):
        raise ValueError("Expected one first return per case and arm")
    arms = {}
    for mode in ("traces", "inline"):
        seen = [row for row in rows if row["arm"] == mode]
        arms[mode] = {
            "judgments": sum(row["judgment"] == key["cases"][row["case"]]["judgment"] for row in seen),
            "exact_citations": sum(row["citations"] == key["cases"][row["case"]]["citations"] for row in seen),
            "trace_reads": sum(row["reads"] for row in seen),
            "eye_report_reads": sum(row["eye_report_reads"] for row in seen),
            "total_reads": sum(row["reads"] + row["eye_report_reads"] for row in seen),
            "decisive_reads": {row["case"]: row["first_decisive_read"] for row in seen},
            "elapsed_ns": sum(row["elapsed_ns"] for row in seen),
        }
    control, inline = arms["traces"], arms["inline"]
    count = len(key["cases"])
    accepted = (all(a["judgments"] == a["exact_citations"] == count for a in arms.values())
                and inline["total_reads"] < control["total_reads"]
                and all(inline["decisive_reads"][case] <= control["decisive_reads"][case] for case in key["cases"]))
    result = {"cases": count, "checked_returns": len(rows), "arms": arms, "pass": accepted,
              "scope": "Deterministic trace navigation only; fresh reviewer behavior NOT_RUN."}
    with args.score.open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2)
        out.write("\n")
    print(json.dumps(result, indent=2))
    return int(not accepted)


if __name__ == "__main__":
    raise SystemExit(main())
