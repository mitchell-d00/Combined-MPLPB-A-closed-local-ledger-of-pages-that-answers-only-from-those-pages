"""Offer bounded search and pinned reads, and log attempts and first returns."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from time import monotonic_ns

WORDS = re.compile(r"[^\W_]+")
STOP = set("the and for with from that have this were was can had her are has when where what one them then find about evidence".split())


def load(path):
    return json.loads(path.read_bytes())


def history(path):
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def append(path,row):
    with path.open("a",encoding="utf-8") as file:
        file.write(json.dumps(row,ensure_ascii=False)+"\n")


def git(repo,*args):
    return subprocess.run(["git","-C",str(repo),*args],capture_output=True,timeout=60)


def exact_bytes(repo,manifest,name):
    if name not in manifest["records"]:
        raise ValueError("Path is outside the frozen archive")
    p = git(repo,"show",f"{manifest['revision']}:{name}")
    if p.returncode:
        raise ValueError("Pinned record unavailable")
    raw = p.stdout
    record = manifest["records"][name]
    blob = sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()
    if len(raw)!=record["bytes"] or blob!=record["blob"]:
        raise ValueError("Pinned record bytes do not match the inventory")
    return raw


def search(repo,manifest,query):
    terms = list(dict.fromkeys(t for t in WORDS.findall(query.casefold()) if len(t)>=3 and t not in STOP))
    if not 1<=len(terms)<=8:
        raise ValueError("Use one to eight distinct search words")
    rev=manifest["revision"]
    p=git(repo,"grep","-n","-I","-i","-E","-e","|".join(re.escape(t) for t in terms),
          rev,"--",*manifest["records"])
    if p.returncode not in (0,1):
        raise ValueError("Search failed at the archive revision")
    grouped={}
    for line in p.stdout.decode(errors="replace").split("\n"):
        if not line.startswith(rev+":"):
            continue
        name, number, excerpt=line[len(rev)+1:].split(":",2)
        matched={term for term in terms if term in excerpt.casefold()}
        if not matched:
            continue
        group=grouped.setdefault(name,{"terms":set(),"best":(0,0,"")})
        group["terms"].update(matched)
        if len(matched)>group["best"][0]:
            group["best"]=(len(matched),int(number),excerpt.strip()[:310])
    ranked=sorted(grouped.items(),key=lambda pair:(-len(pair[1]["terms"]),-pair[1]["best"][0],pair[0]))
    return {"status":"search_hits" if ranked else "no_hits","query_words":terms,"matches_in_archive":len(ranked),
            "hits":[{"path":name,"revision":rev,"line":group["best"][1],"snippet":group["best"][2]}
                    for name,group in ranked[:8]]}


def read(repo,manifest,name,start):
    raw=exact_bytes(repo,manifest,name)
    lines=raw.decode(errors="replace").splitlines()
    if not 1<=start<=len(lines):
        raise ValueError("Line start is outside the record")
    visible=[]
    used=0
    for number,text in enumerate(lines[start-1:start-1+80],start):
        used+=len(text.encode())+1
        if used>14000:
            break
        visible.append([number,text])
    if not visible:
        raise ValueError("Source line exceeds the frozen byte cap")
    return {"status":"pinned_read","path":name,"revision":manifest["revision"],
            "span":[start,visible[-1][0]],"lines":visible,"line_count":len(lines),
            "blob_sha256":sha256(raw).hexdigest()}


def emit(value):
    raw=(json.dumps(value,ensure_ascii=False)+"\n").encode()
    sys.stdout.buffer.write(raw)
    return raw


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo",type=Path)
    parser.add_argument("packet",type=Path)
    parser.add_argument("reviewer")
    parser.add_argument("operation",choices=("start","primary","search","read","submit"))
    parser.add_argument("case",nargs="?")
    parser.add_argument("values",nargs="*")
    a=parser.parse_args()
    manifest=load(a.packet/"archive.json")
    protocol=load(a.packet/"packet.json")
    assignment=protocol["assignments"][a.reviewer]
    logs=a.packet/"logs"
    logs.mkdir(exist_ok=True)
    trace=logs/f"{a.reviewer}-trace.jsonl"
    returns=logs/f"{a.reviewer}-returns.jsonl"
    pending=assignment["order"][len(history(returns)):]
    if a.operation=="start":
        emit({"remaining":pending,"cases":[r for r in protocol["cases"] if r["id"] in pending],
              "revision":manifest["revision"],"budget":protocol["budget"],"entry_points":manifest["entry_points"]})
        return
    if not pending or a.case!=pending[0]:
        parser.error("Use the next assigned case")
    prior=[r for r in history(trace) if r["case"]==a.case]
    begin=monotonic_ns()
    if a.operation=="submit":
        answer=json.load(sys.stdin)
        elapsed=monotonic_ns()-prior[0]["started_ns"] if prior else None
        append(returns,{"case":a.case,"answer":answer,"elapsed_ns":elapsed})
        emit({"status":"first_return_sealed"})
        return
    try:
        if len(prior)>=protocol["budget"]:
            payload={"status":"budget_stop"}
        elif a.operation=="primary":
            route=assignment.get("routes",{}).get(a.case)
            if route=="miss":
                payload={"status":"index_miss","route":"primary","fallback":"Search the same pinned archive"}
            elif route=="working":
                locator=protocol["primary"][a.case]
                payload=read(a.repo,manifest,locator["path"],locator["start"])
                payload["route"]="primary"
            else:
                raise ValueError("Primary route is not part of this packet")
        elif "routes" in assignment and not any(r["operation"]=="primary" for r in prior):
            raise ValueError("Start with the primary route")
        elif a.operation=="search":
            payload=search(a.repo,manifest," ".join(a.values))
        else:
            if not 1<=len(a.values)<=2:
                raise ValueError("Use read PATH [START]")
            payload=read(a.repo,manifest,a.values[0],int(a.values[1]) if len(a.values)==2 else 1)
    except (ValueError,subprocess.TimeoutExpired) as error:
        payload={"status":"operation_failed","detail":str(error)}
    raw=emit(payload)
    key=payload.get("path") or " ".join(a.values) or a.operation
    repeated=any(r["read_key"]==key or a.operation=="primary" and r["operation"]=="primary" for r in prior)
    detail={k:payload[k] for k in ("path","revision","span","blob_sha256","matches_in_archive") if k in payload}
    if "hits" in payload:
        detail["hit_paths"]=[h["path"] for h in payload["hits"]]
    append(trace,{"case":a.case,"operation":a.operation,"arguments":a.values,"status":payload["status"],
                  "started_ns":begin,"gateway_ns":monotonic_ns()-begin,"response_bytes":len(raw),
                  "response_sha256":sha256(raw).hexdigest(),"read_key":key,"repeated_read":repeated,**detail})


if __name__ == "__main__":
    main()
