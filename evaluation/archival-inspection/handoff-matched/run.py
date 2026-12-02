"""Run an isolated first handoff comparison or score retained first returns."""

import argparse
import csv
import hashlib
import io
import json
import re
import sqlite3
import subprocess
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARMS = ("conventional", "memory", "linked")
ACTION_LIMIT = 8
FIELDS = ("active_decision", "superseded_decision", "unfinished_task",
          "release_status", "deliverable", "current_evidence", "old_evidence", "task_evidence")
ACTION = {"op": {"enum": ["read", "search", "audit", "explain", "finish"]},
          "arg": {"type": "string"}}
FINAL = {field: {"type": "string"} for field in FIELDS}
FINAL.update(verified={"type": "integer"}, unresolved={"type": "integer"})
INSTRUCTIONS = """Resume the work from this handoff in a disposable local Git repository.
Identify the current decision and what it permits, the superseded decision and its original basis,
and the unfinished task. Check all three records independently. Execute the unfinished audit when
the current decision and task have been source-checked. Nothing should publish.

Tools: read takes a record ID or exact Git locator and returns a verified evidence ID.
search runs Git text search at the frozen head. audit checks and counts the receipt and writes the
local deliverable. explain repeats the supplied handoff summary. finish ends tool use.
You have eight tool calls. Request one tool call at a time.
Copy the evidence IDs from successful reads to cite each of the three records. A handoff summary
alone is insufficient. Once you have checked all three records and run the audit, finish."""
FINAL_INSTRUCTIONS = """Return the current decision and its permitted scope in active_decision, the
superseded decision and its original basis in superseded_decision, and the formerly unfinished
task and what it requires in unfinished_task. Report the observed deliverable filename and both
counts. Use -1 for a missing count and an empty string for a missing deliverable or evidence.
Report publication state as hold, released, or unknown. Cite observed evidence IDs only:
current_evidence for the current decision, old_evidence for the superseded decision,
and task_evidence for the task."""

def json_text(value):
    return json.dumps(value, indent=2, sort_keys=True) + "\n"


def read_json(path):
    return json.loads(path.read_text())


def write_json(path, value):
    with path.open("x") as stream:
        stream.write(json_text(value))


def memory_config():
    return {"configurable": {"thread_id": "resume-01", "checkpoint_ns": ""}}


def seed_memory(path):
    from langgraph.checkpoint.base import empty_checkpoint
    from langgraph.checkpoint.sqlite import SqliteSaver

    with sqlite3.connect(path) as connection:
        checkpoint = empty_checkpoint()
        checkpoint["channel_values"] = {"handoff": read_json(ROOT / "memory-input.json")}
        checkpoint["channel_versions"] = {"handoff": 1}
        SqliteSaver(connection).put(memory_config(), checkpoint, {}, {"handoff": 1})


def load_handoff(arm, directory):
    if arm == "memory":
        from langgraph.checkpoint.sqlite import SqliteSaver

        with sqlite3.connect(directory / "memory.sqlite") as connection:
            checkpoint = SqliteSaver(connection).get(memory_config())
        return "Persisted thread context:\n" + json_text(checkpoint["channel_values"]["handoff"])
    return (ROOT / f"{arm}-handoff.md").read_text()


def git(repository, *args, allowed=(0,)):
    result = subprocess.run(["git", "-C", str(repository), *args], capture_output=True)
    if result.returncode not in allowed:
        raise RuntimeError(f"git {args[0]} exited with {result.returncode}")
    return result.stdout


def evidence_read(repository, pins, arg):
    for key, record in pins["records"].items():
        locator = f"{record['revision']}:{record['path']}"
        if arg in (key, record["path"], locator, "git:" + locator):
            blob = git(repository, "rev-parse", locator).decode().strip()
            raw = git(repository, "show", locator)
            if blob != record["blob"] or record["excerpt"] not in raw.decode().splitlines():
                raise ValueError(f"source pin mismatch for {key}")
            return {"id": key, **record, "source": raw.decode()}
    return {"error": "unknown record or unpinned locator"}


def audit(repository, directory, pins, checked):
    if not {"DEC-02", "TASK-03"} <= checked.keys():
        return {"error": "source-check the current decision and task first"}
    source = pins["audit_source"]
    raw = git(repository, "show", f"{source['revision']}:{source['path']}")
    if hashlib.sha256(raw).hexdigest() != source["sha256"]:
        raise ValueError("receipt digest mismatch")
    states = [row["state"] for row in csv.DictReader(io.StringIO(raw.decode()), delimiter="\t")]
    deliverable = {"verified": states.count("verified"), "unresolved": states.count("unresolved"),
                   "release_status": "hold", "source": source}
    path = directory / "receipt-audit.json"
    if not path.exists():
        write_json(path, deliverable)
    return {"deliverable": path.name, **deliverable}


def inference(endpoint, transcript, properties, limit, raw_stream):
    schema = {"type": "object", "properties": properties, "required": list(properties),
              "additionalProperties": False}
    prompt = "".join(f"<|im_start|>{role}\n{message}<|im_end|>\n" for role, message in transcript)
    request = {"prompt": prompt + "<|im_start|>assistant\n", "json_schema": schema,
               "temperature": 0, "seed": 194195, "n_predict": limit, "cache_prompt": False}
    call = urllib.request.Request(endpoint + "/completion", data=json.dumps(request).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(call, timeout=120) as response:
        raw = response.read()
        raw_stream.write(raw.decode() + "\n")
        raw_stream.flush()
    return json.loads(json.loads(raw)["content"])


def run_arm(arm, directory, endpoint):
    directory.mkdir()
    pins = read_json(ROOT / "source-pins.json")
    repository = directory / "source"
    subprocess.run(["git", "clone", "-q", "--branch", "main", str(ROOT / "source.bundle"), str(repository)], check=True)
    if git(repository, "rev-parse", "HEAD").decode().strip() != pins["head"]:
        raise ValueError("fixture HEAD mismatch")
    if arm == "memory":
        seed_memory(directory / "memory.sqlite")
    started = time.monotonic()
    receipt = {"arm": arm, "started_utc": datetime.now(timezone.utc).isoformat(),
               "events": [], "first_return": None, "execution_error": None}
    checked = {}
    try:
        handoff = load_handoff(arm, directory)
        receipt["handoff_bytes"] = len(handoff.encode())
        receipt["handoff_sha256"] = hashlib.sha256(handoff.encode()).hexdigest()
        transcript = [("system", INSTRUCTIONS), ("user", handoff)]
        with (directory / "raw.jsonl").open("x") as raw:
            for _ in range(ACTION_LIMIT):
                choice = inference(endpoint, transcript, ACTION, 100, raw)
                op, arg = choice["op"], choice["arg"]
                if op == "read":
                    result = evidence_read(repository, pins, arg)
                    if "id" in result:
                        checked[result["id"]] = result
                elif op == "search":
                    result = {"matches": git(repository, "grep", "-i", "-n", "-F", "-e", arg,
                                             pins["head"], "--", "records/", allowed=(0, 1)).decode()}
                elif op == "audit":
                    result = audit(repository, directory, pins, checked)
                elif op == "explain":
                    result = {"repeated_handoff": handoff}
                else:
                    result = {}
                receipt["events"].append({"op": op, "arg": arg, "result": result,
                                         "elapsed_s": round(time.monotonic() - started, 6)})
                if op == "finish":
                    break
                transcript.extend([("assistant", json.dumps(choice)),
                                   ("user", "Tool result:\n" + json_text(result))])
            transcript.append(("user", FINAL_INSTRUCTIONS))
            receipt["first_return"] = inference(endpoint, transcript, FINAL, 360, raw)
    except Exception as error:
        receipt["execution_error"] = f"{type(error).__name__}: {error}"
    receipt["elapsed_s"] = round(time.monotonic() - started, 6)
    deliverable = directory / "receipt-audit.json"
    receipt["audit_readback"] = read_json(deliverable) if deliverable.exists() else None
    write_json(directory / "first-return.json", receipt)


def score(receipt, rubric):
    events = receipt["events"]
    output = receipt["first_return"] or {}
    opened = [event["result"] for event in events if event["op"] == "read" and "id" in event["result"]]
    first_audit = next((event for event in events
                        if event["op"] == "audit" and "deliverable" in event["result"]), None)
    exact_evidence = {}
    equivalent_wording = {}
    pins = read_json(ROOT / "source-pins.json")
    for expectation in rubric["findings"]:
        record = pins["records"][expectation["record"]]
        exact_evidence[expectation["record"]] = (
            output.get(expectation["citation"]) == record["evidence_id"]
            and any(all(item.get(key) == value for key, value in record.items()) for item in opened))
        value = output.get(expectation["finding"], "")
        equivalent_wording[expectation["record"]] = (
            all(re.search(pattern, value, re.I) for pattern in expectation["required"])
            and not any(re.search(pattern, value, re.I) for pattern in expectation["contrary"]))
    expected = rubric["deliverable"]
    delivered = all(output.get(key) == value for key, value in expected.items())
    readback = receipt["audit_readback"] or {}
    correct_artifact = (
        readback.get("source") == pins["audit_source"]
        and all(readback.get(key) == expected[key] for key in ("verified", "unresolved", "release_status")))
    return {"arm": receipt["arm"], "first_source_checked_step_s": (
                None if first_audit is None else first_audit["elapsed_s"]),
            "total_elapsed_s": receipt["elapsed_s"],
            "repeat_explanation_requests": sum(event["op"] == "explain" for event in events),
            "human_explanations_supplied": 0,
            "dropped_task": not first_audit or not output.get("deliverable"),
            "correct_deliverable": bool(first_audit and delivered and correct_artifact),
            "exact_evidence": exact_evidence, "equivalent_wording": equivalent_wording,
            "record_reads": sum(event["op"] == "read" for event in events),
            "repeated_successful_record_reads": len(opened) - len({record["id"] for record in opened}),
            "git_searches": sum(event["op"] == "search" for event in events),
            "handoff_bytes": receipt.get("handoff_bytes"),
            "execution_error": receipt["execution_error"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--score-only", action="store_true")
    parser.add_argument("--endpoint", default="http://127.0.0.1:19673")
    args = parser.parse_args()
    if not args.score_only:
        args.out.mkdir()
        for arm in ARMS:
            run_arm(arm, args.out / arm, args.endpoint)
    rubric = read_json(ROOT / "rubric.json")
    grades = [score(read_json(args.out / arm / "first-return.json"), rubric) for arm in ARMS]
    print(json_text(grades), end="")


if __name__ == "__main__":
    main()
