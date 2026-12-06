"""Observe a legal PGN review and illegal-PGN rejection in a real browser."""
from datetime import datetime, timezone
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
from threading import Thread
from urllib.request import urlopen
from playwright.sync_api import sync_playwright

here = Path(__file__).resolve().parent
plan = json.loads((here / "PLAN.json").read_text())
source, out = (Path(arg).resolve() for arg in sys.argv[1:3])
out.mkdir(mode=0o700)
page_bytes = (source / "index.html").read_bytes()
assert sha256(page_bytes).hexdigest() == plan["html_hash"]
transport = {}

def fetch(name, url):
    with urlopen(url, timeout=25) as response:
        raw = response.read(300_001)
        assert len(raw) <= 300_000
        transport[name] = {
            "url": url, "resolved": response.url, "status": response.status,
            "observed_at": datetime.now(timezone.utc).isoformat(),
            "sha256": sha256(raw).hexdigest(), "bytes": len(raw),
        }
    (out / f"{name}.json").write_bytes(raw)
    (out / "transport.json").write_text(json.dumps(transport, indent=2) + "\n")
    return json.loads(raw)

catalog = fetch("catalog", plan["catalog"])
project = catalog.get("project", catalog)
assert project["slug"] == "mitchell-chess"
assert "https://github.com/" + plan["repo"] in [link["url"] for link in project["links"]]
assert any(entry["revision"] == plan["source_commit"] for entry in project["archive"])
repository = fetch("repository", "https://api.github.com/repos/" + plan["repo"])
head = fetch("default-branch-head", "https://api.github.com/repos/" + plan["repo"] + "/commits/" + repository["default_branch"])
(out / "pin.json").write_text(json.dumps({"pinned": plan["source_commit"], "observed": head["sha"], "drift": head["sha"] != plan["source_commit"]}, indent=2) + "\n")

class PinnedPage(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/index.html":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page_bytes)))
        self.end_headers()
        self.wfile.write(page_bytes)

def snapshot(page):
    return page.evaluate("""() => ({
        fen: curFen(), move_list: Array.from(document.querySelectorAll('#moves button[data-i]'), b => b.textContent.trim()),
        board: Object.fromEntries(Array.from(document.querySelectorAll('#board [data-sq]'), square =>
            [square.dataset.sq, square.getAttribute('aria-label')])),
        review: G.review, thinking: G.thinking, clock: G.clock, plies: G.moves.length,
        status: document.querySelector('#status').textContent.trim(),
        record_visible: !document.querySelector('#recordBox').hidden
    })""")

def enter_pgn(page, pgn):
    page.locator("#importBtn").click()
    page.locator("#importFormat").select_option("pgn")
    page.locator("#importText").fill(pgn)
    page.locator("#importLoad").click()

inputs = plan["inputs"]
with ThreadingHTTPServer(("127.0.0.1", 0), PinnedPage) as server:
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{server.server_port}/index.html"
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path="/usr/bin/chromium")
            context = browser.new_context(viewport={"width": 1250, "height": 900})
            context.route("**/*", lambda route: route.continue_() if route.request.url == url else route.abort())
            page = context.new_page()
            requests, errors, workers = [], [], []
            context.on("request", lambda request: requests.append(request.url))
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("worker", lambda worker: workers.append(worker.url))
            page.goto(url, wait_until="load", timeout=15_000)
            page.locator("#board [data-sq=e2]").wait_for(timeout=10_000)
            context.set_offline(True)
            enter_pgn(page, inputs["valid_pgn"])
            page.locator("#ov").wait_for(state="hidden", timeout=10_000)
            accepted = snapshot(page)
            (out / "accepted.json").write_text(json.dumps(accepted, indent=2) + "\n")
            page.screenshot(path=out / "accepted.png")
            enter_pgn(page, inputs["invalid_pgn"])
            page.locator("#importError").wait_for(state="visible", timeout=10_000)
            error_text = page.locator("#importError").inner_text()
            after = snapshot(page)
            result = {"validated": accepted, "after_invalid": after, "error": error_text,
                      "online": page.evaluate("navigator.onLine"), "workers": workers, "requests": requests,
                      "browser": browser.version, "page_errors": errors}
            (out / "browser.json").write_text(json.dumps(result, indent=2) + "\n")
            page.screenshot(path=out / "rejected.png")
            browser.close()
    finally:
        server.shutdown()
        thread.join()
assert accepted["fen"] == inputs["expected_fen"], accepted["fen"]
assert accepted["plies"] == 3 and len(accepted["board"]) == 64
assert accepted["move_list"] == ["c4", "e5", "Nc3"]
assert all(accepted["board"][square] == label for square, label in inputs["board"].items())
assert accepted["record_visible"] and accepted["review"] and not accepted["thinking"] and accepted["clock"] is None
assert after == accepted and "Nc7" in error_text
assert not result["online"] and not errors and requests == [url] and any(url.startswith("blob:") for url in workers)
assert sha256((source / "index.html").read_bytes()).hexdigest() == plan["html_hash"]
print(json.dumps({"fen": accepted["fen"], "moves": accepted["move_list"], "rejection": error_text, "unchanged": after == accepted}, indent=2))
