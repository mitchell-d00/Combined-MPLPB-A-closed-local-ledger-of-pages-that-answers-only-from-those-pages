"""Observe native stages for reviewed Xaman Ek phrase entries."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from mplpb_answers.frames import parse
from mplpb_answers.ordinary_questions import request
from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import write
from mplpb_combined.reader import PROFILES


def observe(packet, item):
    question = item["question"]
    with TemporaryDirectory(prefix="xaman-ek-") as temp:
        record = write(temp, doc_id="XE-SOURCE", title="Reviewed source",
                       scope="public synthetic records for question interpretation and field inspection",
                       body=item["source"], when=packet["source_time"])
        answer = answer_query(temp, question, PROFILES[packet["profile"]],
                              max_passages=packet["max_passages"], max_chars=packet["max_chars"])
        contract = answer.contract
        diagnostic = contract["diagnostic"]
        frame = parse(question)
        if contract["answer_supported"]:
            stop = None
        elif contract["kind"] == "clarify":
            stop = "source_binding"
        elif diagnostic["code"] == "interpretation_unsupported":
            stop = "interpretation"
        elif frame and frame.relation != item["relation"]:
            stop = "interpretation_requested_relation"
        elif diagnostic["code"] in {"restricted_or_unavailable", "no_eligible_sources"}:
            stop = "source_binding"
        else:
            stop = "proof"
        return {"id": item["id"], "proposal": request(question),
                "frame": frame.to_dict() if frame else None, "first_stop": stop,
                "native": contract, "source_sha256": record.hash_actual}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    raw = args.packet.read_bytes()
    packet = json.loads(raw)
    rows = [observe(packet, item) for item in packet["rows"]]
    result = {"packet_sha256": sha256(raw).hexdigest(), "native_pin": packet["native_pin"],
              "rows": rows, "distinct_questions": len({i["question"] for i in packet["rows"]})}
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2, ensure_ascii=False)
        out.write("\n")
    for row in rows:
        print(row["id"], row["first_stop"] or "supported", row["native"]["diagnostic"]["code"])


if __name__ == "__main__":
    main()
