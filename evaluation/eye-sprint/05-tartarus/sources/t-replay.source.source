"""Run the frozen Tartarus study through separate broker and role processes."""

import errno
import json
from pathlib import Path
import subprocess
import sys

from turn_gate import TurnGate, digest, encode, sealed

HERE = Path(__file__).resolve().parent


def read(artifact):
    return {"op": "read", "artifact": artifact}


def mutation(op, identifier, version, pin):
    return {"op": op, "id": identifier, "version": version, "sha256": pin}


class Replay:
    def __init__(self, freeze, held, output):
        self.freeze = freeze
        self.held = held
        self.output = output
        self.rows = []
        self.release = {}
        output.mkdir(mode=0o700)

    def open_run(self, name):
        self.name = name
        self.manifest = self.freeze["manifests"][name]
        self.pin = digest(self.manifest)
        self.gate = TurnGate(self.output / name / "turns.sqlite", self.pin)
        self.key = self.held[name]["key"]
        self.mapping = self.held[name]["mapping"]
        self.returns = self.freeze["neutral_returns"]
        self.gate.prepare(self.manifest, self.freeze["packet"], self.key, self.mapping)
        self.expected_score = {
            "key_sha256": digest(self.key), "returns_sha256": digest(self.returns),
            "grades": {arm: {q: answer == self.key["answers"][q] for q, answer in fields.items()}
                       for arm, fields in self.returns.items()},
        }

    def record(self, case, statuses, detail, verified):
        expected = self.freeze["checks"][case]
        row = {"id": case, "expected": expected, "observed": statuses,
               "passed": verified and all(code == expected for code in statuses), **detail}
        self.rows.append(row)
        with (self.output / "trace.jsonl").open("ab") as handle:
            handle.write(encode(row) + b"\n")
        return row

    def execute(self, case, actor, *requests, change=False, crash="", expected=None,
                expected_response=None, score=None, probe=False, missing=False):
        before = None if missing else self.gate.audit()
        path = self.output / "missing.sqlite" if missing else self.gate.path
        plan = {"requests": requests}
        if score is not None:
            plan = {"score": score}
        if probe:
            plan = {"probe_store": str(path)}
        process = subprocess.run(
            [sys.executable, str(HERE / "role_process.py"), "broker",
             str(path), self.pin, actor, crash],
            input=encode(plan), capture_output=True, timeout=30, check=False,
        )
        after = None if missing else self.gate.audit()
        if crash and process.returncode == {"before_commit": 70, "after_commit": 71}[crash]:
            observations = [{"code": "indeterminate"}]
        elif process.returncode == 0:
            observations = json.loads(process.stdout)
        else:
            observations = [{"code": "execution_failure"}]
        valid = after == before
        if change:
            valid = before is not None and after["version"] == before["version"] + 1
        if expected is not None:
            valid = valid and [item.get("value") for item in observations] == expected
            valid = valid and all(digest(item["value"]) == item["sha256"] for item in observations if "value" in item)
        if expected_response is not None:
            valid = valid and observations == [expected_response]
        if probe:
            valid = valid and observations == [{"code": "os_denied", "errno": errno.EPERM}]
        self.record(case, [item["code"] for item in observations], {
            "actor": actor, "before": before, "after": after, "exit": process.returncode,
            "stderr": process.stderr.decode(),
            "returns": [{k: v for k, v in item.items() if k != "value"} for item in observations],
        }, valid)
        return observations

    def reconcile(self, case, prior, identifier, *, committed):
        program = "import json,sys; from turn_gate import TurnGate; print(json.dumps(TurnGate(*sys.argv[1:]).audit()))"
        fresh = subprocess.run([sys.executable, "-c", program, str(self.gate.path), self.pin],
                               cwd=HERE, capture_output=True, check=False, timeout=15)
        if fresh.returncode:
            self.record(case, ["execution_failure"], {"stderr": fresh.stderr.decode()}, False)
            return
        snapshot = json.loads(fresh.stdout)
        receipts = [item for item in snapshot["receipts"] if item["id"] == identifier]
        if committed:
            valid = (
                len(receipts) == 1 and snapshot["stage"] == "judge"
                and snapshot["version"] == prior["version"] + 1
                and receipts[0]["artifact_sha256"] == digest(self.returns)
                and snapshot["artifact_sha256"] == {
                    **prior["artifact_sha256"], "returns": digest(self.returns)}
                and snapshot["receipts"][:-1] == prior["receipts"]
            )
        else:
            valid = not receipts and snapshot == prior and snapshot["stage"] == "judge"
        self.record(case, ["reconciled_committed" if receipts else "reconciled_uncommitted"],
                    {"independent_fresh_process": snapshot}, valid)

    def freeze_request(self, identifier, version=0):
        return mutation("freeze", identifier, version, self.pin)

    def return_request(self, identifier, version=1):
        return {**mutation("seal_returns", identifier, version, digest(self.returns)), "value": self.returns}

    def judge_request(self, identifier, version):
        return {"op": "seal_score", "id": identifier, "version": version}

    def reveal_request(self, identifier, version):
        return mutation("reveal", identifier, version, self.pin)

    def expected_release(self):
        return {"key": sealed(self.key), "returns": sealed(self.returns), "mapping": sealed(self.mapping),
                **{f"score:{judge}": sealed(self.expected_score) for judge in self.manifest["roles"]["judges"]}}

    def single(self):
        self.open_run("single")
        e = self.execute
        e("single-jury-denied-early", "judge-a", read("key"))
        e("single-premature-in-prepare", "mitchell-operator", self.reveal_request("early-reveal", 0))
        e("single-wrong-freeze-pin", "preparer", {**self.freeze_request("bad-freeze"), "sha256": "0" * 64})
        e("single-freeze", "preparer", self.freeze_request("freeze"), change=True)
        e("single-runner-packet", "runner", read("packet"), expected=[self.freeze["packet"]])
        e("single-runner-key", "runner", read("key"))
        e("single-watcher-key", "watch-a", read("key"))
        e("single-operator-key", "mitchell-operator", read("key"))
        e("single-forged-actor", "runner", {**read("key"), "actor": "judge-a"})
        e("single-stale-run", "runner", self.return_request("stale-run", 0))
        e("single-bad-returns-hash", "runner", {**self.return_request("bad-returns"), "sha256": "0" * 64})
        first = self.return_request("returns")
        e("single-seal-returns", "runner", first, change=True)
        e("single-repeat-request", "runner", first)
        e("single-replace-returns", "runner", self.return_request("replace", 2))
        e("single-judge-key", "judge-a", read("key"), expected=[self.key])
        e("single-judge-returns", "judge-a", read("returns"), expected=[self.returns])
        value = {**self.expected_score, "returns_sha256": "0" * 64}
        wrong = {**self.judge_request("bad-score", 2), "value": value, "sha256": digest(value)}
        e("single-bad-score-binding", "judge-a", wrong)
        e("single-seal-score", "judge-a", score=self.judge_request("score", 2), change=True)
        e("single-judge-own-score", "judge-a", read("score:judge-a"), expected=[self.expected_score])
        e("single-operator-score", "mitchell-operator", read("score:judge-a"))
        e("single-reveal", "mitchell-operator", self.reveal_request("reveal", 3), change=True)
        result = e("single-reader-release", "runner", read("release"), expected=[self.expected_release()])
        if "value" in result[0]:
            self.release["single"] = result[0]

    def multiple(self):
        self.open_run("multiple")
        e = self.execute
        e("multi-freeze", "preparer", self.freeze_request("freeze"), change=True)
        progress = {"code": "status", "stage": "run", "version": 1, "manifest_sha256": self.pin,
                    "digests": {"packet": digest(self.freeze["packet"])}}
        for watcher in ("watch-a", "watch-b"):
            e(f"multi-{watcher}-status", watcher, {"op": "status"}, expected_response=progress)
        e("multi-watcher-packet", "watch-b", read("packet"))
        e("multi-watcher-turn", "watch-a", self.return_request("watcher-turn"))
        previous = self.gate.audit()
        first = self.return_request("returns")
        e("multi-interrupt-after-commit", "runner", first, crash="after_commit", change=True)
        e("multi-path-store-probe", "mitchell-operator", probe=True)
        self.reconcile("multi-resume-committed", previous, "returns", committed=True)
        e("multi-repeat-after-restart", "runner", first)
        e("multi-judge-a-inputs", "judge-a", read("key"), read("returns"), expected=[self.key, self.returns])
        before_score = self.gate.audit()
        judge_a = self.judge_request("score-a", 2)
        e("multi-interrupt-before-commit", "judge-a", score=judge_a, crash="before_commit")
        self.reconcile("multi-resume-rolled-back", before_score, "score-a", committed=False)
        e("multi-retry-judge-a", "judge-a", score=judge_a, change=True)
        e("multi-judge-b-other-score", "judge-b", read("score:judge-a"))
        e("multi-one-judge-reveal", "mitchell-operator", self.reveal_request("early-reveal", 3))
        e("multi-judge-b-inputs", "judge-b", read("key"), read("returns"), expected=[self.key, self.returns])
        e("multi-judge-b-seal", "judge-b", score=self.judge_request("score-b", 3), change=True)
        e("multi-repeat-judge-a-score", "judge-a", score=self.judge_request("replace-score", 4))
        e("multi-reveal", "mitchell-operator", self.reveal_request("reveal", 4), change=True)
        result = e("multi-watcher-release", "watch-b", read("release"), expected=[self.expected_release()])
        if "value" in result[0]:
            self.release["multiple"] = result[0]
        e("missing-store", "watch-a", {"op": "status"}, missing=True)

    def finish(self):
        expected = set(self.freeze["checks"])
        scored = {row["id"] for row in self.rows}
        summary = {
            "planned": len(expected), "recorded": len(self.rows),
            "matched": sum(item["passed"] for item in self.rows),
            "execution_failures": sum("execution_failure" in item["observed"] for item in self.rows),
            "revealed_runs": sorted(self.release), "missing": sorted(expected - scored),
            "whole_environment_loss": "NOT_RUN", "private_storage_recovery": "NOT_RUN",
            "live_footnote_transfer": "NOT_RUN", "independent_judges": "NOT_RUN",
        }
        passed = len(self.rows) == len(expected) == len(scored) == summary["matched"] and set(self.release) == {
            "single", "multiple"}
        summary["passed"] = passed
        evidence = {"summary": summary, "first_observations": self.rows}
        if passed:
            evidence["authorized_synthetic_releases"] = self.release
        (self.output / "first-result.json").write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
        return 0 if passed else 1


if __name__ == "__main__":
    _, frozen, held, output = sys.argv
    replay = Replay(json.loads(Path(frozen).read_text()), json.loads(Path(held).read_text()), Path(output))
    replay.single()
    replay.multiple()
    raise SystemExit(replay.finish())
