"""Host-bound local Tartarus endpoints for one reviewer or judge per store."""

import argparse
import base64
from hashlib import sha256
import json
import os
from pathlib import Path
import socket
import socketserver
import sys

# Reuse the released lab gate. The transport chooses the actor.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "comparative-tests" / "tartarus-01"))
from turn_gate import TurnGate, digest, encode


def write_once(path, contents):
    try:
        with path.open("xb") as out:
            out.write(contents)
            out.flush()
            os.fsync(out.fileno())
    except FileExistsError:
        if path.read_bytes() != contents:
            raise ValueError("Existing receipt bytes differ")


def read_json(path):
    return json.loads(path.read_bytes())


def dispatch_endpoint(spec, request):
    endpoint = Path(spec["endpoint"])
    gate = TurnGate(spec["database"], spec["pin"])
    actor = spec["actor"]
    status = gate.dispatch(actor, {"op": "status"})
    if status["code"] != "status":
        return status
    op = request.get("op")
    claim_file = endpoint.parent / "claim.json"
    if op == "claim" and set(request) == {"op"}:
        artifact = "packet" if actor == "runner" else "key"
        token = gate.dispatch(actor, {"op": "read", "artifact": artifact})
        if token["code"] != "read":
            return token
        archive = Path(spec["archive"]).read_bytes()
        if sha256(archive).hexdigest() != token["value"]["archive_sha256"]:
            return {"code": "digest_mismatch"}
        receipt = {"manifest_sha256": spec["pin"], "archive_sha256": sha256(archive).hexdigest(),
                   "artifact_sha256": token["sha256"], "action": "claim"}
        write_once(claim_file, encode(receipt))
        return {"code": "claimed", "receipt": receipt,
                "archive": base64.b64encode(archive).decode("ascii")}
    if op == "resume" and set(request) == {"op"}:
        if not claim_file.exists():
            return {"code": "claim_required", **{k: status[k] for k in ("stage", "version")}}
        audit = gate.audit()
        action = "seal_returns" if actor == "runner" else "seal_score"
        receipts = [row for row in audit["receipts"] if row["action"] == action and row["actor"] == actor]
        return {"code": "resume", "claim": read_json(claim_file), "sealed": receipts,
                **{k: status[k] for k in ("stage", "version")}}
    if op != "submit" or set(request) != {"op", "bytes", "sha256", "archive_sha256"}:
        return {"code": "invalid_request"}
    if not claim_file.exists() or read_json(claim_file)["archive_sha256"] != request["archive_sha256"]:
        return {"code": "claim_required"}
    raw = base64.b64decode(request["bytes"], validate=True)
    if sha256(raw).hexdigest() != request["sha256"]:
        return {"code": "digest_mismatch"}
    value = json.loads(raw)
    if actor == "runner":
        rows = value["rows"]
        if len(rows) != len(spec["questions"]) or {row["case"] for row in rows} != set(spec["questions"]):
            return {"code": "invalid_artifact"}
        artifact = {"retained": {row["case"]: encode(row).decode() for row in rows}}
        seal = "seal_returns"
    else:
        if value["run_id"] != spec["run_id"] or value["judge_id"] != actor:
            return {"code": "binding_mismatch"}
        artifact = {"grades": value["grades"], "key_sha256": spec["pins"]["key"],
                    "returns_sha256": status["digests"]["returns"]}
        seal = "seal_score"
    # Bind the original delivered bytes before commit. A missing acknowledgment
    # can be reconciled from the same content and the persisted gate receipt.
    raw_pin = request["sha256"]
    prior = endpoint.parent / (raw_pin + ".submitted")
    write_once(prior, raw)
    response = gate.dispatch(actor, {"op": seal, "version": status["version"],
                                     "id": "first-" + raw_pin, "value": artifact,
                                     "sha256": digest(artifact)})
    return {**response, "content_sha256": raw_pin}


class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        try:
            raw = self.rfile.readline(1_000_001)
            if len(raw) > 1_000_000:
                raise ValueError("Request too large")
            response = dispatch_endpoint(self.server.spec, json.loads(raw))
        except (OSError, KeyError, TypeError, ValueError):
            response = {"code": "invalid_request_or_unavailable"}
        self.wfile.write(encode(response) + b"\n")


def serve(config):
    for name in ("endpoint", "database", "pin", "actor", "archive"):
        if name not in config:
            raise ValueError("Incomplete transport config")
    endpoint = config["endpoint"]
    os.umask(0o077)
    if Path(endpoint).exists():
        raise ValueError("Endpoint already exists")
    with socketserver.UnixStreamServer(endpoint, Handler) as server:
        server.spec = config
        os.chmod(endpoint, 0o600)
        server.serve_forever()


def ask(endpoint, request):
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
        sock.settimeout(20)
        sock.connect(str(endpoint))
        sock.sendall(encode(request) + b"\n")
        with sock.makefile("rb") as stream:
            return json.loads(stream.readline())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="Private endpoint or trusted serve config")
    parser.add_argument("action", choices=("serve", "claim", "resume", "submit"))
    parser.add_argument("file", type=Path, nargs="?")
    parser.add_argument("--sha256")
    parser.add_argument("--archive-sha256")
    args = parser.parse_args()
    if args.action == "serve":
        serve(read_json(args.target))
        return
    request = {"op": args.action}
    if args.action == "submit":
        raw = args.file.read_bytes()
        if sha256(raw).hexdigest() != args.sha256:
            parser.error("Return SHA-256 mismatch")
        request.update(bytes=base64.b64encode(raw).decode("ascii"), sha256=args.sha256,
                       archive_sha256=args.archive_sha256)
    response = ask(args.target, request)
    if response["code"] == "claimed":
        archive = base64.b64decode(response.pop("archive"), validate=True)
        pin = sha256(archive).hexdigest()
        if pin != args.sha256 or pin != response["receipt"]["archive_sha256"]:
            parser.error("Claim SHA-256 does not match the assignment")
        write_once(args.file, archive)
    print(json.dumps(response, indent=2))
    return int(response["code"] not in {"claimed", "resume", "score_sealed", "returns_sealed"})


if __name__ == "__main__":
    raise SystemExit(main())
