"""Inventory the public text archive reviewers can search at one Git revision."""
import argparse
import json
from pathlib import Path
import subprocess

ENTRY = ("README.md", "HANDOFF.md", "docs/TEST_INDEX.md", "docs/OPEN_WORK.md",
         "docs/gremlin/README.md", "docs/chronos/README.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision")
    parser.add_argument("out", type=Path)
    parser.add_argument("--scope", choices=("discovery","recovery"), required=True)
    args = parser.parse_args()
    revision = subprocess.check_output(["git","rev-parse",f"{args.revision}^{{commit}}"],text=True).strip()
    raw = subprocess.check_output(["git","ls-tree","-rzl",revision])
    records = {}
    for row in filter(None,raw.split(b"\0")):
        meta, name = row.decode().split("\t",1)
        _, kind, blob, size = meta.split()
        roots = ("evaluation/","docs/recovery/") if args.scope=="discovery" else ("evaluation/","docs/","handoff/")
        if kind == "blob" and (name in ENTRY or name.endswith(".md") and name.startswith(roots)):
            records[name] = {"blob":blob, "bytes":int(size)}
    assert set(ENTRY) <= records.keys()
    archive = {"revision":revision,"scope":args.scope,"entry_points":ENTRY,
               "record_count":len(records),"record_bytes":sum(row["bytes"] for row in records.values()),
               "records":records}
    args.out.write_text(json.dumps(archive,ensure_ascii=False,indent=2)+"\n")
    print({k:archive[k] for k in ("revision","scope","record_count","record_bytes")})


if __name__ == "__main__":
    main()
