"""Run the archived Argus investigation with a shared 13-source limit."""
import argparse
from contextlib import ExitStack
import json
from pathlib import Path
import runpy
import shutil
import tempfile
from time import perf_counter_ns
import traceback
from unittest.mock import patch

LAB = Path(__file__).resolve().parent
ORIGINAL = Path("evaluation/historical-experts/argus-deep")
SPAN = ("source_id", "path", "hash", "start", "end", "quote")

def read_json(path):
    return json.loads(path.read_bytes())

def same_observation(observation, witness):
    return observation["kind"] == witness["kind"] and all(observation[key] == witness[key] for key in SPAN)

def observe(original, root, case, packet, arm):
    native = original["native"]
    late = case["gold"].get("late_requested_date")
    events = {}
    if late is None:
        row = original["with_reader_metrics"](root, case, packet, arm)
        return {**row, "late_witness": events}

    from mplpb_combined.record import read_page

    target = {"source_id": late["source_id"], "quote": late["quote"]}
    record = read_page(root, root / late["path"])
    assert record.hash_actual == late["hash"]
    frozen_body = original["body_text"](record.body_html)
    investigate = native.investigate
    crawl = native._crawl
    extract = native.documentary.extract
    verify = native.verify_observations
    in_crawl = False
    started = 0

    def remember(stage):
        events.setdefault(stage, perf_counter_ns() - started)

    def trace_crawl(*args, **kwargs):
        nonlocal in_crawl
        in_crawl = True
        try:
            return crawl(*args, **kwargs)
        finally:
            in_crawl = False

    def trace_extract(body, *args, **kwargs):
        if in_crawl and body == frozen_body:
            remember("source_extraction_entered_ns")
        return extract(body, *args, **kwargs)

    def trace_verify(*args, **kwargs):
        result = verify(*args, **kwargs)
        if any(same_observation(item, late) for item in result["verified"]):
            remember("crawl_verifier_returned_ns" if in_crawl else "verification_expert_returned_ns")
        return result

    def trace_investigate(*args, **kwargs):
        nonlocal started
        started = perf_counter_ns()
        result = investigate(*args, **kwargs)
        if (result["status"] == "evidence_report" and result["verification"]["source_state_current"]
                and any(same_observation(item, late) for item in result["observations"])):
            remember("final_report_available_ns")
        for position, source in enumerate(result["sources"], 1):
            if (source["id"], source["path"], source["hash"]) == (late["source_id"], late["path"], late["hash"]):
                events["admission_position"] = position
                break
        return result

    with ExitStack() as stack:
        stack.enter_context(patch.object(native, "_crawl", trace_crawl))
        stack.enter_context(patch.object(native.documentary, "extract", trace_extract))
        stack.enter_context(patch.object(native, "verify_observations", trace_verify))
        stack.enter_context(patch.object(native, "investigate", trace_investigate))
        row = original["with_reader_metrics"](root, case, packet, arm)
    return {**row, "late_witness": {**target, **events}}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_root", type=lambda value: Path(value).resolve())
    parser.add_argument("arm", choices=("baseline", "eyes-open"))
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    archive_lab = args.archive_root / ORIGINAL
    packet = read_json(LAB / "packet.json")
    prior = read_json(archive_lab / "packet.json")
    assert prior["limits"]["max_sources"] == 12 and packet["limits"]["max_sources"] == 13
    prior["limits"]["max_sources"] = 13
    assert prior == packet, "The 13-source comparison changes only the source cap"
    original = runpy.run_path(str(archive_lab / "runner.py"))
    assert Path(original["native"].__file__).resolve().is_relative_to(args.archive_root), "Use the archived runtime"
    with args.output.open("x", encoding="utf-8") as stream:
        for case in packet["cases"]:
            try:
                with tempfile.TemporaryDirectory(prefix="argus-source-cap-") as work:
                    root = Path(work) / "corpus"
                    shutil.copytree(archive_lab / "fixtures" / case["id"], root)
                    original["checked_input"](root, case)
                    row = observe(original, root, case, packet, args.arm)
            except Exception:
                row = {"id": case["id"], "execution_failure": traceback.format_exc()}
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
            stream.flush()

if __name__ == "__main__":
    main()
