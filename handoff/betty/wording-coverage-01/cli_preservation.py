"""Replay existing CLI contracts, checking the sole expected provenance update."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from exercise import fixtures


def expected_with_candidate_pin(text, old_pin, new_pin):
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return text
    for section in ("answer_contract", "answer_support"):
        entries = payload.get(section, {}).get("code_sha256", {})
        if "conversation_rewrite.py" in entries:
            assert entries["conversation_rewrite.py"] == old_pin
            entries["conversation_rewrite.py"] = new_pin
    return payload


def main(base, candidate, output):
    source = Path("mplpb_answers/conversation_rewrite.py")
    old_pin, new_pin = [hashlib.sha256((root / source).read_bytes()).hexdigest() for root in (base, candidate)]
    rows = []
    cases = [
        ("existing-open", "main", "What time does Juniper Hall open?", [], 0),
        ("existing-sunday", "main", "When does Juniper Hall open on Sundays?", [], 0),
        ("stateless-fragment", "main", "And on Sundays?", [], 2),
        ("unsupported-qualifier", "main", "When does Juniper Hall open tomorrow?", [], 2),
        ("invalid", "main", "What time does Juniper Hall open?", ["--max-passages", "0"], 2),
    ]
    with TemporaryDirectory(prefix="wording-cli-") as tmp:
        root = Path(tmp) / "corpus"
        fixtures(root, "main")
        for name, _, question, extra, expected in cases:
            for presentation, flags in (("default", []), ("verbose", ["--verbose"]), ("json", ["--json"])):
                argv = [sys.executable, "-B", "-m", "mplpb_answers", "ask", str(root), question, *extra, *flags]
                executions = {}
                for stage, cwd in (("base", base), ("candidate", candidate)):
                    result = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=20)
                    executions[stage] = {"stdout": result.stdout, "stderr": result.stderr, "status": result.returncode}
                first, second = executions["base"], executions["candidate"]
                same_content = first["stdout"] == second["stdout"]
                if flags == ["--json"]:
                    wanted = expected_with_candidate_pin(first["stdout"], old_pin, new_pin)
                    if isinstance(wanted, dict):
                        same_content = wanted == json.loads(second["stdout"])
                match = same_content and first["stderr"] == second["stderr"] and first["status"] == second["status"] == expected
                rows.append({"id": name, "presentation": presentation, "argv": argv, "match": match, "results": executions})
    output.write_text(json.dumps({"old_pin": old_pin, "new_pin": new_pin, "results": rows}, indent=2) + "\n")
    count = sum(row["match"] for row in rows)
    print(f"CLI preservation {count}/{len(rows)}")
    return count != len(rows)


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    for name in ("base", "candidate", "output"):
        cli.add_argument(name, type=Path)
    args = cli.parse_args()
    sys.exit(main(args.base, args.candidate, args.output))
