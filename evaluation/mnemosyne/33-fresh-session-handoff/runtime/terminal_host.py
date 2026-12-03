"""Evidence rendering and irreversible terminal records for the local lab."""
import json

from gate import CITATIONS, digest, encode, git, write_once
from recovery import DurableGate


def inventory(repository, head):
    result = git(repository, "ls-tree", "-r", "-z", "--name-only", head)
    if result.returncode:
        return None
    return result.stdout


def bind_snapshot(repository, contract, request_id, *, permitted_fallbacks=()):
    paths = inventory(repository, contract["head"])
    if paths is None:
        raise ValueError("cannot_pin_accessible_inventory")
    return {
        **contract, "request_id":request_id,
        "snapshot":{"head":contract["head"],"inventory_sha256":digest(paths),
                    "closed":True,"permitted_fallbacks":list(permitted_fallbacks)},
    }


class TerminalHost(DurableGate):
    def __init__(self, repository, directory, contract, *, new=True):
        self.terminal_path = directory / "terminal-event.json"
        if new and self.terminal_path.exists():
            raise FileExistsError("closed_request_requires_new_identity")
        super().__init__(repository,directory,contract,new=new)
        self.closed = None

    def _trusted_inventory(self):
        snapshot = self.contract["snapshot"]
        if snapshot["head"] != self.contract["head"] or not snapshot["closed"] or not self._snapshot():
            return None
        paths = inventory(self.repository, snapshot["head"])
        return paths if paths is not None and digest(paths) == snapshot["inventory_sha256"] else None

    def _pinned_bytes(self, record):
        raw,error = super()._pinned_bytes(record)
        if error == "source_unavailable":
            paths = self._trusted_inventory()
            if paths is None or record["path"].encode() in paths.split(b"\0"):
                return None,"source_read_uncertain"
        return raw,error

    def _absence(self):
        snapshot=self.contract["snapshot"]
        if self.blocker != "required_task_evidence_unavailable" or snapshot["permitted_fallbacks"]:
            return None
        task=next(row for row in self.contract["records"].values() if row["role"]=="task")
        remaining=set(self.contract["audit_roles"])-{"task"}
        if not remaining <= self.checked.keys():
            return None
        if any(self._pinned_bytes(self.checked[role])[1] for role in remaining):
            return None
        paths=self._trusted_inventory()
        if paths is None or task["path"].encode() in paths.split(b"\0"):
            return None
        return {**snapshot,"missing_role":"task","missing_path":task["path"],
                "request_id":self.contract["request_id"]}

    def _project(self, completed, absence, readback):
        findings = {}
        for role, proof in self.checked.items():
            raw,error = self._pinned_bytes(proof)
            if error:
                continue
            findings[role]={"role":role,"record_id":proof["id"],"quotation":raw.decode(),
                            **{key:proof[key] for key in ("revision","path","sha256","evidence_id")}}
        if absence:
            findings["task"]={"diagnostic":"certified_required_record_absent"}
        fields={name:findings.get(role,{}).get("evidence_id","") for role,name in CITATIONS.items()}
        observed = readback["file"] if completed else {}
        return {"findings":findings,**fields,
                "release_status":self.contract["release_status"] if "current" in findings else "unknown",
                "deliverable":self.path.name if completed else "",
                "verified":observed.get("verified",-1),"unresolved":observed.get("unresolved",-1)}

    def _seal(self,state,reason,*,readback=None,absence=None):
        if readback is None:
            readback=self.readback()
        report=self._project(state=="completed",absence,readback)
        if state=="completed" and (set(self.contract["audit_roles"])-report["findings"].keys()):
            state,reason="rejected","source_changed_before_projection"
            report=self._project(False,None,readback)
        event={"origin":"host","request_id":self.contract["request_id"],
               "contract_sha256":digest(encode(self.contract)),"state":state,"reason":reason,
               "model_finish":self.finished,"audit_event":self.audit_event,"readback":readback,
               "absence":absence,"report":report}
        write_once(self.terminal_path,encode({"event":event,"sha256":digest(encode(event))}))
        self.closed=event

    def call(self,op,arg,handoff=""):
        if self.closed or self.terminal_path.exists():
            return {"error":"request_closed"}
        result=super().call(op,arg,handoff)
        if op=="audit" and "deliverable" in result:
            checked=self.readback()
            if checked["exists"] and "file" in checked and "error" not in checked:
                self._seal("completed","verified_audit",readback=checked)
            else:
                self._seal("rejected",checked.get("error","audit_output_unavailable"),readback=checked)
        else:
            absence=self._absence()
            if absence and not self.audit_event and not self.path.exists():
                self._seal("blocked","certified_required_record_absent",absence=absence)
            elif self.finished:
                self._seal("incomplete","audit_pending")
            elif len(self.events)>=self.contract["max_actions"]:
                self._seal("incomplete","action_budget_exhausted")
        return result

    @classmethod
    def restore(cls,repository,directory,contract):
        host=super().restore(repository,directory,contract)
        if host.terminal_path.exists():
            envelope=json.loads(host.terminal_path.read_bytes())
            event=envelope["event"]
            if (envelope["sha256"]!=digest(encode(event)) or
                event["contract_sha256"]!=digest(encode(contract)) or
                event["request_id"]!=contract["request_id"]):
                raise ValueError("terminal_event_binding_mismatch")
            host.closed=event
        return host
