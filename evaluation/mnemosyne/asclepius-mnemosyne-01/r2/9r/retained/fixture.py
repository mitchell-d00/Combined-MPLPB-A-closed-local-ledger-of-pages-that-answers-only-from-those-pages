"""Create a disposable Git snapshot and independently pin its source contract."""
import json
import os
import subprocess
from pathlib import Path

from gate import digest


def load(path):
    return json.loads(Path(path).read_text())


def make(directory, fixture, missing):
    repository = directory / "source"
    repository.mkdir()
    env = dict(os.environ, GIT_AUTHOR_NAME="Lab fixture", GIT_COMMITTER_NAME="Lab fixture",
               GIT_AUTHOR_EMAIL="fixture@example.invalid", GIT_COMMITTER_EMAIL="fixture@example.invalid",
               GIT_AUTHOR_DATE="2026-12-02T10:00:00Z", GIT_COMMITTER_DATE="2026-12-02T10:00:00Z")

    def git(*args):
        return subprocess.check_output(["git", "-C", str(repository), "-c", "commit.gpgsign=false", *args],
                                       env=env).decode().strip()

    def write(path, content):
        target = repository / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)

    git("init", "-q", "-b", "main")
    for record in fixture["records"].values():
        write(record["path"], record["text"] + "\n")
    receipt = fixture["receipt"]
    write(receipt["path"], receipt["text"])
    git("add", ".")
    git("commit", "-qm", fixture["seed"])
    positive = git("rev-parse", "HEAD")
    records = {key: {**{k: v for k, v in record.items() if k != "text"},
                     "revision": positive, "sha256": digest((record["text"] + "\n").encode())}
               for key, record in fixture["records"].items()}
    if missing:
        task = next(record for record in records.values() if record["role"] == "task")
        git("rm", "-q", task["path"])
        git("commit", "--amend", "-qm", fixture["seed"] + " (task omitted)")
        git("reflog", "expire", "--expire=now", "--all")
        git("prune", "--expire=now")
        for record in records.values():
            if record["role"] != "task":
                record["revision"] = git("rev-parse", "HEAD")
    head = git("rev-parse", "HEAD")
    return repository, {**fixture["contract"], "head": head, "records": records,
                        "max_actions": fixture["max_actions"],
                        "receipt": {"path": receipt["path"], "revision": head,
                                    "sha256": digest(receipt["text"].encode())}}
