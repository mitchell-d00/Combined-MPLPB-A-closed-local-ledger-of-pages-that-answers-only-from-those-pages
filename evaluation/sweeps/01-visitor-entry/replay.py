"""Replay Sweeps through the normal CLI and verify citations against the ledger."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from mplpb_answers.body_text import body_text
from mplpb_answers.frames import parse
from mplpb_combined.ledger import Ledger, withdraw, write


def cli(root, packet, question, *options):
    command = [sys.executable, "-m", "mplpb_answers", "ask", str(root), question,
               "--profile", packet["profile"], "--max-passages", str(packet["max_passages"]),
               "--max-context-chars", str(packet["max_context_chars"]), *options]
    process = subprocess.run(command, capture_output=True, text=True, check=False, timeout=90)
    return {"exit": process.returncode, "stdout": process.stdout, "stderr": process.stderr}


def replay(packet):
    rows = []
    for case in packet["cases"]:
        question = case["question"]
        row = {"id": case["id"], "question": question, "matched": False}
        try:
            with tempfile.TemporaryDirectory(prefix="sweeps-01-") as work:
                root = Path(work)
                for source in case["sources"]:
                    write(root, doc_id=source["id"], title="Visitor information",
                          scope="Museum and park visitor admission opening and gate hours",
                          origin="machine", external="yes", when=packet["source_time"],
                          not_for=source.get("not_for", ""), body=source["text"])
                if case.get("withdraw"):
                    withdraw(root, case["withdraw"], when=packet["withdrawal_time"])
                serving = {r.id: r for r in Ledger(root).servable()}
                row["eligible_record_ids"] = sorted(serving)
                row["cli"] = cli(root, packet, question, "--json")
                row["normal_cli"] = cli(root, packet, question)
                native = json.loads(row["cli"]["stdout"])
                contract = native["answer_contract"]
                frame = parse(question)
                citations = [citation for claim in contract["claims"] for citation in claim["citations"]]
                locators = []
                for citation in citations:
                    record = serving[citation["source_id"]]
                    lo, hi = citation["body_start"], citation["body_end"]
                    exact = (citation["path"] == record.path and citation["hash"] == record.hash_actual
                             and citation["quote"] == body_text(record.body_html)[lo:hi])
                    locators.append({"id": record.id, "quote": citation["quote"], "start": lo,
                                     "end": hi, "exact": exact})
                expected = case["expected"]
                row.update(contract=contract, frame=frame.to_dict() if frame else None, citations=locators)
                row["matched"] = (
                    contract["question"] == question
                    and contract["kind"] == expected["kind"]
                    and contract["answer_supported"] == bool(expected["citations"])
                    and len(contract["claims"]) == expected["claim_count"]
                    and contract["diagnostic"]["code"] == expected["diagnostic"]
                    and (frame.relation if frame else None) == expected["relation"]
                    and locators == expected["citations"]
                    and row["cli"]["exit"] == row["normal_cli"]["exit"] == expected["exit"]
                    and not row["cli"]["stderr"] and not row["normal_cli"]["stderr"]
                    and all(text in contract["text"] for text in expected["answer_contains"])
                    and (not expected.get("cli_first_lines")
                         or row["normal_cli"]["stdout"].splitlines()[:2] == expected["cli_first_lines"])
                )
        except (OSError, TimeoutError, subprocess.SubprocessError, KeyError, ValueError) as exc:
            row["execution_failure"] = f"{type(exc).__name__}: {exc}"
        rows.append(row)
    return {"study": packet["study"], "distinct_questions": len({r["question"] for r in rows}),
            "executions": len(rows), "matches": sum(r["matched"] for r in rows),
            "execution_failures": sum("execution_failure" in r for r in rows),
            "unsupported_completions": sum(
                r.get("contract", {}).get("answer_supported", False) and not c["expected"]["citations"]
                for r, c in zip(rows, packet["cases"])), "rows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--sha256")
    parser.add_argument("--require-match", action="store_true")
    args = parser.parse_args()
    raw = args.packet.read_bytes()
    digest = sha256(raw).hexdigest()
    if args.sha256 and digest != args.sha256:
        parser.error("packet SHA-256 differs from commitment")
    result = replay(json.loads(raw))
    result["packet_sha256"] = digest
    result["runtime"] = os.environ.get("SWEEPS_RUNTIME", "unlabelled")
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    for row in result["rows"]:
        print(row["id"], row.get("execution_failure", row.get("contract", {}).get("diagnostic", {}).get("code")),
              "match" if row["matched"] else "miss")
    print(f'{result["matches"]}/{result["executions"]} exact, {result["execution_failures"]} execution failures')
    return int(result["execution_failures"] > 0 or args.require_match and result["matches"] != result["executions"])


if __name__ == "__main__":
    raise SystemExit(main())
