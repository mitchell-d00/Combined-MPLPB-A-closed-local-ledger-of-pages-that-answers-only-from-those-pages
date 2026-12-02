"""Score first returns with a separately held, hash-locked evaluator key."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

from gateway import exact_bytes, history, load


def witness(repo,archive,reference):
    assert reference["revision"]==archive["revision"]
    text=exact_bytes(repo,archive,reference["path"]).decode()
    offset=text.index(reference["quote"])
    start=text[:offset].count("\n")+1
    end=start+reference["quote"].count("\n")
    return {**reference,"lines":[start,end]}


def covers(citations,attempts,source):
    start,end=source["lines"]
    for cite in citations:
        if (cite.get("path"),cite.get("revision"))!=(source["path"],source["revision"]):
            continue
        span=cite.get("lines")
        if not (isinstance(span,list) and len(span)==2 and all(type(n)==int for n in span)):
            continue
        if not span[0]<=start<=end<=span[1]:
            continue
        if any(t.get("path")==cite["path"] and t.get("revision")==cite["revision"] and
               t["span"][0]<=span[0]<=span[1]<=t["span"][1] for t in attempts if "span" in t):
            return True
    return False


def exact_hit(answer,key,attempts):
    return (answer.get("outcome")=="found" and answer.get("target")==key["target"] and
            any((r.get("path"),r.get("revision"))==(key["target"]["path"],key["target"]["revision"])
                for r in attempts if "span" in r))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo",type=Path)
    parser.add_argument("packet",type=Path)
    parser.add_argument("key",type=Path)
    parser.add_argument("--preflight",action="store_true")
    args=parser.parse_args()
    p=load(args.packet/"packet.json")
    archive=load(args.packet/"archive.json")
    assert sha256(args.key.read_bytes()).hexdigest()==p["key_sha256"]
    key={row["id"]:row for row in load(args.key)["cases"]}
    assert set(key)=={row["id"] for row in p["cases"]}
    for row in key.values():
        if row["target"]:
            assert row["target"]["path"] in archive["records"]
            assert row["target"]["revision"]==archive["revision"]
        for item in row["witnesses"]:
            item.update(witness(args.repo,archive,item))
    if args.preflight:
        print("Pinned evaluator key digest, case IDs and all frozen witness quotes verified.")
        return
    rows=[]
    for reviewer,assignment in p["assignments"].items():
        traces=history(args.packet/"logs"/f"{reviewer}-trace.jsonl")
        returns=history(args.packet/"logs"/f"{reviewer}-returns.jsonl")
        assert [r["case"] for r in returns]==assignment["order"], reviewer
        for returned in returns:
            case=returned["case"]
            expect=key[case]
            answer=returned["answer"]
            attempts=[r for r in traces if r["case"]==case]
            citations=answer.get("evidence",[])
            notes=[covers(citations,attempts,w) for w in expect["witnesses"]]
            result={"reviewer":reviewer,"case":case,"kind":expect["kind"],
                    "exact_hit":bool(expect["target"] and exact_hit(answer,expect,attempts)),
                    "witnesses_verified":sum(notes),"witnesses_required":len(notes),
                    "returned":answer.get("outcome"),"status":answer.get("status"),
                    "attempts":len(attempts),
                    "record_reads":sum(r["status"]=="pinned_read" for r in attempts),
                    "searches":sum(r["operation"]=="search" for r in attempts),
                    "failed_reads":sum(r["status"] in ("no_hits","operation_failed","index_miss","budget_stop") for r in attempts),
                    "repeated_reads":sum(r["repeated_read"] for r in attempts),
                    "budget_stops":sum(r["status"]=="budget_stop" for r in attempts),
                    "bytes_delivered":sum(r["response_bytes"] for r in attempts),
                    "elapsed_ns":returned["elapsed_ns"],"gateway_ns":sum(r["gateway_ns"] for r in attempts),
                    "submitted_evidence":len(citations)}
            if expect["kind"]=="recovery":
                fields={name:all(re.search(pattern,str(answer.get(name,"")),re.I) for pattern in patterns)
                        for name,patterns in expect["fields"].items()}
                result.update(route=assignment["routes"][case],field_matches=fields,
                              complete_context=result["exact_hit"] and all(notes) and all(fields.values()))
            else:
                result["verified_disposition"]=result["exact_hit"] and (
                    answer.get("status")==expect["status"] and all(notes))
                result["false_match"]=answer.get("outcome")=="found" and not result["exact_hit"]
                withhold=answer.get("outcome")=="withhold" and answer.get("target") is None
                result["justified_withhold"]=bool(withhold and
                    (expect["kind"]=="ambiguous" and answer.get("reason")=="ambiguous" and all(notes) or
                     expect["kind"]=="absent" and answer.get("reason")=="no_eligible" and
                     len({r["read_key"] for r in attempts if r["operation"]=="search"})>=2))
            rows.append(result)
    print(json.dumps({"revision":archive["revision"],"rows":rows},ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
