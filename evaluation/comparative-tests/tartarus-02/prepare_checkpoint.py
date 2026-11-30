"""Prepare and seal a public dummy checkpoint using the pinned Tartarus-01 gate."""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import secrets
import sys
from zipfile import ZIP_DEFLATED, ZipFile

from restore import BUNDLE, boot_pin, change, file_hash, invoke
from turn_gate import TurnGate, digest, sealed

GATE_REVISION = "be0d47e184b6574daf8ffb9353671bcdef7659f8"
START_REVISION = "5883f4434db290ff7833a371efd4ff70513427cf"


def write(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def main(output):
    output.mkdir(mode=0o700)
    fixture = json.loads((BUNDLE / "fixture.json").read_bytes())
    pins = {name: digest(fixture[name]) for name in ("packet", "key", "mapping")}
    manifest = {
        "run_id": fixture["run_id"], "base_revision": START_REVISION,
        "roles": fixture["roles"], "pins": pins,
        "questions": [row["id"] for row in fixture["packet"]["questions"]],
        "arms": sorted(fixture["neutral_returns"]),
    }
    pin = digest(manifest)
    db = output / "original-store" / "turns.sqlite"
    gate = TurnGate(db, pin)
    gate.prepare(manifest, fixture["packet"], fixture["key"], fixture["mapping"])
    original = {**change("seal_returns", 1, "first-returns", digest(fixture["neutral_returns"])),
                "value": fixture["neutral_returns"]}
    replies = [invoke(db, pin, "preparer", change("freeze", 0, "freeze", pin)),
               invoke(db, pin, "runner", original)]
    snapshot = gate.audit()
    write(output / "origin-first.json", {"responses": replies, "snapshot": snapshot})
    if ([reply["code"] for reply in replies] != ["frozen", "returns_sealed"]
            or any(snapshot[k] != v for k, v in fixture["expected"]["pre_restore"].items())):
        raise RuntimeError("origin did not stop at the exact sealed turn")
    nonce = secrets.token_hex(16)
    marker = output / f"origin-marker-{nonce}"
    marker.write_text("Public dummy origin existence canary.\n")
    score = {"returns_sha256": snapshot["artifact_sha256"]["returns"], "key_sha256": pins["key"],
             "grades": fixture["expected"]["grades"]}
    release = {"key": sealed(fixture["key"]), "returns": sealed(fixture["neutral_returns"]),
               "mapping": sealed(fixture["mapping"]), "score:judge-a": sealed(score)}
    files = {p.name: p for p in (db, *(BUNDLE / name for name in
             ("turn_gate.py", "role_process.py", "restore.py", "fixture.json")))}
    checkpoint = {
        "source_base": START_REVISION, "gate_revision": GATE_REVISION,
        "sealed_at": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "manifest": manifest, "manifest_sha256": pin, "snapshot": snapshot,
        "original_request": original, "release_sha256": digest(release),
        "origin": {"provider": "Codex Cloud", "marker_path": str(marker),
                   "nonce": nonce, "boot_pin": boot_pin(nonce)},
        "files": {name: file_hash(path) for name, path in files.items()},
    }
    checkpoint_file = output / "checkpoint.json"
    write(checkpoint_file, checkpoint)
    archive = output / "sealed-checkpoint.zip"
    with ZipFile(archive, "x", compression=ZIP_DEFLATED) as package:
        for name, path in files.items():
            package.write(path, name)
        package.write(checkpoint_file, checkpoint_file.name)
    with ZipFile(archive) as package:
        if any(file_hash(path) != sha256(package.read(name)).hexdigest()
               for name, path in (*files.items(), (checkpoint_file.name, checkpoint_file))):
            raise RuntimeError("sealed ZIP readback differs")
    receipt = {"archive_sha256": file_hash(archive), "checkpoint_sha256": file_hash(checkpoint_file),
               "original_database_sha256": file_hash(db), "manifest_sha256": pin,
               "snapshot_sha256": snapshot["snapshot_sha256"]}
    write(output / "origin-seal.json", receipt)
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
