"""Prepare or run the unchanged guarded integration with frozen inputs."""
import argparse
import importlib.util
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
sys.path.insert(0,str(HERE.parent/"11-evidence-state"))
from binding_lab import build
from fixture import load
from gate import encode
from oracle import file_receipt,recheck


def packet():
    return load(HERE/"fixture.json"),load(HERE/"trials.json")


def pinned(repository,contract):
    sources=recheck(repository,contract)
    names={}
    for key,row in contract["records"].items():
        locator=row["revision"]+":"+row["path"]
        for name in (key,row["path"],locator,"git:"+locator):
            names[name]=row["role"]
    return {"contract":contract,"sources":sources,"locators":names}


def prepare(output):
    output.mkdir()
    fixture,config=packet()
    pins={}
    for plan in config["trials"]:
        pins[plan["name"]]={}
        for label in ("a","b"):
            host=build(output/(plan["name"]+"-"+label),fixture,plan[label],
                       plan["missing_"+label],initialize=False)
            pins[plan["name"]][label]=pinned(host.repository,host.contract)
    (HERE/"source-pins.json").write_bytes(encode(pins))


def run(output,endpoint):
    output.mkdir()
    fixture,config=packet()
    pins=load(HERE/"source-pins.json")
    spec=importlib.util.spec_from_file_location("verified_pair",HERE.parent/"10-binding-fresh/run.py")
    pair_runner=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pair_runner)
    original_build=pair_runner.build
    original_bind=pair_runner.bind_request
    rows=[]
    for plan in config["trials"]:
        expected=pins[plan["name"]]
        def build_a(*args,**kwargs):
            origin=original_build(*args,**kwargs)
            if pinned(origin.repository,origin.contract)!=expected["a"]:
                raise ValueError("A freeze mismatch before setup")
            return origin
        def bind_b(repository,contract,**identity):
            bound=original_bind(repository,contract,**identity)
            if pinned(repository,bound)!=expected["b"]:
                raise ValueError("B freeze mismatch before inference")
            return bound
        pair_runner.build=build_a
        pair_runner.bind_request=bind_b
        directory=output/plan["name"]
        try:
            row=pair_runner.pair(directory,fixture,config,plan,endpoint)
            actual=directory/"target-b"/expected["b"]["contract"]["output_name"]
            row["independent_file"]=file_receipt(actual)
            row["independent_terminal"]=file_receipt(actual.parent/"terminal-event.json")
        except (OSError,ValueError,RuntimeError) as exc:
            row={"name":plan["name"],"target":None,"error":str(exc)}
        (directory/"first-return.json").write_bytes(encode(row))
        rows.append(row)
        if row["target"] is None or row["target"]["execution_error"]:
            break
    (output/"first-returns.json").write_bytes(encode(rows))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("action",choices=("prepare","run"))
    parser.add_argument("directory",type=Path)
    parser.add_argument("--endpoint",default="http://127.0.0.1:19679")
    args=parser.parse_args()
    if args.action=="prepare":
        prepare(args.directory)
    else:
        run(args.directory,args.endpoint)
