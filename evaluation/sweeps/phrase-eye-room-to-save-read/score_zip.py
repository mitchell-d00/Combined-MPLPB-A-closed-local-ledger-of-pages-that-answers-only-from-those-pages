"""Pack or verify the score-only return ZIP for a Blind Tartarus turn."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

LIMIT = 2_000_000


def checked_bytes(path, expected):
    with path.open("rb") as stream:
        raw = stream.read(LIMIT + 1)
    if len(raw) > LIMIT or pin(raw) != expected:
        raise ValueError(f"Archive size or SHA-256 differs: {path.name}")
    return raw


def pin(raw):
    return sha256(raw).hexdigest()


def read_zip(raw, expected_names=None):
    with ZipFile(BytesIO(raw)) as archive:
        files = archive.infolist()
        names = {member.filename for member in files}
        if (len(names) != len(files) or sum(member.file_size for member in files) > LIMIT
                or (expected_names is not None and names != expected_names)):
            raise ValueError("Unexpected archive members or sizes")
        return {name: archive.read(name) for name in names}


def judge_template(path, expected):
    files = read_zip(checked_bytes(path, expected))
    manifest = json.loads(files["manifest.json"])
    bindings = manifest["inputs_sha256"]
    if set(files) != {*bindings, "manifest.json", "SHA256SUMS"}:
        raise ValueError("Judge archive manifest membership differs")
    checksums = dict(line.split("  ", 1)[::-1] for line in files["SHA256SUMS"].decode().splitlines())
    if checksums != {**bindings, "manifest.json": pin(files["manifest.json"])}:
        raise ValueError("Judge archive checksum list differs")
    if any(pin(files[name]) != checksum for name, checksum in checksums.items()):
        raise ValueError("Judge archive member checksum differs")
    template = json.loads(files["score-template.json"])
    if any(template[field] != manifest[field] for field in ("run_id", "judge_id")):
        raise ValueError("Judge archive template identity differs")
    return template


def score_manifest(raw, template, judge_sha):
    score = json.loads(raw)
    if (set(score) != {"run_id", "judge_id", "grades"} or
            any(score[field] != template[field] for field in ("run_id", "judge_id")) or
            score["grades"].keys() != template["grades"].keys()):
        raise ValueError("Score names a different run, judge or reviewer set")
    for label, grades in score["grades"].items():
        if grades.keys() != template["grades"][label].keys() or any(type(v) is not bool for v in grades.values()):
            raise ValueError("Every frozen case needs its exact Boolean grades")
    return {"run_id": score["run_id"], "judge_id": score["judge_id"],
            "judge_zip_sha256": judge_sha, "score_file_sha256": pin(raw)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("pack", "verify"))
    parser.add_argument("--judge-zip", type=Path, required=True)
    parser.add_argument("--judge-sha256", required=True)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--return-sha256")
    args = parser.parse_args()
    template = judge_template(args.judge_zip, args.judge_sha256)
    if args.action == "pack":
        raw = args.input.read_bytes()
        manifest = score_manifest(raw, template, args.judge_sha256)
        with ZipFile(args.output, "x", compression=ZIP_DEFLATED) as archive:
            archive.writestr("score.json", raw)
            archive.writestr("manifest.json", json.dumps(manifest, sort_keys=True) + "\n")
        print(json.dumps({"return_zip_sha256": pin(args.output.read_bytes()), **manifest}))
        return

    if not args.return_sha256:
        parser.error("--return-sha256 is required for verify")
    files = read_zip(checked_bytes(args.input, args.return_sha256), {"manifest.json", "score.json"})
    raw = files["score.json"]
    manifest = score_manifest(raw, template, args.judge_sha256)
    if json.loads(files["manifest.json"]) != manifest:
        raise ValueError("Return ZIP bindings differ")
    with args.output.open("xb") as score:
        score.write(raw)
    print(json.dumps({"return_zip_sha256": args.return_sha256, **manifest}))


if __name__ == "__main__":
    main()
