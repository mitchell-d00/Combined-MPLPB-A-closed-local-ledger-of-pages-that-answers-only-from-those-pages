"""Create a native ledger, exit, then reopen its original and stale-copy state."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import os
import shutil
import subprocess
import sys

here = Path(__file__).resolve().parent
plan = json.loads((here / "PLAN.json").read_text())
stage, argument = sys.argv[1:]
root = Path(argument).resolve()
ledger = root / "ledger"

def timestamp():
    return datetime.now(timezone.utc).isoformat()

def write(name, value):
    (root / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def native(label, *args):
    argv = [sys.executable, "-B", "-m", "mplpb_answers", *map(str,args)]
    start = timestamp()
    proc = subprocess.run(argv, capture_output=True, timeout=20, check=False)
    (root / f"{label}.stdout").write_bytes(proc.stdout)
    (root / f"{label}.stderr").write_bytes(proc.stderr)
    write(f"{label}.command.json", {"argv":argv, "start":start, "end":timestamp(), "exit":proc.returncode, "worker_pid":os.getpid()})
    return proc

def statuses(record_directory):
    return {path.name:digest(path) for path in sorted(record_directory.glob("*.html"))}

if stage == "driver":
    root.mkdir(mode=0o700)
    records = []
    for phase in ("save","recover","stale"):
        args = [sys.executable, "-B", str(Path(__file__).resolve()), phase, str(root)]
        start = timestamp()
        with (root / f"{phase}-worker.stdout").open("xb") as stdout, (root / f"{phase}-worker.stderr").open("xb") as stderr:
            process = subprocess.Popen(args, stdout=stdout, stderr=stderr)
            records.append({"phase":phase, "argv":args, "pid":process.pid, "started":start,
                            "closed":None, "exit":None})
            records[-1]["exit"] = process.wait(timeout=90)
            records[-1]["closed"] = timestamp()
            write("worker-processes.json", records)
        assert records[-1]["exit"] == 0, records[-1]
    assert len({row["pid"] for row in records}) == 3
    assert records[0]["closed"] < records[1]["started"] < records[2]["started"]
    print(json.dumps({"fresh_recovery":json.loads((root/"recovered.json").read_text()),
        "stale_copy":json.loads((root/"stale-result.json").read_text()),"workers":records},indent=2))
elif stage == "save":
    assert not ledger.exists()
    ledger.mkdir(mode=0o700)
    src = here / plan["input_file"]
    assert src.read_text().strip() == plan["expected_quote"]
    assert native("write-source", "write",ledger,"--title","Copper Gate synthetic timetable","--scope","Copper Gate opening time","--body-file",src).returncode == 0
    result = native("recorded-original-answer","ask",ledger,plan["question"],"--record-id","DOC-0001","--field",plan["field"],"--json")
    assert result.returncode == 0
    answer = json.loads(result.stdout)
    c = answer["answer_contract"]["claims"][0]["citations"][0]
    assert answer["answer_supported"] and c["quote"] == plan["expected_quote"]
    form = "\n\n".join([
        "Disposition: " + plan["historical_disposition"],
        "Saved result: " + c["quote"],
        "Source revision: " + c["hash"],
        "Next step: " + plan["next_step"],
    ])
    assert native("write-disposition", "write",ledger,"--title","Copper Gate retained disposition","--scope","Historical task disposition and bounded next step","--body",form).returncode == 0
    assert native("writer-validate","validate",ledger,"--strict").returncode == 0
    write("exported-pins.json",{"files":statuses(ledger),"source_id":c["source_id"],"source_revision":c["hash"],
        "original_result_file":"recorded-original-answer.stdout","original_result_sha256":digest(root/"recorded-original-answer.stdout"),
        "disposition":plan["historical_disposition"],"next_step":plan["next_step"],"writer_pid":os.getpid()})
elif stage in ("recover","stale"):
    pins = json.loads((root/"exported-pins.json").read_text())
    assert pins["writer_pid"] != os.getpid()
    original_hash = digest(root / pins["original_result_file"])
    assert original_hash == pins["original_result_sha256"]
    current = ledger
    if stage == "stale":
        current = root / "stale-copy"
        shutil.copytree(ledger,current)
        source = current / "doc-0001.html"
        raw = source.read_bytes()
        assert raw.count(b"06:47") == 1
        source.write_bytes(raw.replace(b"06:47",b"08:11"))
    validation = native(stage+"-validate","validate",current,"--strict")
    result = native(stage+"-show-retained-disposition","show",current,"DOC-0002")
    source = native(stage+"-show-source","show",current,pins["source_id"])
    assert result.returncode == source.returncode == 0
    text = result.stdout.decode()
    for expected in ("Disposition: " + pins["disposition"], pins["source_revision"], "Next step: "+pins["next_step"]):
        assert expected in text, expected
    report = {"history":pins["disposition"],"retained_original_result":original_hash,
        "current_status":"VERIFIED","next_step":pins["next_step"],"worker_pid":os.getpid(),
        "validated_exit":validation.returncode,"current_files":statuses(current),"original_pins_unchanged":statuses(ledger)==pins["files"]}
    assert report["original_pins_unchanged"]
    if stage == "recover":
        assert validation.returncode == 0 and report["current_files"] == pins["files"]
        assert plan["expected_quote"] in source.stdout.decode()
        write("recovered.json",report)
    else:
        assert validation.returncode == 1 and (b"hash" in validation.stdout.lower() or b"C2" in validation.stdout)
        assert report["current_files"]["doc-0001.html"] != pins["files"]["doc-0001.html"]
        assert report["current_files"]["doc-0002.html"] == pins["files"]["doc-0002.html"]
        report.update(current_status="UNVERIFIED",next_step="Stop pending reconciliation of the mismatched source. Preserve the historical result.")
        write("stale-result.json",report)
else:
    raise ValueError(stage)
