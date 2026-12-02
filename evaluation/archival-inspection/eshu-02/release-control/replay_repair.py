"""Reuse the frozen pair and scorer with explicitly pinned repair artifacts."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--runtime-pin", required=True, type=Path)
    args, replay_args = parser.parse_known_args()
    runtime = json.loads(args.runtime_pin.read_bytes())
    spec = importlib.util.spec_from_file_location("eshu_frozen_replay", HERE / "replay.py")
    trial = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(trial)
    for key in ("runtime_archive_sha256", "chromium_html_sha256"):
        trial.FREEZE[key] = runtime[key]
    sys.argv[1:] = replay_args
    trial.main()


if __name__ == "__main__":
    main()
