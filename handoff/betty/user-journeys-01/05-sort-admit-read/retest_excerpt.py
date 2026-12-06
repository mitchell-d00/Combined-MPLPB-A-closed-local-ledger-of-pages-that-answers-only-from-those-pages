"""Admit a single exact reviewed source span, then require native field proof."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
from mplpb_answers.body_text import body_text
from mplpb_combined.record import read_page

here = Path(__file__).resolve().parent
initial = json.loads((here / "PLAN.json").read_text())
plan = json.loads((here / "EXCERPT-RETEST.json").read_text())
previous, output = (Path(value).resolve() for value in sys.argv[1:3])
output.mkdir(mode=0o700)
ledger = output / "excerpt-ledger"
ledger.mkdir()
retired = output / "retired"
shutil.copytree(previous / "retired", retired)
assert sha256((retired / "sorter-candidates.html").read_bytes()).hexdigest() == "bfa9280ff8e1bdc8c3c6221d455fb06ad5860f339f4efafe5e3771f6d7eb78f6"
review = json.loads((previous / "span-review.json").read_text())
source = here / "raw" / initial["selection"]["name"]
raw = source.read_bytes()
source_hash = sha256(raw).hexdigest()
span = review["selected"]["span"]
assert source_hash == review["source_sha256"] == initial["sources"][source.name]
assert [span["byte_start"], span["byte_end"]] == [plan["span_byte_start"], plan["span_byte_end"]]
excerpt = raw[span["byte_start"]:span["byte_end"]]
assert excerpt.decode().strip() == initial["selection"]["field"]
assert excerpt.decode() == span["text"]
file = output / "admitted-excerpt.utf8"
file.write_bytes(excerpt)
provenance = {"source": source.name, "source_sha256": source_hash, "span": span,
              "excerpt_sha256": sha256(excerpt).hexdigest(), "review": "One verified original field explicitly selected; surrounding content was not admitted in this excerpt."}
(output / "attribution.json").write_text(json.dumps(provenance, indent=2, ensure_ascii=False) + "\n")

def native(label, expected, *arguments):
    argv = [sys.executable, "-B", "-m", "mplpb_answers", *map(str,arguments)]
    started = datetime.now(timezone.utc).isoformat()
    result = subprocess.run(argv, timeout=30, capture_output=True, check=False)
    (output / f"{label}.stdout").write_bytes(result.stdout)
    (output / f"{label}.stderr").write_bytes(result.stderr)
    (output / f"{label}.command.json").write_text(json.dumps({
        "argv":argv, "start_utc":started, "end_utc":datetime.now(timezone.utc).isoformat(),
        "status":result.returncode, "expected":expected,
    }, indent=2) + "\n")
    return result

assert native("write-excerpt", 0, "write", ledger, "--title", "REED-360 reviewed excerpt",
              "--scope", "Exact reviewed field excerpt from receipt.txt verified by pinned source and byte span",
              "--body-file", file).returncode == 0
assert native("validate-excerpt", 0, "validate", ledger, "--strict").returncode == 0
p = native("positive", 0, "ask", ledger, *plan["positive"], "--json")
m = native("contrast", 3, "ask", ledger, *plan["contrast"], "--json")
w = native("retired_control", 3, "ask", retired, *plan["retired_control"], "--json")
assert (p.returncode, m.returncode, w.returncode) == (0, 3, 3)
response = json.loads(p.stdout)
assert response["answer_supported"] and response["kind"] == "return"
citation = response["answer_contract"]["claims"][0]["citations"][0]
stored = ledger / citation["path"]
bytes_on_disk = stored.read_bytes()
native_record = read_page(ledger, stored)
assert citation["source_id"] == native_record.id and citation["hash"] == native_record.hash_actual and native_record.intact
body = body_text(bytes_on_disk.decode())
assert body == initial["selection"]["field"] == citation["quote"] == body[citation["body_start"]:citation["body_end"]]
for rejected in (m, w):
    result = json.loads(rejected.stdout)
    assert not result["answer_supported"] and not result["answer_contract"]["claims"]
assert sha256(source.read_bytes()).hexdigest() == source_hash
print(json.dumps({"native_citation":citation, "saved_page_sha256":sha256(bytes_on_disk).hexdigest(),
    "attribution":provenance, "missing":json.loads(m.stdout)["answer_diagnostics"],
    "retired":json.loads(w.stdout)["answer_diagnostics"]}, indent=2, ensure_ascii=False))
