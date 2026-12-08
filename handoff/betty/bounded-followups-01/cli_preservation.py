"""Compare raw CLI bytes and codes on the original base and tested candidate."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from exercise import fixtures


def main(baseline, candidate, result):
    cases = (
        ('explicit', 'quay', 'When does Morrow Quay open?', (), 0),
        ('weekday-explicit', 'quay', 'When does Morrow Quay open on Sundays?', (), 0),
        ('stateless-fragment', 'quay', 'And on Sundays?', (), 2),
        ('conflict', 'conflict', 'When does Morrow Quay open on Sundays?', (), 2),
        ('invalid', 'quay', 'When does Morrow Quay open?', ('--max-passages', '0'), 2),
    )
    saved = []
    with TemporaryDirectory(prefix="bf-cli-") as temp:
        paths = {name: Path(temp) / name for name in ("quay", "conflict")}
        for kind, path in paths.items():
            fixtures(path, kind)
        for case, kind, question, extra, expected in cases:
            for view, flags in (("default", ()), ("verbose", ("--verbose",)), ("json", ("--json",))):
                argv = [sys.executable, "-B", "-m", "mplpb_answers", "ask",
                        str(paths[kind]), question, *extra, *flags]
                raw = {}
                for name, cwd in (("baseline", baseline), ("candidate", candidate)):
                    proc = subprocess.run(argv, cwd=cwd, capture_output=True, timeout=20)
                    raw[name] = {"stdout": proc.stdout.decode(), "stderr": proc.stderr.decode(),
                                 "status": proc.returncode}
                saved.append({"case": case, "view": view, "command": argv,
                              "match": raw["baseline"] == raw["candidate"],
                              "expected_status": expected, "results": raw})
    Path(result).write_text(json.dumps(saved, indent=2) + "\n")
    passed = sum(row["match"] and row["expected_status"] == row["results"]["candidate"]["status"] for row in saved)
    print(f"CLI byte and exit checks {passed}/{len(saved)}")
    return passed != len(saved)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
