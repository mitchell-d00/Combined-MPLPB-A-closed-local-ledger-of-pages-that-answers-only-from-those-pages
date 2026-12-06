"""Verify sorter observations, admission and strict support as separate steps."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys

here = Path(__file__).resolve().parent
plan = json.loads((here / "PLAN.json").read_text())
raw = here / "raw"
out = Path(sys.argv[1]).resolve()
out.mkdir(mode=0o700)
assert {p.name: sha256(p.read_bytes()).hexdigest() for p in raw.iterdir()} == plan["sources"]

def timestamp():
    return datetime.now(timezone.utc).isoformat()

def native(label, module, expected, *args):
    argv = [sys.executable, "-B", "-m", module, *map(str, args)]
    start = timestamp()
    process = subprocess.run(argv, capture_output=True, timeout=30, check=False)
    (out / f"{label}.stdout").write_bytes(process.stdout)
    (out / f"{label}.stderr").write_bytes(process.stderr)
    (out / f"{label}.command.json").write_text(json.dumps({
        "argv": argv, "start": start, "end": timestamp(), "cwd": str(Path.cwd()),
        "exit_status": process.returncode, "expected": expected,
    }, indent=2) + "\n")
    assert process.returncode == expected, (label, process.returncode, expected)
    return process.stdout

sorter = "mplpb_work.sorter_v2"
reader = "mplpb_answers"
draft = out / "as-observed.json"
compare = out / "compared.json"
native("observe", sorter, 0, "sort", raw, "--mode", "not-compared", "--output", draft)
native("compare", sorter, 0, "sort", raw, "--mode", "compare", "--output", compare)
native("verify-originals", sorter, 0, "verify", compare, "--sources", raw)
native("peruse", sorter, 0, "peruse", compare, "--sources", raw, "--max-items", 8)
before, graph = [json.loads(p.read_bytes()) for p in (draft, compare)]
assert before["complete"] and graph["complete"]
assert before["sources"] == graph["sources"] and before["nodes"] == graph["nodes"]
assert graph["edges"][:len(before["edges"])] == before["edges"]
source_map = {source["id"]: source for source in graph["sources"]}
assert len(source_map) == len(plan["sources"])
for source in source_map.values():
    content = (raw / source["path"]).read_bytes()
    assert source["bytes"] == len(content) and source["raw_sha256"] == "sha256:" + sha256(content).hexdigest()
selection = plan["selection"]
chosen_bytes = (raw / selection["name"]).read_bytes()
chosen_text = chosen_bytes.decode()
chosen = []
current = []
for node in graph["nodes"]:
    assess = node["assessment"]
    assert assess["serving_eligibility"] == "not_evaluated"
    assert not assess["answer_supported"] and not assess["source_support_established"]
    s = node["span"]
    source = source_map[s["source_id"]]
    assert s["path"] == source["path"] and s["source_sha256"] == source["raw_sha256"]
    data = (raw / s["path"]).read_bytes()
    text = data.decode()
    char_start, char_end = s["char_start"], s["char_end"]
    byte_start, byte_end = s["byte_start"], s["byte_end"]
    assert byte_start == len(text[:char_start].encode()) and byte_end == len(text[:char_end].encode())
    assert data[byte_start:byte_end] == text[char_start:char_end].encode()
    if "text" in s:
        assert s["text"] == text[char_start:char_end]
    if node["kind"] == "declared_status" and node.get("value") == "current":
        current.append(node["id"])
    if node["kind"] == "statement" and s["path"] == selection["name"] and selection["field"] in s.get("text", ""):
        chosen.append({"id": node["id"], "span": s})
assert current and len(chosen) == 1 and chosen[0]["span"]["byte_start"] > chosen[0]["span"]["char_start"]
review = {
    "operator_action": "Explicit review of original source bytes before native admission. Only the receipt was selected.",
    "sources_checked": len(source_map), "sorter_nodes_verified": len(graph["nodes"]),
    "current_status_proposals": current, "selected": chosen[0],
    "source_sha256": sha256(chosen_bytes).hexdigest(),
}
(out / "span-review.json").write_text(json.dumps(review, ensure_ascii=False, indent=2) + "\n")

changed = out / "changed-copy"
shutil.copytree(raw, changed)
(changed / selection["name"]).write_text(chosen_text.replace(selection["field"] + "\n", ""))
native("reject-changed-bytes", sorter, 2, "verify", compare, "--sources", changed)

retired = out / "retired"
native("export-retired", sorter, 0, "export-retired", compare, "--sources", raw, "--ledger", retired)
native("retired-valid-container", reader, 0, "validate", retired, "--strict")
native("inspect-retired", reader, 0, "show", retired, "SORTER-CANDIDATES")
native("retired-ineligible-gate", reader, 3, "gate", retired, "sorter candidate inspection", "--profile", "internal", "--json")
withheld = json.loads(native("retired-ineligible-ask", reader, 3, "ask", retired, selection["question"], "--json"))
assert withheld["kind"] == "not_in_corpus" and not withheld["answer_supported"]

admitted = out / "explicitly-admitted"
admitted.mkdir()
native("admit-verified-original", reader, 0, "write", admitted, "--title", "REED-360 receipt",
       "--scope", "REED-360 accession receipt", "--body-file", raw / selection["name"])
native("admitted-validate", reader, 0, "validate", admitted, "--strict")
supported = json.loads(native("ask-admitted", reader, 0, "ask", admitted, selection["question"], "--json"))
assert supported["answer_supported"]
cite = supported["answer_contract"]["claims"][0]["citations"][0]
assert cite["quote"] == selection["field"] and cite["source_id"] == "DOC-0001"
admitted_bytes = (admitted / cite["path"]).read_bytes()
assert admitted_bytes.count(cite["quote"].encode()) == 1
assert {p.name: sha256(p.read_bytes()).hexdigest() for p in raw.iterdir()} == plan["sources"]
print(json.dumps({"review": review, "native_citation": cite, "admitted_file_sha256": sha256(admitted_bytes).hexdigest()},ensure_ascii=False,indent=2))
