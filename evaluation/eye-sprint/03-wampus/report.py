"""Read the frozen source excerpts and report where to check the relationship."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def build():
    packet = json.loads((ROOT / "cases.json").read_text())
    for item in packet["sources"].values():
        assert hashlib.sha256((ROOT / item["copy"]).read_bytes()).hexdigest() == item["sha256"], item["copy"]
    guidance = json.loads((ROOT / "observations.json").read_text())
    return {
        case_id: {
            "observation": guidance[case_id]["observation"],
            "inspect": [
                {"document": doc_id, "pin": case["documents"][doc_id]["pin"],
                 "locator": case["documents"][doc_id]["locator"]}
                for doc_id in guidance[case_id]["inspect"]
            ],
            "instruction": "Open the linked trace and verify it before citing it."
        } for case_id, case in packet["cases"].items()
    }

if __name__ == "__main__":
    print(json.dumps(build(), indent=2, ensure_ascii=False))
