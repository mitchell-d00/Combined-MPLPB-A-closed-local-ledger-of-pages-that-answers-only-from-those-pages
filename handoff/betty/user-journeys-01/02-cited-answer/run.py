"""Record a synthetic source and capture separate native CLI invocations."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys
from urllib.request import urlopen

here = Path(__file__).resolve().parent
plan = json.loads((here / "PLAN.json").read_text())
fixture = here / plan["source"]
output = Path(sys.argv[1]).resolve()
output.mkdir(mode=0o700)
ledger = output / "ledger"
ledger.mkdir()
assert sha256(fixture.read_bytes()).hexdigest() == plan["source_sha256"]

def timestamp():
    return datetime.now(timezone.utc).isoformat()

url = "https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/projects/mplpb.json"
start = timestamp()
with urlopen(url, timeout=25) as response:
    raw = response.read(150_001)
    assert len(raw) <= 150_000
    route = {"url": url, "status": response.status, "final_url": response.url, "start": start,
             "observed_at": timestamp(), "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}
(output / "nabu-project.json").write_bytes(raw)
(output / "nabu-observation.json").write_text(json.dumps(route, indent=2) + "\n")
project_data = json.loads(raw)
project = project_data.get("project", project_data)
assert project["slug"] == "mplpb"
assert any(link["title"] == "Public repository" and link["url"].endswith(
    "/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages"
) for link in project["links"])

def native(label, arguments, expected):
    command = [sys.executable, "-B", "-m", "mplpb_combined", *arguments]
    started = timestamp()
    result = subprocess.run(command, timeout=30, capture_output=True, check=False)
    (output / f"{label}.stdout").write_bytes(result.stdout)
    (output / f"{label}.stderr").write_bytes(result.stderr)
    (output / f"{label}.json").write_text(json.dumps({
        "argv": command, "cwd": str(Path.cwd()), "start": started,
        "end": timestamp(), "exit_status": result.returncode, "expected_exit": expected,
    }, indent=2) + "\n")
    return result.returncode

case = plan["inputs"]
assert native("write", ["write", str(ledger), "--title", case["title"], "--scope", case["scope"],
                         "--body-file", str(fixture)], 0) == 0
assert native("validate", ["validate", str(ledger), "--strict"], 0) == 0
positive = native("positive", ["ask", str(ledger), case["positive"], "--json"], case["expected_supported_exit"])
contrast = native("contrast", ["ask", str(ledger), case["contrast"], "--json"], case["expected_refusal_exit"])
assert (positive, contrast) == (case["expected_supported_exit"], case["expected_refusal_exit"])
print("Native write, strict validation, supported query and missing-field refusal met planned return codes.")
