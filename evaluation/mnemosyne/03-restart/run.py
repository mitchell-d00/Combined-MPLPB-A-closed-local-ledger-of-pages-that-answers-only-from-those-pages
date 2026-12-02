"""Run the three pinned cuts in separate actual worker processes."""
import argparse
import os
import subprocess
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import gate as primitives
from fixture import load,make
from gate import Gate,digest,encode,write_once
from recovery import DurableGate


def save(path,value):
    path.write_bytes(encode(value))


def file_identity(path):
    if not path.is_file():
        return {"exists":False}
    raw=path.read_bytes()
    return {"exists":True,"size":len(raw),"sha256":digest(raw),"mtime_ns":path.stat().st_mtime_ns}


def initial(directory,lane,case):
    repo=directory/"source"
    contract=load(directory/"contract.json")
    gate=(DurableGate if lane=="candidate" else Gate)(repo,directory,contract)
    by_role={record["role"]:key for key,record in contract["records"].items()}
    for role in ("current","historical","task"):
        assert "id" in gate.call("read",by_role[role])
    save(directory/"initial-reads.json",gate.events)
    committed=False

    def stopped_write(path,raw):
        nonlocal committed
        write_once(path,raw if case=="durable_output" else b'{"source":')
        committed=case=="durable_output"
        cut()

    def cut():
        save(directory/"cut.json",{"worker_pid":os.getpid(),"case":case,"exit":75,
                                  "successfully_written":committed,"output":file_identity(gate.path)})
        os._exit(75)

    if case=="before_audit":
        cut()
    primitives.write_once=stopped_write
    gate.call("audit","")
    raise RuntimeError("cut not reached")


def resume(directory,lane,case):
    repo=directory/"source"
    contract=load(directory/"contract.json")
    path=directory/contract["output_name"]
    before=file_identity(path)
    cut=load(directory/"cut.json")
    if lane=="baseline":
        resumer=Gate(repo,directory,contract)
        observed={"recovery":"unbound_output" if before["exists"] else "state_not_recovered",
                  "writes":resumer.writes,"file_exists":before["exists"],"readback":resumer.readback()}
    else:
        resumer=DurableGate.restore(repo,directory,contract)
        restored_writes=resumer.writes
        before_terminal=resumer.terminal(resumer.terminal_fields(resumer.readback()))
        audit=resumer.call("audit","")
        resumer.call("finish","")
        after=resumer.readback()
        observed={"recovery":resumer.recovery,"before_terminal":before_terminal,
                  "final_terminal":resumer.terminal(resumer.terminal_fields(after)),
                  "audit_denial":audit.get("error"),"before":before,
                  "after":{**after,**file_identity(path)},"events":resumer.events,
                  "total_writes":resumer.writes,"resumed_writes":resumer.writes-restored_writes}
    save(directory/"resume.json",{"boundary":cut,"resumer_pid":os.getpid(),**observed})


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("directory",type=Path)
    parser.add_argument("--worker",choices=("initial","resume"))
    parser.add_argument("--lane",choices=("baseline","candidate"))
    parser.add_argument("--case")
    args=parser.parse_args()
    if args.worker:
        (initial if args.worker=="initial" else resume)(args.directory,args.lane,args.case)
        return
    args.directory.mkdir()
    fixture=load(HERE.parent/"01-admission/fixture.json")
    all_rows={}
    for case in load(HERE/"expectations.json"):
        all_rows[case]={}
        for lane in ("baseline","candidate"):
            directory=args.directory/f"{case}-{lane}"
            directory.mkdir()
            _,contract=make(directory,fixture,False)
            save(directory/"contract.json",contract)
            command=[sys.executable,"-B",__file__,str(directory),"--lane",lane,"--case",case,"--worker"]
            worker=subprocess.run([*command,"initial"],check=False)
            assert worker.returncode==75,worker.returncode
            journal=directory/"journal.json"
            if journal.exists():
                (directory/"journal-before-resume.json").write_bytes(journal.read_bytes())
            subprocess.run([*command,"resume"],check=True)
            all_rows[case][lane]=load(directory/"resume.json")
    (args.directory/"first-returns.json").write_bytes(
        (primitives.json.dumps(all_rows,indent=2)+"\n").encode())


if __name__=="__main__":
    main()
