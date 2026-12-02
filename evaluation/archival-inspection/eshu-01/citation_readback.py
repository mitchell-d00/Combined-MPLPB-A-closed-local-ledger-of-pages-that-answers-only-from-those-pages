"""Check exact projected citations separately from the original Eshu-01 raw-offset score."""
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FREEZE = json.loads((HERE / "freeze.json").read_bytes())


def check(case, citation):
    """Project the original fixture only. Capture metadata is outside the scored spans."""
    record = case["sources"][-1]
    raw = (HERE / "fixtures" / record["file"]).read_bytes()
    assert sha256(raw).hexdigest() == record["sha256"]
    lines = (re.sub(r"[ \t]+", " ", line).strip() for line in raw.decode().splitlines())
    body = "\n".join(line for line in lines if line)
    quote = citation["quote"]
    start, end = citation["body_start"], citation["body_end"]
    return 0 <= start < end <= len(body) and body[start:end] == quote and case["literal"] in quote


def main():
    cases = {case["id"]: case for case in FREEZE["cases"]}
    receipts = []
    for filename in ("cli-first-returns.json", "browser-first-returns.json"):
        for row in json.loads((HERE / filename).read_bytes()):
            if row["grade"] != "citation_or_support_mismatch":
                continue
            if row.get("contract_readback"):
                contract = row["contract_readback"]
                revision_seen = row["imports"][-1]["review_source"]
                source_bound = all(citation["source_id"] == revision_seen
                                   for claim in contract["claims"] for citation in claim["citations"])
            else:
                contract = json.loads(row["first"]["stdout"])["answer_contract"]
                source = row["imports"][-1]
                source_bound = all((citation["source_id"], citation["hash"]) == (source["id"], source["hash"])
                                   for claim in contract["claims"] for citation in claim["citations"])
            quotes = [citation for claim in contract["claims"] for citation in claim["citations"]]
            accepted = bool(quotes) and source_bound and all(check(cases[row["id"]], q) for q in quotes)
            receipts.append({"file": filename, "case": row["id"], "original_score": row["grade"],
                             "source_bound": source_bound, "projected_citations_exact": accepted,
                             "citations": quotes})
    print(json.dumps(receipts, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
