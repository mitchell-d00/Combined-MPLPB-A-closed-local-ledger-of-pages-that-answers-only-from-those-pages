"""Run one sealed public packet through the chosen native investigation arm."""
import argparse
from collections import defaultdict
from contextlib import ExitStack, contextmanager
from hashlib import sha256
import json
from pathlib import Path
import shutil
import tempfile
from time import perf_counter_ns
import traceback
from unittest.mock import patch

from mplpb_answers.body_text import body_text
from mplpb_answers.pipeline import answer_query
from mplpb_combined.reader import PROFILES
from mplpb_combined.ledger import Ledger
from mplpb_work import historical_verifier as verifier
from mplpb_work import investigation as native

ROOT = Path(__file__).resolve().parent

class Meter:
    def __init__(self, root):
        self.root = root
        self.phase = "coordination"
        self.rows = defaultdict(lambda: {"html_reads": 0, "html_bytes": 0, "inclusive_ns": 0})
        self.identity_census = {"records": 0, "projected_chars": 0, "projected_bytes": 0}
        self.crawl_projections = {"records": 0, "projected_chars": 0, "projected_bytes": 0}
        self.extracted_bodies = {"records": 0, "projected_chars": 0, "projected_bytes": 0}
        self.original_read = Path.read_text

    @contextmanager
    def during(self, name):
        prior = self.phase
        self.phase = name
        start = perf_counter_ns()
        try:
            yield
        finally:
            self.rows[name]["inclusive_ns"] += perf_counter_ns() - start
            self.phase = prior

    def call(self, name, function):
        def call(*args, **kwargs):
            with self.during(name):
                return function(*args, **kwargs)
        return call

    def read(self, path, *args, **kwargs):
        value = self.original_read(path, *args, **kwargs)
        if path.suffix == ".html" and self.root in path.absolute().parents:
            row = self.rows[self.phase]
            row["html_reads"] += 1
            row["html_bytes"] += len(value.encode("utf-8"))
        return value

    @staticmethod
    def count(totals, text):
        totals["records"] += 1
        totals["projected_chars"] += len(text)
        totals["projected_bytes"] += len(text.encode("utf-8"))

def checked_input(root, case):
    for source in case["records"].values():
        raw = (root / source["path"]).read_bytes()
        assert raw.isascii() and b"\r" not in raw
        assert sha256(raw).hexdigest() == source["sha256"], source["path"]

def matches(root, target):
    return sum(target in verifier.declared_identities(body_text(record.body_html))[0]
               for record in Ledger(root).servable())

def with_reader_metrics(root, case, packet, arm):
    question = case["question"]
    profile = PROFILES[packet["profile"]]
    meter = Meter(root)
    mutation = case["mutation"]
    changed = []
    real_verify = native.verify_observations
    real_declared = native.declared_identities
    real_extract = native.documentary.extract
    real_projection = native.body_text

    def verify(root, question, profile, observations, expected):
        if mutation and not changed:
            with meter.during("control_mutation"):
                target = mutation["target"]
                assert any(obs["kind"] == "document_identity" and obs["target_id"] == target for obs in observations)
                before = matches(root, target)
                assert before == mutation["before_matches"]
                path = root / case["records"][mutation["record"]]["path"]
                raw = path.read_bytes()
                before_tag = f'name="mplpb:status" content="{mutation["from"]}"'.encode()
                after_tag = f'name="mplpb:status" content="{mutation["to"]}"'.encode()
                assert raw.count(before_tag) == 1
                new = raw.replace(before_tag, after_tag)
                path.write_bytes(new)
                after = matches(root, target)
                assert after == mutation["after_matches"]
                changed.append({"stage": "after lookup and before verification", "target": target,
                                "before_matches": before, "after_matches": after,
                                "source_sha256_before": sha256(raw).hexdigest(),
                                "source_sha256_after": sha256(new).hexdigest()})
        with meter.during("native_verification"):
            return real_verify(root, question, profile, observations, expected)

    def identity(body):
        meter.count(meter.identity_census, body)
        return real_declared(body)

    def projection(html):
        body = real_projection(html)
        if meter.phase == "crawl":
            meter.count(meter.crawl_projections, body)
        return body

    def extract(body, *args, **kwargs):
        if meter.phase == "crawl":
            meter.count(meter.extracted_bodies, body)
        return real_extract(body, *args, **kwargs)

    with ExitStack() as stack:
        stack.enter_context(patch.object(Path, "read_text", lambda path, *a, **kw: meter.read(path, *a, **kw)))
        with meter.during("ordinary_strict"):
            contract = answer_query(root, question, profile).contract
        strict = {key: contract[key] for key in (
            "kind", "answer_supported", "text", "claims", "missing", "diagnostic", "verification"
        )}
        strict["code_sha256"] = contract.get("code_sha256", {})
        for name, label in (("_crawl", "crawl"), ("_eligible", "input_eligibility"),
                            ("verification_snapshot", "eligibility_snapshot"),
                            ("inspect_events", "event_readback")):
            stack.enter_context(patch.object(native, name, meter.call(label, getattr(native, name))))
        stack.enter_context(patch.object(native, "verify_observations", verify))
        stack.enter_context(patch.object(native, "declared_identities", identity))
        stack.enter_context(patch.object(native, "body_text", projection))
        stack.enter_context(patch.object(native.documentary, "extract", extract))
        options = {"adaptive_search": True} if arm == "baseline" else {"argus_deep": True}
        start = perf_counter_ns()
        report = native.investigate(root, question, profile=profile, start_source_ids=[case["seed"]],
                                    **packet["limits"], **options)
        investigation_ns = perf_counter_ns() - start
        with meter.during("independent_score_readback"):
            snapshot = verifier.verification_snapshot(root, question, profile)
            audit = verifier.verify_observations(root, question, profile, report["observations"], snapshot)
    return {"id": case["id"], "strict": strict, "investigation": report, "mutations": changed,
            "audit": audit,
            "measurement": {"investigation_ns": investigation_ns, "phases": meter.rows,
                            "identity_census": meter.identity_census, "crawl_projections": meter.crawl_projections,
                            "extracted_bodies": meter.extracted_bodies}}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arm", choices=("baseline", "eyes-open"))
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    packet = json.loads((ROOT / "packet.json").read_bytes())
    with args.output.open("x", encoding="utf-8") as stream:
        for case in packet["cases"]:
            try:
                with tempfile.TemporaryDirectory(prefix="eyes-open-fixture-") as work:
                    root = Path(work) / "corpus"
                    shutil.copytree(ROOT / "fixtures" / case["id"], root)
                    checked_input(root, case)
                    result = with_reader_metrics(root, case, packet, args.arm)
            except Exception:
                result = {"id": case["id"], "execution_failure": traceback.format_exc()}
            stream.write(json.dumps(result, ensure_ascii=False) + "\n")
            stream.flush()

if __name__ == "__main__":
    main()
