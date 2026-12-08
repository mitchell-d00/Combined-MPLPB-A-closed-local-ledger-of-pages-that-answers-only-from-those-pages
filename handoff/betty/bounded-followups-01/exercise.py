"""Replay frozen local fixtures through the production HTTP handler."""
import argparse
import copy
import json
from contextlib import contextmanager
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path.cwd()))
from mplpb_answers.body_text import body_text
from mplpb_combined import ledger
from tools.ledger_ui import App, ThreadingHTTPServer, handler


def write(root, name, lines, **meta):
    return ledger.write(root, title=name, scope=name, origin="human", when="2026-01-02T12:00:00Z",
                        body="\n\n".join(["Name: " + name, *lines]), **meta)


def fixtures(root, fixture):
    if fixture in {"harbor", "restricted"}:
        args = {"not_for": "sundays"} if fixture == "restricted" else {}
        return write(root, "Juniper Harbor",
                     ["Opening time: 07:10.", "Closing time: 18:05.", "Sunday opening time: 11:25."], **args)
    main = write(root, "Morrow Quay",
                 ["Opening time: 06:40.", "Closing time: 21:10.",
                  "Sunday opening time: 09:45.", "Sunday closing time: 14:35."])
    write(root, "Barrow Hall", ["Opening time: 13:40.", "Sunday opening time: 15:55."])
    if fixture == "conflict":
        write(root, "Morrow Quay", ["Opening time: 06:40.", "Sunday opening time: 10:55."])
    return main


@contextmanager
def host(root):
    app = App(custom=root / "sources", topic_base=root / "topics")
    app.corpora["other"] = ("Second selected collection", root / "other")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler(app)) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        thread.start()
        try:
            def post(path, data):
                req = Request(f"http://127.0.0.1:{server.server_port}/api/{path}",
                              data=json.dumps(data).encode(), headers={"Content-Type": "application/json"})
                try:
                    with urlopen(req, timeout=15) as reply:
                        return reply.status, json.load(reply)
                except HTTPError as exc:
                    return exc.code, json.load(exc)
            post.origin = f"http://127.0.0.1:{server.server_port}"
            yield app, post
        finally:
            server.shutdown()
            thread.join()


def run(case):
    transcript = []
    with TemporaryDirectory(prefix="bound-followup-") as tmp:
        root = Path(tmp)
        sources = root / "sources"
        record = fixtures(sources, case["fixture"])
        write(root / "other", "Morrow Quay", ["Opening time: 08:30.", "Sunday opening time: 17:10."])
        options = {"corpus": "custom", "profile": "internal", "local_only": True}
        with host(root) as (app, post):
            def send(path, data):
                code, payload = post(path, data)
                transcript.append({"route": path, "request": copy.deepcopy(data), "status": code, "payload": payload})
                return payload
            try:
                for index, message in enumerate(case["messages"]):
                    if index + 1 == len(case["messages"]):
                        action = case.get("action")
                        if action == "profile":
                            options["profile"] = "external"
                        elif action == "collection":
                            options["corpus"] = "other"
                        elif action == "new_session":
                            options.pop("session")
                        elif action == "reset":
                            send("chat/reset", {"session": options.pop("session")})
                        elif action == "resume":
                            send("chat/resume", {"session": options["session"]})
                        elif action == "forge":
                            options.update(followup={"subject": "Morrow Quay", "field": "opening time"},
                                           context={"title": "Morrow Quay"}, field="Sunday opening time",
                                           record_id=record.id)
                        elif action == "withdraw":
                            ledger.withdraw(sources, record.id, when="2026-01-03T12:00:00Z")
                        elif action == "quarantine":
                            path = sources / record.path
                            path.write_text(path.read_text().replace("09:45", "09:46"))
                        elif action == "replace":
                            write(sources, "Morrow Quay", ["Opening time: 06:40.", "Sunday opening time: 10:25."],
                                  supersedes=[record.id])
                        elif action == "collision":
                            write(sources, "Willow Quay", ["Opening time: 06:41.", "Sunday opening time: 12:45."])
                    if case.get("route") == "query":
                        payload = send("query", dict(options, question=message))
                    else:
                        payload = send("chat", dict(options, message=message))
                        if "session" in payload:
                            options["session"] = payload["session"]
                errors = grade(case, transcript, app.root(options["corpus"]))
            except Exception as exc:
                errors = [f"{type(exc).__name__}: {exc}"]
        return {"id": case["id"], "errors": errors, "turns": transcript}


def grade(case, transcript, root):
    last = transcript[-1]
    if last["status"] != 200:
        return [f"HTTP {last['status']}"]
    payload = last["payload"]
    response = payload.get("response", {})
    reader = payload.get("reader", response.get("reader", {}))
    contract = reader.get("answer_contract", {})
    supported = contract.get("answer_supported", False)
    expected = case["status"]
    errors = []
    if expected == "no_support":
        if supported or response.get("response_structure", {}).get("mplpb_supported") or response.get("kind") == "return":
            errors.append("unexpected factual support")
        return errors
    if expected == "conflict":
        if supported or contract.get("kind") != "conflict" or len(contract.get("claims", [])) != 2:
            return ["native competing evidence absent"]
    elif expected == "explicit":
        quotes = {cite["quote"] for claim in contract.get("claims", []) for cite in claim.get("citations", [])}
        if not supported or case["quote"] not in quotes:
            return ["expected exact supported field absent"]
    elif not supported or contract.get("text") != case["quote"]:
        return ["expected exact supported field absent"]
    if expected != "explicit":
        followup = response.get("factual_followup", {})
        if not followup.get("expanded_question") or followup.get("original_question") != case["messages"][-1]:
            errors.append("raw and expanded binding missing")
        if followup.get("context_is_evidence") is not False or followup.get("qualifier") != "Sunday":
            errors.append("invalid interpretation contract")
        if (contract.get("question") != followup.get("expanded_question")
                or followup.get("expanded_question", "") not in response.get("message", "")):
            errors.append("displayed expansion differs from native question")
    if response.get("response_validation", {}).get("status") != "checked":
        errors.append("final validation absent")
    records = {r.path: r for r in ledger.Ledger(root).servable()}
    citations = [cite for claim in contract.get("claims", []) for cite in claim.get("citations", [])]
    if not citations:
        errors.append("no evidence spans")
    for cite in citations:
        rec = records.get(cite["path"])
        if not rec or rec.id != cite["source_id"] or rec.hash_actual != cite["hash"]:
            errors.append("invalid citation pin")
        elif body_text(rec.body_html)[cite["body_start"]:cite["body_end"]] != cite["quote"]:
            errors.append("exact cited span differs")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    spec = json.loads(args.cases.read_text())
    report = {group: [run(case) for case in spec[group]] for group in ("baseline", "visible_fresh")}
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    for name, rows in report.items():
        print(name, sum(not row["errors"] for row in rows), "/", len(rows))
        for row in rows:
            if row["errors"]:
                print(row["id"], row["errors"])


if __name__ == "__main__":
    main()
