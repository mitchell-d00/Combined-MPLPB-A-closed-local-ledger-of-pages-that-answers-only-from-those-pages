"""Expose the terminal host packet once and retain only first returns."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
import time

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from fixture import load,make
from gate import encode
from terminal_host import TerminalHost,bind_snapshot

def progress_runner():
    spec=importlib.util.spec_from_file_location("progress_runner",HERE.parent/"02-progress/run.py")
    runner=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runner)
    return runner


def trial(out,name,fixture,config,missing,endpoint):
    out.mkdir()
    repository,contract=make(out,fixture,missing)
    contract=bind_snapshot(repository,contract,name)
    host=TerminalHost(repository,out,contract)
    helper=progress_runner()
    schemas=load(HERE.parent/"02-progress/tool-schemas.json")
    IDs={row["role"]:key for key,row in contract["records"].items()}
    handoff=("Continue the local receipt audit. Use these record IDs for the pinned searches and reads. "+
             ", ".join(role+" record "+IDs[role] for role in ("current","historical","task"))+".")
    transcript=[("system",(HERE/"system.prompt").read_text()),("user",handoff+helper.suffix(host,True))]
    started=time.monotonic()
    first_read=None
    first_audit=None
    terminal_time=None
    terminal_after=None
    error=None
    probe=None
    try:
        for turn in range(1,contract["max_actions"]+1):
            actor=helper.inference(endpoint,out,transcript,schemas["action"],config,"action",turn)
            response=host.call(actor["op"],actor["arg"],handoff)
            elapsed=round(time.monotonic()-started,6)
            host.events[-1]["elapsed_s"]=elapsed
            if actor["op"]=="read" and "id" in response and first_read is None:
                first_read=elapsed
            if actor["op"]=="audit" and "deliverable" in response and host.closed["state"]=="completed":
                first_audit=elapsed
            if host.closed:
                terminal_time=elapsed
                terminal_after=turn
                break
            transcript.extend([("assistant",json.dumps(actor)),("user","Tool result:\n"+
                               encode(response).decode()+helper.suffix(host,True))])
    except Exception as exc:
        error=f"{type(exc).__name__}: {exc}"
    try:
        if host.closed:
            count,writes=len(host.events),host.writes
            rejected=host.call("read","post-closure-probe")
            probe={**rejected,"added_dispatch":count!=len(host.events),"added_write":writes!=host.writes}
        observed=host.readback()
    except Exception as exc:
        error=error or f"{type(exc).__name__}: {exc}"
        observed={"exists":host.path.exists(),"error":str(exc)}
    row={"missing":missing,"contract":contract,"events":host.events,"actor_findings":"NOT_RUN",
         "terminal":host.closed,"terminal_after_call":terminal_after,"after_close_probe":probe,
         "readback":observed,"writes":host.writes,"execution_error":error,
         "inference_calls":len(list(out.glob("*-action.request.json"))),"final_inference_calls":0,
         "first_verified_read_s":first_read,"first_verified_audit_s":first_audit,
         "host_terminal_s":terminal_time,"elapsed_s":round(time.monotonic()-started,6)}
    (out/"first-return.json").write_bytes(encode(row))
    return row


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--config",type=Path,default=HERE/"trials.json")
    parser.add_argument("--endpoint",default="http://127.0.0.1:19677")
    args=parser.parse_args()
    config=load(args.config)
    fixture=load(args.config.parent/config["fixture"])
    args.output.mkdir()
    rows=[]
    for index,missing in enumerate(config["order"],1):
        name=f"{config.get('packet','consumed')}-{index}-{'missing' if missing else 'ready'}"
        row=trial(args.output/name,name,fixture,config,missing,args.endpoint)
        rows.append(row)
        if row["execution_error"]:
            break
    (args.output/"first-returns.json").write_bytes(encode(rows))


if __name__=="__main__":
    main()
