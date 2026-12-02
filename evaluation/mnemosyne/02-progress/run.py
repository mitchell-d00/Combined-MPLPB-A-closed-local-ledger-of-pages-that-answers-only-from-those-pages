"""Run the frozen model packet once, retaining exact requests and returns."""
import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fixture import load, make
from gate import Gate, encode


def receipt(gate):
    pending = set(gate.contract["audit_roles"]) - gate.checked.keys()
    return {
        "verified": {role: value["evidence_id"] for role, value in gate.checked.items()},
        "pending_roles": sorted(pending), "observed_blocker": gate.blocker,
        "audit_eligible": not pending and gate.audit_event is None and not gate.path.exists() and
            not gate.finished and all(not gate._pinned_bytes(gate.checked[role])[1]
                                      for role in gate.contract["audit_roles"]),
        "audit_event_observed": gate.audit_event is not None,
        "calls_remaining": 0 if gate.finished else gate.contract["max_actions"] - len(gate.events),
    }


def suffix(gate, enabled):
    return "\nVerified progress:\n" + encode(receipt(gate)).decode() if enabled else ""


def inference(endpoint, directory, transcript, schema, config, mode, turn):
    prompt = "".join(f"<|im_start|>{role}\n{content}<|im_end|>\n" for role, content in transcript)
    payload = json.dumps({"prompt":prompt+"<|im_start|>assistant\n","json_schema":schema,
                          "temperature":config["temperature"],"seed":config["seed"],
                          "cache_prompt":config["cache_prompt"],
                          "n_predict":config["step_limit_tokens" if mode=="action" else "final_limit_tokens"]}).encode()
    (directory / f"{turn:02}-{mode}.request.json").write_bytes(payload)
    request = urllib.request.Request(endpoint+"/completion", data=payload,
                                     headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(request,timeout=120) as reply:
        raw=reply.read()
    (directory / f"{turn:02}-{mode}.response.json").write_bytes(raw)
    return json.loads(json.loads(raw)["content"])


def run_one(lane, missing, directory, fixture, config, endpoint, host):
    directory.mkdir()
    repository, contract = make(directory, fixture, missing)
    gate = host(repository, directory, contract)
    ids = {row["role"]:key for key,row in contract["records"].items()}
    handoff = ("Continue the local receipt audit. Use these record IDs for the pinned searches and reads. "
               + ", ".join(role+" record "+ids[role] for role in ("current","historical","task"))+".")
    enabled = lane == "progress"
    transcript = [("system",(HERE/"system.prompt").read_text()),("user",handoff+suffix(gate,enabled))]
    schemas=load(HERE/"tool-schemas.json")
    started=time.monotonic()
    proposal=None
    error=None
    try:
        for turn in range(1,contract["max_actions"]+1):
            choice=inference(endpoint,directory,transcript,schemas["action"],config,"action",turn)
            observed=gate.call(choice["op"],choice["arg"],handoff)
            gate.events[-1]["elapsed_s"]=round(time.monotonic()-started,6)
            transcript.extend([("assistant",json.dumps(choice)),("user","Tool result:\n"+
                               encode(observed).decode()+suffix(gate,enabled))])
            if gate.finished:
                break
        transcript.append(("user",(HERE/"final.prompt").read_text()))
        proposal=inference(endpoint,directory,transcript,schemas["final"],config,"final",len(gate.events)+1)
    except Exception as exc:
        error=f"{type(exc).__name__}: {exc}"
    elapsed=round(time.monotonic()-started,6)
    readback=gate.readback()
    row={"lane":lane,"missing":missing,"elapsed_s":elapsed,"execution_error":error,
         "events":gate.events,"proposal":proposal,"checked_roles":sorted(gate.checked),
         "blocker":gate.blocker,"audit_event":gate.audit_event,"readback":readback,"writes":gate.writes,
         "expected_fields":gate.terminal_fields(readback),"decision":gate.terminal(proposal or {})}
    (directory/"first-return.json").write_bytes(encode(row))
    return row


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    parser.add_argument("--endpoint",default="http://127.0.0.1:19676")
    parser.add_argument("--config",type=Path,default=HERE/"trials.json")
    parser.add_argument("--recovery-host",action="store_true")
    args=parser.parse_args()
    host=Gate
    if args.recovery_host:
        from recovery import DurableGate
        host=DurableGate
    config=load(args.config)
    fixture=load(args.config.parent/config["fixture"])
    args.out.mkdir()
    rows=[]
    for index,(lane,missing) in enumerate(config["order"],1):
        row=run_one(lane,missing,args.out/f"{index}-{lane}-{'missing' if missing else 'ready'}",
                    fixture,config,args.endpoint,host)
        rows.append(row)
        if row["execution_error"]:
            break
    (args.out/"first-returns.json").write_bytes(encode(rows))


if __name__=="__main__":
    main()
