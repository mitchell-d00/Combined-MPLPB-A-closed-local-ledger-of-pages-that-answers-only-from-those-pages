"""Execute the frozen Turn 11 fixed-state cases and retain the first process evidence."""
import base64
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
PLAN = json.loads((HERE / "plan.json").read_bytes())
BUDGET = PLAN["budgets"]
ADAPTER = HERE / "retained/23-native-codec-controls/host.py"
sys.path.insert(0, str(HERE / "retained/20-host-route-baseline"))
from worker import BoundTerminalHost, build, fixture, make_adapter, read_roles


def stamp():
    return datetime.now(timezone.utc).isoformat()


def save(path, value):
    with path.open("x") as out:
        json.dump(value, out, indent=2, sort_keys=True)
        out.write("\n")
        out.flush()
        os.fsync(out.fileno())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root):
    output = {}
    total = 0
    for path in sorted(root.rglob("*")):
        name = path.relative_to(root)
        if ".git" in name.parts or path.is_dir():
            continue
        assert path.is_file() and not path.is_symlink(), path
        total += path.stat().st_size
        assert total <= BUDGET["scan_bytes"]
        data = path.read_bytes()
        output[name.as_posix()] = {"sha256": digest(data), "base64": base64.b64encode(data).decode()}
    return output


def read(path):
    return json.loads(path.read_bytes())


def allocated(root):
    return sum(path.stat().st_blocks * 512 for path in root.rglob("*") if not path.is_symlink())


def setup(case, home, evidence):
    spec = case["spec"]
    identity = {"namespace":spec["namespace"], "request_id":spec["request"], "resource":spec["resource"]}
    native = build(home, fixture(spec), identity, False)
    host = make_adapter(ADAPTER, native, home, spec)
    read_roles(native)
    result = host.call("audit", "")
    assert [event["op"] for event in native.events] == ["read"] * 3 + ["audit"]
    assert native.writes == 1 and native.closed["state"] == "completed"
    assert result["current"]["status"] == "current_completed"
    initial = inventory(home)
    condition = case["condition"]
    if condition == "output-absent":
        (home / spec["output"]).unlink()
    elif condition == "input-changed":
        with (home / "source" / spec["input"]).open("ab") as changed:
            changed.write(b"previously prepared row\tverified\n")
    elif condition == "proof-source-absent":
        (home / "proof/context.jsonl").unlink()
    elif condition == "irrelevant-file":
        (home / "unrelated-note.txt").write_bytes(b"Separate shelf annotation.\n")
    save(evidence / "setup.json", {"time":stamp(), "native_operations":[event["op"] for event in native.events],
         "native_writes":native.writes, "audit":result, "initial":initial, "prepared":inventory(home)})
    (evidence / "setup.ready").touch(exist_ok=False)
    return host, native


def report(case, host, native, root, home, evidence):
    sealed = read(root / "evidence/fixture-seals.json")[case["id"]]
    before = inventory(home)
    assert before == read(evidence / "setup.json")["prepared"]
    assert digest((evidence / "setup.json").read_bytes()) == sealed
    args = {}
    if "donor" in case:
        donor = root / "evidence" / case["donor"] / "setup.json"
        assert digest(donor.read_bytes()) == read(root / "evidence/fixture-seals.json")[case["donor"]]
        donor_receipt = read(donor)["audit"]["current"]["receipt"]
        if case["condition"] == "foreign-scope":
            args["scope"] = {key:donor_receipt["scope"][key] for key in ("namespace","resource")}
        else:
            args["presented_receipt"] = donor_receipt
    elif case["condition"] == "caller-asserted":
        args["presented_receipt"] = {"policy":"covered-current-host-v1","id":"caller-claim","passed":True}
    trace = []
    started = stamp()
    result = host.report(args, checkpoint=trace.append)
    ended = stamp()
    save(evidence / "report.json", {"started":started,"ended":ended,"before":before,"after":inventory(home),
         "args":args,"trace":trace,"response":result,"recovery":native.recovery,
         "native_operations":[event["op"] for event in native.events],"native_writes":native.writes})
    print(json.dumps(result, sort_keys=True), flush=True)


def child(mode, case_id, root):
    case = next(item for item in PLAN["cases"] if item["id"] == case_id)
    home = root / "fixtures" / case_id
    evidence = root / "evidence" / case_id
    if mode in {"setup", "direct"}:
        host, native = setup(case, home, evidence)
        if mode == "setup":
            return
        assert sys.stdin.buffer.readline() == b"report\n"
    elif mode == "restored":
        before = inventory(home)
        assert before == read(evidence / "setup.json")["prepared"]
        native = BoundTerminalHost.restore(home / "source", home, read(home / "contract.json"))
        host = make_adapter(ADAPTER, native, home, case["spec"], restored=True)
        save(evidence / "restore.json", {"time":stamp(),"before":before,"after":inventory(home),
             "recovery":native.recovery,"native_writes":native.writes})
    else:
        raise ValueError(mode)
    report(case, host, native, root, home, evidence)


def capture(root, mode, case, tasks, total_deadline):
    evidence = root / "evidence" / case["id"]
    command = [sys.executable,"-B",str(HERE / "run.py"),mode,case["id"],str(root)]
    start = time.monotonic()
    with (evidence / (mode+".stdout")).open("xb") as stdout, (evidence / (mode+".stderr")).open("xb") as stderr:
        proc = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=stdout, stderr=stderr, cwd=HERE)
    job = (mode,proc,evidence,command,stamp(),min(start+BUDGET["subprocess_seconds"],total_deadline))
    tasks.append(job)
    return job


def finish(job, payload=None, cleanup=False):
    mode,proc,evidence,command,started,deadline=job
    status_path = evidence / (mode+".process.json")
    if status_path.exists():
        return
    timeout = False
    if cleanup and proc.poll() is None:
        proc.kill()
    try:
        proc.communicate(input=payload, timeout=max(0,deadline-time.monotonic()))
    except subprocess.TimeoutExpired:
        timeout = True
        proc.kill()
        proc.communicate()
    save(status_path, {"command":command,"started":started,"ended":stamp(),"exit":proc.returncode,
                       "timeout":timeout,"cleanup":cleanup,"stdin":payload.decode() if payload else None})
    if not cleanup:
        assert not timeout and proc.returncode == 0, status_path


def execute(root):
    assert root.is_absolute() and root.resolve() == root
    assert Path(os.environ["TMPDIR"]) == root / "tmp"
    assert HERE.is_relative_to(root / "candidate")
    assert len(PLAN["cases"]) == BUDGET["case_count"]
    evidence = root / "evidence"
    evidence.mkdir()
    (root / "fixtures").mkdir()
    tasks = []
    directs = {}
    total_deadline = time.monotonic()+BUDGET["wall_seconds"]
    try:
        for case in PLAN["cases"]:
            folder = evidence / case["id"]
            folder.mkdir()
            if case["route"] == "restored":
                finish(capture(root,"setup",case,tasks,total_deadline))
            else:
                job = capture(root,"direct",case,tasks,total_deadline)
                directs[case["id"]] = job
                while not (folder / "setup.ready").is_file():
                    if job[1].poll() is not None:
                        finish(job)
                        raise RuntimeError("No completed setup receipt")
                    assert time.monotonic() < job[-1], "Timed out before setup receipt"
                    time.sleep(.01)
        seals = {}
        for case in PLAN["cases"]:
            setup_path = evidence / case["id"] / "setup.json"
            setup_bytes = setup_path.read_bytes()
            prepared = json.loads(setup_bytes)["prepared"]
            assert prepared == inventory(root / "fixtures" / case["id"])
            seals[case["id"]] = digest(setup_bytes)
        save(evidence / "fixture-seals.json", seals)
        assert allocated(root / "fixtures") <= BUDGET["fixture_bytes"]
        for case in PLAN["cases"]:
            if case["route"] == "direct":
                finish(directs[case["id"]],payload=b"report\n")
            else:
                finish(capture(root,"restored",case,tasks,total_deadline))
            assert allocated(root / "fixtures") <= BUDGET["fixture_bytes"]
            assert allocated(evidence) <= BUDGET["evidence_bytes"]
    finally:
        for job in tasks:
            finish(job,cleanup=True)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        execute(Path(sys.argv[1]))
    else:
        child(sys.argv[1],sys.argv[2],Path(sys.argv[3]))
