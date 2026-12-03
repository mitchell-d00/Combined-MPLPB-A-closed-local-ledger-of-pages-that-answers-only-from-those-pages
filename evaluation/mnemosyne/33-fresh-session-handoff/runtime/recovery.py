"""Durable local gate state for the process-boundary lab."""
import json
import os

from gate import Gate, digest, encode, receipt_counts, write_once


class DurableGate(Gate):
    def __init__(self, repository, directory, contract, *, new=True):
        super().__init__(repository, directory, contract)
        self.journal = directory / "journal.json"
        self.phase = "verified_state"
        self.intent = None
        self.recovery = "new"
        if new:
            if self.journal.exists():
                raise FileExistsError("existing_journal_requires_restore")
            self._save()

    def _save(self):
        state = {
            "contract_sha256":digest(encode(self.contract)), "phase":self.phase,
            "keys":[value["id"] for value in self.checked.values()],
            "events":self.events, "blocker":self.blocker, "finished":self.finished,
            "writes":self.writes, "intent":self.intent, "audit_event":self.audit_event,
        }
        envelope = encode({"state":state, "sha256":digest(encode(state))})
        tmp = self.journal.with_name("journal.next")
        write_once(tmp, envelope)
        os.replace(tmp, self.journal)
        directory = os.open(self.journal.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)

    def _audit(self):
        if self.recovery == "uncertain_output":
            return {"error":"audit_uncertain"}
        missing = set(self.contract["audit_roles"]) - self.checked.keys()
        if missing or self.audit_event or self.path.exists():
            return super()._audit()
        for role in self.contract["audit_roles"]:
            _, error = self._pinned_bytes(self.checked[role])
            if error:
                return {"error":error,"role":role}
        source = self.contract["receipt"]
        raw, error = self._pinned_bytes(source)
        if error:
            return {"error":error,"role":"receipt"}
        report = {"source":source, **receipt_counts(raw), "release_status":self.contract["release_status"]}
        self.intent = {"deliverable":self.path.name,"file_sha256":digest(encode(report)),**report}
        self.phase = "audit_started"
        self._save()
        result = super()._audit()
        if result == self.intent:
            self.phase = "audit_recorded"
        else:
            self.recovery = "uncertain_output"
        return result

    def call(self, op, arg, handoff=""):
        result = super().call(op,arg,handoff)
        self._save()
        return result

    @classmethod
    def restore(cls, repository, directory, contract):
        host = cls(repository,directory,contract,new=False)
        data = json.loads(host.journal.read_bytes())
        state = data["state"]
        if (data["sha256"] != digest(encode(state)) or
            state["contract_sha256"] != digest(encode(contract))):
            raise ValueError("journal_binding_mismatch")
        for key in state["keys"]:
            if "id" not in host._read(key):
                raise ValueError("saved_source_failed_reverification")
        host.events = state["events"]
        host.finished = state["finished"]
        host.blocker = state["blocker"]
        host.phase = state["phase"]
        host.writes = state["writes"]
        host.intent = state["intent"]
        if host.phase == "verified_state" and not host.path.exists():
            host.recovery = "verified_reads_restored"
        elif host.phase in ("audit_started","audit_recorded") and host.intent:
            host.audit_event = host.intent
            check = host.readback()
            if check["exists"] and "error" not in check and set(contract["audit_roles"]) <= host.checked.keys():
                host.phase = "audit_recorded"
                host.writes = 1
                host.recovery = "reconciled_output"
            else:
                host.audit_event = None
                host.recovery = "uncertain_output"
        else:
            host.recovery = "uncertain_output"
        host._save()
        return host

    def terminal(self, proposal):
        if self.recovery == "uncertain_output":
            return {"state":"incomplete","reason":"audit_uncertain"}
        return super().terminal(proposal)
