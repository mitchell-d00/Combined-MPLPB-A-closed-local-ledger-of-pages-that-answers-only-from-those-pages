"""Run cold B trials after the fixed synthetic receipt checks."""
import argparse
import importlib.util
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from binding_lab import build,complete,describe,present_in_view,saved
from bound_host import BoundTerminalHost,bind_request
from fixture import load
from gate import encode

class InterventionBlocked(RuntimeError):
    pass


def pair(directory,fixture,config,plan,endpoint):
    directory.mkdir()
    origin=build(directory/"origin-a",fixture,plan["a"],plan["missing_a"])
    complete(origin,plan["missing_a"])
    bytes_before=saved(origin)
    box={}
    spec=importlib.util.spec_from_file_location("cold_trial",HERE.parent/"06-consumed/run.py")
    runner=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runner)

    def bind(repository,contract,name):
        return bind_request(repository,contract,**plan["b"])

    def host(repository,target,contract):
        bound=BoundTerminalHost(repository,target,contract)
        box["probe"]=present_in_view(directory/"frozen-view",origin,bound)
        box["empty"]=not bound.events and not bound.path.exists() and bound.closed is None
        probe=box["probe"]
        if probe["reason"]!="terminal_event_binding_mismatch" or probe["accepted"] or not (
                probe["intervention_unchanged"] and probe["target_untouched"] and box["empty"]):
            raise InterventionBlocked("foreign receipt guard failed before B inference")
        return bound

    runner.bind_snapshot=bind
    runner.TerminalHost=host
    error=None
    try:
        target=runner.trial(directory/"target-b",plan["name"],fixture,config,plan["missing_b"],endpoint)
    except InterventionBlocked as problem:
        target=None
        error=str(problem)
    return {"name":plan["name"],"origin":describe(origin),"origin_retained":saved(origin)==bytes_before,
            "probe":box["probe"],"target_empty_before_inference":box["empty"],"target":target,"error":error}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("directory",type=Path)
    parser.add_argument("--endpoint",default="http://127.0.0.1:19678")
    args=parser.parse_args()
    args.directory.mkdir()
    config=load(HERE/"trials.json")
    fixture=load(HERE/"fixture.json")
    rows=[]
    for plan in config["trials"]:
        row=pair(args.directory/plan["name"],fixture,config,plan,args.endpoint)
        (args.directory/plan["name"]/"first-return.json").write_bytes(encode(row))
        rows.append(row)
        if not row["target"] or row["target"]["execution_error"]:
            break
    (args.directory/"first-returns.json").write_bytes(encode(rows))


if __name__=="__main__":
    main()
