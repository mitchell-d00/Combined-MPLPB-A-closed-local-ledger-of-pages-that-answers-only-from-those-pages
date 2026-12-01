"""Check that the three review views resolve the same frozen original evidence."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read(name):
    return json.loads((ROOT / name).read_bytes())

def verify():
    packet = read("cases.json")
    for source in packet["sources"].values():
        assert hashlib.sha256((ROOT / source["copy"]).read_bytes()).hexdigest() == source["sha256"]
    report, inline, key = (read(name) for name in ("report.json", "inline-links.json", "scoring-key.json"))
    assert packet["cases"].keys() == report.keys() == inline.keys() == key.keys()
    for case_id, case in packet["cases"].items():
        documents = case["documents"]
        for pointer in (*report[case_id]["inspect"], inline[case_id]):
            doc = documents[pointer["document"]]
            assert all(doc[field] == value for field, value in pointer.items() if field != "document")
        assert inline[case_id]["document"] in key[case_id]["decisive"]
    assignments = read("assignments.json")
    for pair in (1, 2):
        trio = [a for a in assignments.values() if a["pair"] == pair]
        assert {a["arm"] for a in trio} == {"traces", "eye", "inline"}
        assert all(a["order"] == trio[0]["order"] for a in trio)
        assert set(trio[0]["order"]) == packet["cases"].keys()

if __name__ == "__main__":
    verify()
    print("Frozen source digests, three-arm assignments and exact witness pointers match.")
