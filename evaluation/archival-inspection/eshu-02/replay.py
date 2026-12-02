"""Score Eshu-02 against independently projected exact spans, keeping first returns."""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
EARLIER = HERE.with_name("eshu-01")


def module(name):
    spec = importlib.util.spec_from_file_location(name, EARLIER / (name + ".py"))
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


run = module("replay")
readback = module("citation_readback")


def source_bytes(case):
    base = HERE if case["id"].startswith("ES2-D-") else run.HERE
    for source in case["sources"]:
        path = base / "fixtures" / source["file"]
        raw = path.read_bytes()
        if sha256(raw).hexdigest() != source["sha256"]:
            raise ValueError(f"{path.name} differs from the frozen fixture")
        yield path.name, raw


def evaluate(case, contract):
    cites = [cite for claim in contract["claims"] for cite in claim["citations"]]
    if case["expected_support"]:
        return ("exact" if contract["kind"] == "supported_answer" and len(contract["claims"]) == 1
                and cites and all(readback.check(case, cite) for cite in cites)
                else "miss" if not contract["claims"] else "citation_or_support_mismatch")
    return "withhold" if not contract["claims"] and contract["kind"] in {"abstain", "conflict"} else "unsupported"


def main():
    wrapper = argparse.ArgumentParser(add_help=False)
    wrapper.add_argument("--packet", type=Path, default=HERE / "freeze.json")
    args, remaining = wrapper.parse_known_args()
    packet = json.loads(args.packet.read_bytes())
    if args.packet == HERE / "freeze.json":
        run.PROTOCOL = dict(run.PROTOCOL, cases=run.PROTOCOL["cases"] + packet["extra_cases"])
        if "--browser-html" not in remaining and "browser" in remaining or (
                "--cli-zip" not in remaining and "cli" in remaining):
            wrapper.error("supply the pinned candidate runtime")
    else:
        run.HERE = readback.HERE = args.packet.parent
        run.PROTOCOL = dict(run.PROTOCOL, cases=packet["cases"])
    run.source_bytes = source_bytes
    run.evaluate = evaluate
    sys.argv[1:] = remaining
    run.main()


if __name__ == "__main__":
    main()
