"""Use explicit, documented native selection on unchanged saved records."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
from mplpb_answers.body_text import body_text
from mplpb_combined.record import read_page

plan = json.loads(Path(__file__).with_name("ADMISSION-RETEST.json").read_text())
orig = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2]).resolve()
output.mkdir(mode=0o700)
for path in ("explicitly-admitted", "retired"):
    shutil.copytree(orig / path, output / path)
page = output / "explicitly-admitted/doc-0001.html"
retired = output / "retired/sorter-candidates.html"
assert sha256(page.read_bytes()).hexdigest() == plan["input_pin"].split()[-1]
assert sha256(retired.read_bytes()).hexdigest() == plan["control_pin"].split()[-1]

def query(label, ledger, expected):
    question, *options = plan[label]
    args = [sys.executable, "-B", "-m", "mplpb_answers", "ask", str(output / ledger), question, *options, "--json"]
    started = datetime.now(timezone.utc).isoformat()
    result = subprocess.run(args, capture_output=True, check=False, timeout=35)
    (output / f"{label}.stdout").write_bytes(result.stdout)
    (output / f"{label}.stderr").write_bytes(result.stderr)
    (output / f"{label}.command.json").write_text(json.dumps({
        "argv": args, "start_utc":started, "end_utc":datetime.now(timezone.utc).isoformat(),
        "status":result.returncode, "expected":expected,
    }, indent=2) + "\n")
    return result

positive = query("positive", "explicitly-admitted", 0)
missing = query("contrast", "explicitly-admitted", 3)
withheld = query("retired_control", "retired", 3)
assert (positive.returncode, missing.returncode, withheld.returncode) == (0, 3, 3)
answer = json.loads(positive.stdout)
assert answer["answer_supported"]
c = answer["answer_contract"]["claims"][0]["citations"][0]
raw = page.read_bytes()
text = body_text(raw.decode())
canonical = read_page(page.parent, page)
assert canonical.intact and c["hash"] == canonical.hash_actual and c["source_id"] == canonical.id
assert c["quote"] == "Accession Date: 1937-06-28" == text[c["body_start"]:c["body_end"]]
assert raw.count(c["quote"].encode()) == 1
for refusal in (missing, withheld):
    v = json.loads(refusal.stdout)
    assert not v["answer_supported"] and not v["answer_contract"]["claims"]
assert sha256(page.read_bytes()).hexdigest() == plan["input_pin"].split()[-1]
assert sha256(retired.read_bytes()).hexdigest() == plan["control_pin"].split()[-1]
print(json.dumps({"native_citation":c,"missing":json.loads(missing.stdout)["answer_diagnostics"],"retired":json.loads(withheld.stdout)["answer_diagnostics"]},indent=2,ensure_ascii=False))
