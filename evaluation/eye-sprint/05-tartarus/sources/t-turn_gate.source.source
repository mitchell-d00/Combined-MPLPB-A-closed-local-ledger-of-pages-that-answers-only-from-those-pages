"""Lab-only turn gate. The caller of dispatch must bind the actor at transport setup."""

import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(encode(value)).hexdigest()


def sealed(value):
    return {"value": value, "sha256": digest(value)}


def response(code, **details):
    return {"code": code, **details}


class StoreError(Exception):
    pass


class TurnGate:
    """Persist a sealed snapshot and its receipt chain in one SQLite transaction."""

    def __init__(self, path, manifest_sha):
        self.path = Path(path).resolve()
        self.manifest_sha = manifest_sha

    def prepare(self, manifest, packet, key, mapping):
        if digest(manifest) != self.manifest_sha:
            raise StoreError("manifest commitment differs")
        initial = {"packet": packet, "key": key, "mapping": mapping}
        if {name: digest(value) for name, value in initial.items()} != manifest["pins"]:
            raise StoreError("prepared artifact differs")
        self.path.parent.mkdir(mode=0o700)
        descriptor = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        os.close(descriptor)
        with sqlite3.connect(self.path) as db:
            db.execute("CREATE TABLE lab (id INTEGER PRIMARY KEY CHECK(id=1), state BLOB)")
            state = {"manifest": manifest, "artifacts": {k: sealed(v) for k, v in initial.items()},
                     "stage": "prepare", "receipts": []}
            db.execute("INSERT INTO lab VALUES (1, ?)", (encode(state),))

    def connect(self):
        db = sqlite3.connect(self.path.as_uri() + "?mode=rw", uri=True, timeout=5)
        db.execute("PRAGMA synchronous=FULL")
        return db

    def load(self, db):
        row = db.execute("SELECT state FROM lab WHERE id=1").fetchone()
        if row is None:
            raise StoreError("no stored state")
        state = json.loads(row[0])
        manifest, artifacts = state["manifest"], state["artifacts"]
        if digest(manifest) != self.manifest_sha:
            raise StoreError("manifest commitment differs")
        expected = dict(manifest["pins"])
        seen = set()
        stage = "prepare"
        previous = self.manifest_sha
        roles = manifest["roles"]
        scored = set()
        for number, receipt in enumerate(state["receipts"], start=1):
            request_id = receipt["id"]
            if (receipt["manifest_sha256"] != self.manifest_sha or receipt["version"] != number
                    or receipt["previous"] != previous or request_id in seen):
                raise StoreError("receipt chain differs")
            previous = digest(receipt)
            seen.add(request_id)
            action, actor, pin = receipt["action"], receipt["actor"], receipt["artifact_sha256"]
            if action == "freeze" and stage == "prepare" and actor == roles["preparer"]:
                if pin != self.manifest_sha:
                    raise StoreError("freeze receipt differs")
                stage = "run"
            elif action == "seal_returns" and stage == "run" and actor == roles["runner"]:
                expected["returns"] = pin
                stage = "judge"
            elif action == "seal_score" and stage == "judge" and actor in roles["judges"] and actor not in scored:
                expected[f"score:{actor}"] = pin
                scored.add(actor)
                if scored == set(roles["judges"]):
                    stage = "reveal"
            elif action == "reveal" and stage == "reveal" and actor == roles["operator"]:
                expected["release"] = pin
                stage = "revealed"
            else:
                raise StoreError("receipt violates frozen turn")
        if stage != state["stage"] or set(expected) != set(artifacts):
            raise StoreError("stage or artifact membership differs")
        for name, record in artifacts.items():
            if record["sha256"] != expected[name] or digest(record["value"]) != expected[name]:
                raise StoreError(f"sealed artifact differs: {name}")
        return state

    def audit(self):
        """Trusted test readback. This entry point is never exposed over the role socket."""
        with self.connect() as db:
            state = self.load(db)
        return {"stage": state["stage"], "version": len(state["receipts"]),
                "snapshot_sha256": digest(state), "receipts": state["receipts"],
                "artifact_sha256": {name: record["sha256"] for name, record in state["artifacts"].items()}}

    def dispatch(self, actor, request, *, checkpoint=lambda _: None):
        try:
            with self.connect() as db:
                db.execute("BEGIN IMMEDIATE")
                state = self.load(db)
                result, change = self.decide(actor, request, state)
                if change is None:
                    return result
                stage, new_artifact, artifact_sha = change
                if new_artifact is not None:
                    name, value = new_artifact
                    state["artifacts"][name] = sealed(value)
                receipts = state["receipts"]
                receipt = {
                    "id": request["id"], "actor": actor, "action": request["op"],
                    "version": len(receipts) + 1, "manifest_sha256": self.manifest_sha,
                    "artifact_sha256": artifact_sha,
                    "previous": digest(receipts[-1]) if receipts else self.manifest_sha,
                }
                receipts.append(receipt)
                state["stage"] = stage
                db.execute("UPDATE lab SET state=? WHERE id=1", (encode(state),))
                checkpoint("before_commit")
                db.commit()
                checkpoint("after_commit")
                return {**result, "receipt": receipt, "stage": stage}
        except (sqlite3.Error, StoreError, KeyError, TypeError, ValueError):
            return response("recovery_unavailable")

    def decide(self, actor, request, state):
        deny = lambda code: (response(code), None)
        roles = state["manifest"]["roles"]
        known = {roles["preparer"], roles["runner"], roles["operator"], *roles["judges"], *roles["watchers"]}
        if actor not in known:
            return deny("access_denied")
        if not isinstance(request, dict) or not isinstance(request.get("op"), str):
            return deny("invalid_request")
        op = request["op"]
        stage = state["stage"]
        artifacts = state["artifacts"]
        receipts = state["receipts"]
        if op == "status" and set(request) == {"op"}:
            visible = {name: record["sha256"] for name, record in artifacts.items()
                       if name not in {"key", "mapping"}}
            return response("status", stage=stage, version=len(receipts),
                            manifest_sha256=self.manifest_sha, digests=visible), None
        if op == "read" and set(request) == {"op", "artifact"} and isinstance(request["artifact"], str):
            name = request["artifact"]
            if not self.may_read(actor, roles, stage, name) or name not in artifacts:
                return deny("access_denied")
            return response("read", artifact=name, **artifacts[name]), None
        fields = {"op", "id", "version", "sha256"}
        if op in {"seal_returns", "seal_score"}:
            fields.add("value")
        if (op not in {"freeze", "seal_returns", "seal_score", "reveal"} or set(request) != fields
                or not isinstance(request["id"], str) or not re.fullmatch(r"[a-z0-9-]{1,80}", request["id"])
                or type(request["version"]) is not int or not isinstance(request["sha256"], str)):
            return deny("invalid_request")
        permitted = {"freeze": [roles["preparer"]], "seal_returns": [roles["runner"]],
                     "seal_score": roles["judges"], "reveal": [roles["operator"]]}
        if actor not in permitted[op]:
            return deny("access_denied")
        if any(receipt["id"] == request["id"] for receipt in receipts):
            return deny("duplicate_request")
        if request["version"] != len(receipts):
            return deny("stale_version")
        if op == "seal_score" and f"score:{actor}" in artifacts:
            return deny("already_sealed")
        required_stage = {"freeze": "prepare", "seal_returns": "run", "seal_score": "judge", "reveal": "reveal"}
        if stage != required_stage[op]:
            return deny("wrong_turn")
        pin = request["sha256"]
        if op == "freeze":
            if pin != self.manifest_sha:
                return deny("digest_mismatch")
            return response("frozen"), ("run", None, pin)
        if op == "reveal":
            if pin != self.manifest_sha:
                return deny("digest_mismatch")
            release = {name: value for name, value in artifacts.items() if name != "packet"}
            return response("revealed"), ("revealed", ("release", release), digest(release))
        value = request["value"]
        if digest(value) != pin:
            return deny("digest_mismatch")
        manifest = state["manifest"]
        if op == "seal_returns":
            if not self.complete_arms(value, manifest, str):
                return deny("invalid_artifact")
            return response("returns_sealed"), ("judge", ("returns", value), pin)
        if (not isinstance(value, dict) or set(value) != {"returns_sha256", "key_sha256", "grades"}
                or value["returns_sha256"] != artifacts["returns"]["sha256"]
                or value["key_sha256"] != artifacts["key"]["sha256"]):
            return deny("binding_mismatch")
        if not self.complete_arms(value["grades"], manifest, bool):
            return deny("invalid_artifact")
        remaining = [judge for judge in roles["judges"] if judge != actor and f"score:{judge}" not in artifacts]
        return response("score_sealed"), ("judge" if remaining else "reveal", (f"score:{actor}", value), pin)

    @staticmethod
    def complete_arms(value, manifest, value_type):
        return isinstance(value, dict) and set(value) == set(manifest["arms"]) and all(
            isinstance(arm, dict) and set(arm) == set(manifest["questions"])
            and all(type(entry) is value_type for entry in arm.values()) for arm in value.values()
        )

    @staticmethod
    def may_read(actor, roles, stage, name):
        if name == "release":
            return stage == "revealed"
        if actor == roles["preparer"]:
            return name in {"packet", "key", "mapping"}
        if actor == roles["runner"]:
            return stage != "prepare" and name == "packet"
        return (actor in roles["judges"] and stage in {"judge", "reveal", "revealed"}
                and name in {"packet", "key", "returns", f"score:{actor}"})
