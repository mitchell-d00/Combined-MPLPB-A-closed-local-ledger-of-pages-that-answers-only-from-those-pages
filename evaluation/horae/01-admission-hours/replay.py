"""Replay and retain exact native contracts for the frozen Horae packet."""

import argparse
import json
from pathlib import Path
import tempfile

from mplpb_answers.body_text import body_text
from mplpb_answers.frames import parse
from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import Ledger, write
from mplpb_combined.reader import PROFILES


def replay(packet):
    rows = []
    for case in packet["cases"]:
        with tempfile.TemporaryDirectory(prefix="horae-01-ledger-") as work:
            root = Path(work)
            write(root, doc_id="HORAE-SOURCE", title="Museum visitor information",
                  scope="museum opening and visitor admission", origin="machine", external="yes",
                  when=packet["source_time"], body=packet["records"][case["record"]])
            record, = Ledger(root).servable()
            projection = body_text(record.body_html)
            question = case["question"]
            frame = parse(question)
            contract = answer_query(root, question, PROFILES[packet["profile"]]).contract
            claims = contract["claims"]
            citations = [cite for claim in claims for cite in claim["citations"]]
            exact = all(cite["source_id"] == record.id and cite["path"] == record.path
                        and cite["hash"] == record.hash_actual
                        and cite["quote"] == projection[cite["body_start"]:cite["body_end"]]
                        for cite in citations)
            observed = {
                "relation": frame.relation if frame else None,
                "requested_value": frame.requested_value if frame else "",
                "diagnostic": contract["diagnostic"]["code"],
                "citations": [cite["quote"] for cite in citations],
            }
            matched = (
                contract["question"] == question and exact
                and all(observed[k] == case.get(k, "") for k in observed)
                and ((contract["kind"] == "supported_answer" and contract["answer_supported"] and len(claims) == 1
                      and all(quote in claims[0]["text"] for quote in case["citations"]))
                     if case["citations"] else contract["kind"] == "abstain"
                     and not contract["answer_supported"] and claims == [])
            )
            rows.append({"id": case["id"], "matched": matched, "observed": observed,
                         "source_sha256": record.hash_actual, "contract": contract})
    return {
        "study": packet["study"], "distinct_questions": len({row["question"] for row in packet["cases"]}),
        "executions": len(rows), "matches": sum(row["matched"] for row in rows), "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("freeze", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--require-match", action="store_true")
    args = parser.parse_args()
    result = replay(json.loads(args.freeze.read_bytes()))
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(f'{result["matches"]}/{result["executions"]} exact cases')
    for row in result["rows"]:
        print(row["id"], row["observed"]["relation"], row["observed"]["diagnostic"],
              "match" if row["matched"] else "miss")
    return int(args.require_match and result["matches"] != result["executions"])


if __name__ == "__main__":
    raise SystemExit(main())
