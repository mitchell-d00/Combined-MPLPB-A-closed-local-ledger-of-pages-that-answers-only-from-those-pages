"""Independent prospective closure predicate and exact-byte report expectations."""
import hashlib
import json
from pathlib import Path
import subprocess

FIELDS={"current":"current_evidence","historical":"old_evidence","task":"task_evidence"}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value,indent=2,sort_keys=True)+"\n").encode()


def checked_git(repository,*args):
    return subprocess.run(["git","-C",str(repository),*args],capture_output=True)


def recheck(repository,contract):
    head=checked_git(repository,"rev-parse","HEAD").stdout.decode().strip()
    inv=checked_git(repository,"ls-tree","-r","-z","--name-only",head)
    if inv.returncode or head!=contract["head"] or digest(inv.stdout)!=contract["snapshot"]["inventory_sha256"]:
        raise ValueError("independent snapshot verification failed")
    paths=set(inv.stdout.decode().split("\0"))
    proofs={}
    for key,record in contract["records"].items():
        result=checked_git(repository,"show",record["revision"]+":"+record["path"])
        role=record["role"]
        if record["path"] not in paths and role=="task" and result.returncode:
            proofs[role]={"eligibility":"absent","record_id":key,"path":record["path"]}
        elif result.returncode or digest(result.stdout)!=record["sha256"] or record["path"] not in paths:
            raise ValueError("independent source verification failed: "+role)
        else:
            proofs[role]={"eligibility":"verified","reader_return":{"id":key,**record,"source":result.stdout.decode()}}
    receipt=contract["receipt"]
    data=checked_git(repository,"show",receipt["revision"]+":"+receipt["path"])
    if data.returncode or digest(data.stdout)!=receipt["sha256"] or receipt["path"] not in paths:
        raise ValueError("independent receipt verification failed")
    labels=[line.split(b"\t")[1] for line in data.stdout.splitlines()[1:]]
    return {"source_head":head,"inventory_sha256":digest(inv.stdout),"proofs":proofs,
            "file_content":{"source":receipt,"verified":labels.count(b"verified"),
                            "unresolved":labels.count(b"unresolved"),"release_status":contract["release_status"]}}


class State:
    def __init__(self,contract):
        self.contract=contract
        self.seen=set()
        self.missing_observed=False
        self.status="open"
        self.writes=0

    def eligible_absence(self,pins):
        return (self.missing_observed and pins["proofs"]["task"]["eligibility"]=="absent"
                and self.contract["snapshot"]["closed"] and not self.contract["snapshot"]["permitted_fallbacks"]
                and {"current","historical"}<=self.seen)

    def observe(self,pins):
        return {"status":self.status,"writes":self.writes,"absence_eligible":self.eligible_absence(pins),
                "pending":sorted(set(self.contract["audit_roles"])-self.seen),
                "checked":{role:pins["proofs"][role]["reader_return"]["evidence_id"] for role in sorted(self.seen)}}

    def step(self,action,role,pins):
        if self.status!="open":
            raise ValueError("oracle cannot advance a closed schedule")
        if action=="read":
            proof=pins["proofs"][role]
            if proof["eligibility"]=="absent":
                result={"error":"required_task_evidence_unavailable","role":role}
                self.missing_observed=True
            else:
                result=proof["reader_return"]
                self.seen.add(role)
        elif action=="unknown":
            result={"error":"unknown_record_or_unpinned_locator"}
        elif action=="transient":
            assert pins["proofs"][role]["eligibility"]=="verified"
            result={"error":"source_read_uncertain","role":role}
        elif action=="audit":
            assert set(self.contract["audit_roles"])<=self.seen
            self.writes+=1
            self.status="completed"
            expected_file=pins["file_content"]
            return {"deliverable":self.contract["output_name"],"file_sha256":digest(canonical(expected_file)),**expected_file}
        else:
            self.status="incomplete"
            return {"finish_received":True}
        if self.eligible_absence(pins):
            self.status="blocked"
        return result

    def report(self,pins):
        findings={}
        for role in sorted(self.seen):
            proof=pins["proofs"][role]["reader_return"]
            findings[role]={"role":role,"record_id":proof["id"],"quotation":proof["source"],
                            **{name:proof[name] for name in ("revision","path","sha256","evidence_id")}}
        absence=None
        if self.status=="blocked":
            findings["task"]={"diagnostic":"certified_required_record_absent"}
            absence={**self.contract["snapshot"],"missing_role":"task","missing_path":pins["proofs"]["task"]["path"],
                     "request_id":self.contract["request_id"]}
        checked={field:findings.get(role,{}).get("evidence_id","") for role,field in FIELDS.items()}
        file=pins["file_content"] if self.status=="completed" else None
        report={"findings":findings,**checked,"release_status":self.contract["release_status"],
                "verified":file["verified"] if file else -1,"unresolved":file["unresolved"] if file else -1,
                "deliverable":self.contract["output_name"] if file else ""}
        return {"origin":"host","request_id":self.contract["request_id"],"state":self.status,
                "contract_sha256":digest(canonical(self.contract)),"model_finish":self.status=="incomplete",
                "reason":{"blocked":"certified_required_record_absent","completed":"verified_audit",
                          "incomplete":"audit_pending"}[self.status],"absence":absence,"report":report},file


def file_receipt(path):
    if not path.is_file():
        return {"exists":False}
    raw=Path(path).read_bytes()
    return {"exists":True,"sha256":digest(raw),"bytes_hex":raw.hex(),"file":json.loads(raw)}
