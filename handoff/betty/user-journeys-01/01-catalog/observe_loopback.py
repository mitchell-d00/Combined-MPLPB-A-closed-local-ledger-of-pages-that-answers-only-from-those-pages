"""Read the public discovery route, then open the pinned calculator in Chromium."""
from datetime import datetime, timezone
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import sys
from threading import Thread
from urllib.request import urlopen

from playwright.sync_api import sync_playwright

this = Path(__file__).resolve().parent
plan = json.loads((this / "PLAN.json").read_text())["inputs"]
inputs, output = (Path(arg).resolve() for arg in sys.argv[1:3])
output.mkdir(exist_ok=False)
observations = {}

def get_json(name, url):
    started = datetime.now(timezone.utc)
    with urlopen(url, timeout=25) as response:
        raw = response.read(2_000_001)
        assert len(raw) <= 2_000_000
        observations[name] = {
            "url": url, "resolved_url": response.url, "status": response.status,
            "started_utc": started.isoformat(),
            "observed_utc": datetime.now(timezone.utc).isoformat(),
            "bytes": len(raw), "sha256": sha256(raw).hexdigest(),
        }
    (output / f"{name}.json").write_bytes(raw)
    (output / "transport.json").write_text(json.dumps(observations, indent=2) + "\n")
    return json.loads(raw)

def calculator(catalog):
    return next(row for row in catalog["projects"] if row["slug"] == "mitchell-tech")

live_catalog = get_json("live-catalog", plan["catalog_live"])
listed = calculator(live_catalog)
live_project = get_json("live-project", listed["api_url"])
project = live_project.get("project", live_project)
assert project["slug"] == listed["slug"]
assert listed["api_url"] == plan["project_live"]
recorded = calculator(json.loads((inputs / "NABU-CATALOG.json").read_text()))
expected_repo = "https://github.com/" + plan["external_repository"]
assert expected_repo in [link["url"] for link in project["links"]]
assert any(entry["revision"] == plan["external_pin"] for entry in recorded["archive"])
repo_endpoint = "https://api.github.com/repos/" + plan["external_repository"]
repository = get_json("repository", repo_endpoint)
current = get_json("repository-current-head", repo_endpoint + "/commits/" + repository["default_branch"])
source = inputs / "index.html"
assert sha256(source.read_bytes()).hexdigest() == plan["index_SHA256"]
summary = {
    "catalog_as_of": live_catalog["as_of"], "catalog_candidate": listed["dual_label"],
    "listed_revisions": [entry["revision"] for entry in project["archive"]],
    "selected_pin": plan["external_pin"], "observed_default_head": current["sha"],
    "documented_prerequisite": "Downloaded index.html and a browser supporting Blob workers",
    "operator_decision": "Selected the calculator for the explicit scientific calculation need.",
    "contrast_decision": "Unresolved. The requested cross-device synchronization needs a transport; the documented calculator runs locally.",
    "inspected_files": ["NABU-CATALOG.json", "README.md", "JAVASCRIPT-API.md", "index.html", "LICENSE"],
}
(output / "discovery.json").write_text(json.dumps(summary, indent=2) + "\n")
class PinnedPage(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/index.html":
            self.send_error(404)
            return
        raw = source.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

with ThreadingHTTPServer(("127.0.0.1", 0), PinnedPage) as server:
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    page_url = f"http://127.0.0.1:{server.server_port}/index.html"
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path="/usr/bin/chromium")
            context = browser.new_context()
            context.route("**/*", lambda route: route.continue_() if route.request.url == page_url else route.abort())
            page = context.new_page()
            network = []
            errors = []
            page.on("request", lambda request: network.append(request.url))
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(page_url, wait_until="load", timeout=15_000)
            page.wait_for_function("typeof window.MitchellTech?.calculate === 'function'", timeout=10_000)
            context.set_offline(True)
            result = page.evaluate(
                "(expression) => ({version: MitchellTech.version, result: MitchellTech.calculate(expression), title: document.title, online: navigator.onLine})",
                plan["math"],
            )
            result.update(network=network, page_errors=errors, browser_version=browser.version, transport="loopback setup, offline operation")
            (output / "browser.json").write_text(json.dumps(result, indent=2) + "\n")
            browser.close()
    finally:
        server.shutdown()
        thread.join()
assert result["result"]["ok"] is True and result["result"]["value"] == plan["expected_number"], result
assert result["online"] is False and not errors and network == [page_url], result
assert sha256(source.read_bytes()).hexdigest() == plan["index_SHA256"]
print(json.dumps({"browser_result": result, "discovery": summary}, indent=2))
