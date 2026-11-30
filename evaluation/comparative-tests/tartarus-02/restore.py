"""Restore the frozen public synthetic checkpoint on a verified replacement runner."""

from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from turn_gate import TurnGate, digest, encode

BUNDLE = Path(__file__).resolve().parent


def file_hash(path):
    return sha256(path.read_bytes()).hexdigest()


def checked_bytes(path, expected):
    payload = path.read_bytes()
    if sha256(payload).hexdigest() != expected:
        raise ValueError("checkpoint_digest_mismatch")
    return payload


def rejects(path, expected):
    try:
        checked_bytes(path, expected)
    except ValueError as failure:
        return str(failure) == "checkpoint_digest_mismatch"
    return False


def boot_pin(nonce):
    boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    return sha256(f"{nonce}:{boot}".encode()).hexdigest()


def invoke(db, manifest_pin, actor, request, *, scoring=False):
    plan = {"score": request} if scoring else {"requests": [request]}
    action = subprocess.run(
        [sys.executable, str(BUNDLE / "role_process.py"), "broker",
         str(db), manifest_pin, actor, ""],
        input=encode(plan), capture_output=True, check=False, timeout=30,
    )
    if action.returncode:
        raise RuntimeError(f"broker failed ({action.returncode}): {action.stderr.decode()}")
    return json.loads(action.stdout)[0]


def change(op, version, request_id, pin):
    return {"op": op, "id": request_id, "version": version, "sha256": pin}


def restore(archive, archive_pin, checkpoint_pin, result):
    trace = []

    def check(name, passed, **details):
        row = {"check": name, "matched": bool(passed), **details}
        trace.append(row)
        result.write_bytes(encode(trace) + b"\n")
        if not passed:
            raise RuntimeError(f"frozen check failed: {name}")

    checkpoint_file = BUNDLE / "checkpoint.json"
    check("public_pins", file_hash(archive) == archive_pin
          and file_hash(checkpoint_file) == checkpoint_pin,
          archive_sha256=archive_pin, checkpoint_sha256=checkpoint_pin)
    checkpoint = json.loads(checkpoint_file.read_bytes())
    for name, pin in checkpoint["files"].items():
        if file_hash(BUNDLE / name) != pin:
            raise RuntimeError(f"checkpoint member changed: {name}")
    fixture = json.loads((BUNDLE / "fixture.json").read_bytes())
    marker = Path(checkpoint["origin"]["marker_path"])
    replacement_boot = boot_pin(checkpoint["origin"]["nonce"])
    environment = {
        "provider": os.environ.get("RUNNER_ENVIRONMENT"),
        "actions": os.environ.get("GITHUB_ACTIONS"),
        "run_id": os.environ.get("GITHUB_RUN_ID"),
        "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "job": os.environ.get("GITHUB_JOB"),
        "head": os.environ.get("GITHUB_SHA"),
        "boot_pin": replacement_boot,
        "origin_marker_absent": not marker.exists(),
    }
    check("different_hosted_environment",
          environment["provider"] == "github-hosted" and environment["actions"] == "true"
          and bool(environment["run_id"]) and bool(environment["head"])
          and replacement_boot != checkpoint["origin"]["boot_pin"] and not marker.exists(),
          environment=environment)
    archive_bytes = checked_bytes(archive, archive_pin)
    image = BUNDLE / "turns.sqlite"
    db_pin = checkpoint["files"][image.name]
    manifest_pin = checkpoint["manifest_sha256"]
    with tempfile.TemporaryDirectory(prefix="tartarus-02-receiver-") as workdir:
        work = Path(workdir)
        mutated_archive = work / "altered.zip"
        mutated_archive.write_bytes(archive_bytes[:8] + bytes([archive_bytes[8] ^ 1]) + archive_bytes[9:])
        check("mutated_archive_denied", rejects(mutated_archive, archive_pin))
        mutated_db = work / "altered.sqlite"
        payload = checked_bytes(image, db_pin)
        mutated_db.write_bytes(payload[:100] + bytes([payload[100] ^ 1]) + payload[101:])
        check("mutated_database_denied_before_open", rejects(mutated_db, db_pin))
        db = work / "restored.sqlite"
        shutil.copyfile(image, db)
        db.chmod(0o600)
        checked_bytes(db, db_pin)
        gate = TurnGate(db, manifest_pin)
        before = gate.audit()
        initial = fixture["expected"]["pre_restore"]
        check("exact_checkpoint_and_next_turn", before == checkpoint["snapshot"]
              and all(before[k] == v for k, v in initial.items()), snapshot=before)
        original = checkpoint["original_request"]
        repeated = invoke(db, manifest_pin, "runner", original)
        check("sealed_return_retry_denied", repeated["code"] == "duplicate_request"
              and gate.audit() == before, response=repeated)
        grade = {"op": "seal_score", "id": "judge-score", "version": before["version"]}
        scored = invoke(db, manifest_pin, "judge-a", grade, scoring=True)
        after_judge = gate.audit()
        expected_score = {"returns_sha256": before["artifact_sha256"]["returns"],
                          "key_sha256": before["artifact_sha256"]["key"],
                          "grades": fixture["expected"]["grades"]}
        expected_judge = fixture["expected"]["after_judge"]
        check("legal_judge_turn_once", scored["code"] == "score_sealed"
              and scored["receipt"]["artifact_sha256"] == digest(expected_score)
              and all(after_judge[k] == v for k, v in expected_judge.items()), response=scored)
        reveal = change("reveal", after_judge["version"], "reveal", manifest_pin)
        released = invoke(db, manifest_pin, "mitchell-operator", reveal)
        bundle = invoke(db, manifest_pin, "watch-a", {"op": "read", "artifact": "release"})
        final = gate.audit()
        check("exact_synthetic_reveal_once", released["code"] == "revealed"
              and bundle["code"] == "read" and bundle["sha256"] == checkpoint["release_sha256"]
              and digest(bundle["value"]) == checkpoint["release_sha256"]
              and all(final[k] == v for k, v in fixture["expected"]["after_reveal"].items()),
              reveal=released, release_sha256=bundle.get("sha256"))
        repeat_grade = invoke(db, manifest_pin, "judge-a", grade, scoring=True)
        repeat_reveal = invoke(db, manifest_pin, "mitchell-operator", reveal)
        check("completed_turn_retries_denied", repeat_grade["code"] == repeat_reveal["code"] == "duplicate_request"
              and gate.audit() == final, judge=repeat_grade, reveal=repeat_reveal)
        check("original_image_and_committed_returns_preserved",
              file_hash(archive) == archive_pin and file_hash(image) == db_pin
              and final["receipts"][:2] == before["receipts"]
              and final["artifact_sha256"]["returns"] == before["artifact_sha256"]["returns"]
              and [item["id"] for item in final["receipts"]] == fixture["expected"]["committed_receipts"],
              snapshot=final)
    print(json.dumps({"matched": len(trace), "checks": trace}, indent=2))


if __name__ == "__main__":
    _, archive, archive_pin, checkpoint_pin, result = sys.argv
    restore(Path(archive), archive_pin, checkpoint_pin, Path(result))
