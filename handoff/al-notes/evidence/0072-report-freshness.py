"""Reproduce Al's report interval probe in disposable copies; never runs inference."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile

def probe(root):
    root = Path(root)
    spec = importlib.util.spec_from_file_location("al72_checker", root / "14-citation-proof-matrix/checker.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rows = []
    for condition in ("unchanged", "remove_output_after_validation", "change_output_after_validation", "change_source_after_validation"):
        with tempfile.TemporaryDirectory(prefix="al72-interval-") as directory:
            target = Path(directory) / "fixture"
            shutil.copytree(root / "14-citation-proof-matrix/packet/05", target)
            candidate = (target / "candidate.json").read_bytes()
            ledger = {}
            checker = module.ProofChecker(ledger, target, (target / "contract.json").read_bytes())
            pin, receipt = checker.validate(candidate)
            if receipt["status"] != "accepted":
                raise ValueError("Positive fixture did not initially validate")
            if condition == "remove_output_after_validation":
                (target / "outputs/cart-review.json").unlink()
            elif condition == "change_output_after_validation":
                (target / "outputs/cart-review.json").write_bytes(b"changed output\n")
            elif condition == "change_source_after_validation":
                (target / "source/observations.jsonl").write_bytes(b"changed source\n")
            report = checker.report(candidate, pin)
            rows.append({"condition": condition, "validation_status": receipt["status"],
                         "report_status": report["status"]})
    return rows

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mnemosyne_root", type=Path)
    args = parser.parse_args()
    print(json.dumps(probe(args.mnemosyne_root), indent=2))
