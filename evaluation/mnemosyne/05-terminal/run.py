"""Exercise the seven cases with real reads, local effects and a new process."""
import json
import os
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from fixture import load,make
import gate as primitives
from gate import encode,digest
from recovery import DurableGate
from terminal_host import TerminalHost,bind_snapshot


def snapshot(path):
    return {"exists":path.is_file(),"sha256":digest(path.read_bytes()) if path.is_file() else None}


def run_case(case,directory,lane):
    directory.mkdir()
    repo,contract=make(directory,load(HERE.parent/"01-admission/fixture.json"),case["missing"])
    contract=bind_snapshot(repo,contract,"terminal-control-"+case["id"]+"-"+lane)
    host=(TerminalHost if lane=="candidate" else DurableGate)(repo,directory,contract)
    keys={row["role"]:key for key,row in contract["records"].items()}
    results=[]
    proposals=[]
    nonterminal_controls=[]
    denials=0
    restart=None
    for action in case["actions"]:
        if action in keys:
            host.call("read",keys[action])
        elif action=="unknown":
            before=getattr(host,"closed",None)
            raw=host.call("read","no-such-selector")
            nonterminal_controls.append({"action":action,"result":raw,"terminal_before":before,
                                         "terminal_after":getattr(host,"closed",None)})
        elif action=="transient":
            before=getattr(host,"closed",None)
            real_git=primitives.git
            task=contract["records"][keys["task"]]
            target=task["revision"]+":"+task["path"]

            def fault(root,*args):
                if args==("show",target):
                    return subprocess.CompletedProcess(args,128,b"",b"injected transient read transport failure")
                return real_git(root,*args)

            primitives.git=fault
            try:
                raw=host.call("read",keys["task"])
            finally:
                primitives.git=real_git
            nonterminal_controls.append({"action":action,"result":raw,"terminal_before":before,
                                         "terminal_after":getattr(host,"closed",None)})
        elif action=="audit":
            real_write=primitives.write_once

            def mutated_write(path,data):
                real_write(path,data)
                with path.open("ab") as stream:
                    stream.write(b" ")
                    stream.flush()
                    os.fsync(stream.fileno())

            if case["id"]=="file_changed":
                primitives.write_once=mutated_write
            try:
                host.call("audit","")
            finally:
                primitives.write_once=real_write
        elif action=="finish":
            host.call("finish","")
        elif action=="actor_claim":
            proposals.append({"origin":"actor","disposition":"unadmitted","proposal":{
                "active_decision":"Publication is approved now.","current_evidence":"slip-task-c8",
                "task_evidence":"slip-current-a6","verified":999,"unresolved":42,"deliverable":"receipt-audit.json"}})
        elif action=="after_close":
            events=len(host.events)
            before=snapshot(host.path)
            raw=host.call("audit","")
            results.append({"action":action,"result":raw,"event_count_unchanged":len(host.events)==events,
                            "bytes_unchanged":before==snapshot(host.path)})
            denials+=raw=={"error":"request_closed"} and len(host.events)==events and before==snapshot(host.path)
        elif action=="restart":
            contract_path=directory/"contract.json"
            contract_path.write_bytes(encode(contract))
            proc=subprocess.run([sys.executable,"-B",__file__,"--restore",str(directory),lane],check=True,
                                capture_output=True)
            restart=json.loads(proc.stdout)
            restart["new_process"]=restart["pid"]!=os.getpid()
    result={"contract":contract,"events":host.events,"writes":host.writes,"readback":host.readback(),
            "terminal":getattr(host,"closed",None),"actor_proposals":proposals,
            "nonterminal_controls":nonterminal_controls,"post_closure_denials":denials,
            "extra_attempts":results,"restart":restart,"host_closures":int(bool(getattr(host,"closed",None)))}
    if host.path.exists():
        result["observed_output_bytes_hex"]=host.path.read_bytes().hex()
    return result


def restore(directory,lane):
    contract=load(directory/"contract.json")
    page=directory/"terminal-event.json"
    before=page.read_bytes() if page.exists() else None
    host=(TerminalHost if lane=="candidate" else DurableGate).restore(directory/"source",directory,contract)
    attempts=len(host.events)
    denied=host.call("audit","")
    after=page.read_bytes() if page.exists() else None
    print(json.dumps({"pid":os.getpid(),"same_bytes":before==after and before is not None,
                      "model_finish":host.finished,"effect":snapshot(host.path),"attempt":denied,
                      "event_count_unchanged":len(host.events)==attempts}))


if __name__=="__main__":
    if sys.argv[1]=="--restore":
        restore(Path(sys.argv[2]),sys.argv[3])
    else:
        root=Path(sys.argv[1])
        root.mkdir()
        rows=[{"id":case["id"],**{lane:run_case(case,root/(case["id"]+"-"+lane),lane)
                                 for lane in ("baseline","candidate")}}
              for case in load(HERE/"cases.json")]
        (root/"first-returns.json").write_bytes(encode(rows))
