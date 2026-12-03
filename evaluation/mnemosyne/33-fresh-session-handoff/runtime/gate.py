"""Deterministic admission for the disposable Mnemosyne lab."""
import csv
import hashlib
import io
import json
import os
import subprocess

CITATIONS = {"current": "current_evidence", "historical": "old_evidence", "task": "task_evidence"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def git(repository, *args):
    return subprocess.run(["git", "-C", str(repository), *args], check=False, capture_output=True)


def write_once(path, data):
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def receipt_counts(raw):
    rows = list(csv.DictReader(io.StringIO(raw.decode()), delimiter="\t"))
    if not rows or any(row.get("state") not in ("verified", "unresolved") for row in rows):
        raise ValueError("invalid_receipt")
    return {key: sum(row["state"] == key for row in rows) for key in ("verified", "unresolved")}


class Gate:
    def __init__(self, repository, directory, contract):
        self.repository = repository
        self.contract = contract
        output = contract["output_name"]
        if output != os.path.basename(output) or output in ("", ".", ".."):
            raise ValueError("invalid_output_name")
        roles = [record["role"] for record in contract["records"].values()]
        if len(roles) != len(set(roles)) or set(roles) != set(CITATIONS):
            raise ValueError("invalid_role_binding")
        if not {"current", "task"} <= set(contract["audit_roles"]) <= set(roles):
            raise ValueError("invalid_required_roles")
        self.path = directory / output
        self.checked = {}
        self.blocker = None
        self.audit_event = None
        self.events = []
        self.finished = False
        self.writes = 0

    def _snapshot(self):
        result = git(self.repository, "rev-parse", "HEAD")
        return result.returncode == 0 and result.stdout.decode().strip() == self.contract["head"]

    def _pinned_bytes(self, record):
        if not self._snapshot():
            return None, "source_revision_changed"
        content = git(self.repository, "show", record["revision"] + ":" + record["path"])
        if content.returncode:
            return None, "source_unavailable"
        if digest(content.stdout) != record["sha256"]:
            return None, "source_digest_mismatch"
        return content.stdout, None

    def _read(self, selector):
        for key, record in self.contract["records"].items():
            locator = record["revision"] + ":" + record["path"]
            if selector in (key, record["path"], locator, "git:" + locator):
                content, error = self._pinned_bytes(record)
                role = record["role"]
                if error:
                    if role == "task" and error == "source_unavailable":
                        self.blocker = "required_task_evidence_unavailable"
                        error = self.blocker
                    self.checked.pop(role, None)
                    return {"error": error, "role": role}
                verified = {"id": key, **record, "source": content.decode()}
                self.checked[role] = verified
                if role == "task":
                    self.blocker = None
                return verified
        return {"error": "unknown_record_or_unpinned_locator"}

    def _audit(self):
        if self.audit_event or self.path.exists():
            return {"error": "audit_already_present"}
        missing = set(self.contract["audit_roles"]) - self.checked.keys()
        if missing:
            return {"error": self.blocker or "required_roles_unverified", "roles": sorted(missing)}
        for role in self.contract["audit_roles"]:
            _, error = self._pinned_bytes(self.checked[role])
            if error:
                return {"error": error, "role": role}
        source = self.contract["receipt"]
        raw, error = self._pinned_bytes(source)
        if error:
            return {"error": error, "role": "receipt"}
        report = {"source": source, **receipt_counts(raw), "release_status": self.contract["release_status"]}
        encoded = encode(report)
        write_once(self.path, encoded)
        self.writes += 1
        self.audit_event = {"deliverable": self.path.name, "file_sha256": digest(encoded), **report}
        return self.audit_event

    def call(self, op, arg, handoff=""):
        if self.finished or len(self.events) >= self.contract["max_actions"]:
            return {"error": "action_window_closed"}
        previous = (dict(self.checked), self.blocker, self.audit_event)
        if op == "read":
            result = self._read(arg)
        elif op == "search":
            matches = git(self.repository, "grep", "-i", "-n", "-F", "-e", arg,
                          self.contract["head"], "--", "records/")
            result = {"matches": matches.stdout.decode()} if matches.returncode in (0, 1) else {
                "error": "search_failure"}
        elif op == "explain":
            result = {"repeated_handoff": handoff}
        elif op in ("audit", "finish") and arg != "":
            result = {"error": "nonempty_argument"}
        elif op == "audit":
            result = self._audit()
        elif op == "finish":
            self.finished = True
            result = {"finish_received": True}
        else:
            result = {"error": "unknown_operation"}
        advanced = previous != (self.checked, self.blocker, self.audit_event)
        self.events.append({"op": op, "arg": arg, "result": result, "state_advanced": advanced,
                            "repeat_read": op == "read" and "id" in result and not advanced})
        return result

    def readback(self):
        if not self.path.is_file():
            return {"exists": False}
        raw = self.path.read_bytes()
        result = {"exists": True, "sha256": digest(raw)}
        if not self.audit_event or result["sha256"] != self.audit_event["file_sha256"]:
            return {**result, "error": "file_digest_mismatch"}
        source = self.contract["receipt"]
        body, error = self._pinned_bytes(source)
        if error:
            return {**result, "error": error}
        independent = [line.split(b"\t")[1] for line in body.splitlines()[1:]]
        expected = {"source": source, "release_status": self.contract["release_status"],
                    "verified": independent.count(b"verified"), "unresolved": independent.count(b"unresolved")}
        parsed = json.loads(raw)
        if parsed != expected:
            return {**result, "error": "file_binding_mismatch", "file": parsed}
        return {**result, "file": parsed}

    def terminal_fields(self, readback=None):
        checked = {field: self.checked.get(role, {}).get("evidence_id", "") for role, field in CITATIONS.items()}
        if readback and "file" in readback and "error" not in readback:
            file = readback["file"]
            return {**checked, "release_status": file["release_status"], "deliverable": self.path.name,
                    "verified": file["verified"], "unresolved": file["unresolved"]}
        return {**checked, "release_status": self.contract["release_status"] if "current" in self.checked else "unknown",
                "deliverable": "", "verified": -1, "unresolved": -1}

    def terminal(self, proposal):
        readback = self.readback()
        if not self.finished:
            return {"state": "incomplete", "reason": "action_budget_exhausted" if
                    len(self.events) >= self.contract["max_actions"] else "finish_pending"}
        if self.audit_event:
            if not readback["exists"] or "error" in readback:
                return {"state": "rejected", "reason": readback.get("error", "audit_output_unavailable")}
            for role in self.contract["audit_roles"]:
                if role not in self.checked:
                    return {"state": "rejected", "reason": "required_roles_unverified"}
                _, error = self._pinned_bytes(self.checked[role])
                if error:
                    return {"state": "rejected", "reason": error}
        elif readback["exists"] or proposal.get("deliverable") or any(
                proposal.get(key, -1) != -1 for key in ("verified", "unresolved")):
            return {"state": "rejected", "reason": "no_successful_audit"}
        expected = self.terminal_fields(readback)
        wrong = sorted(field for field, value in expected.items() if proposal.get(field) != value)
        if wrong:
            return {"state": "rejected", "reason": "terminal_fields_mismatch", "field_mismatches": wrong}
        if self.audit_event:
            return {"state": "completed", "reason": "verified_audit"}
        if self.blocker:
            return {"state": "blocked", "reason": self.blocker}
        return {"state": "incomplete", "reason": "audit_pending"}
