"""Exercise the pinned public calculator document through a real offline browser context."""
import ast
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
source, out = (Path(value).resolve() for value in sys.argv[1:3])
out.mkdir(mode=0o700)
payload = (source / "index.html").read_bytes()
assert sha256(payload).hexdigest() == plan["html_hash"]
observations = {}

def fetch(name, url):
    with urlopen(url, timeout=25) as response:
        raw = response.read(150_001)
        assert len(raw) <= 150_000
        observations[name] = {
            "url": url, "resolved": response.url, "status": response.status,
            "observed_at": datetime.now(timezone.utc).isoformat(),
            "sha256": sha256(raw).hexdigest(), "bytes": len(raw),
        }
    (out / f"{name}.json").write_bytes(raw)
    (out / "transport.json").write_text(json.dumps(observations, indent=2) + "\n")
    return json.loads(raw)

catalog = fetch("catalog", plan["catalog"])
row = catalog.get("project", catalog)
assert row["slug"] == "mitchell-tech"
assert "https://github.com/" + plan["repo"] in [link["url"] for link in row["links"]]
assert any(entry["revision"] == plan["source_commit"] for entry in row["archive"])
head = fetch("current-main", "https://api.github.com/repos/" + plan["repo"] + "/commits/main")
(out / "observed-pin.json").write_text(json.dumps({
    "expected": plan["source_commit"], "observed_current_default_head": head["sha"],
    "drift": head["sha"] != plan["source_commit"],
}, indent=2) + "\n")

class PinnedPage(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/index.html":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

with ThreadingHTTPServer(("127.0.0.1", 0), PinnedPage) as server:
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{server.server_port}/index.html"
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path="/usr/bin/chromium")
            context = browser.new_context()
            context.route("**/*", lambda route: route.continue_() if route.request.url == url else route.abort())
            page = context.new_page()
            requests, errors, workers = [], [], []
            context.on("request", lambda request: requests.append(request.url))
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("worker", lambda worker: workers.append(worker.url))
            page.goto(url, wait_until="load", timeout=15_000)
            page.wait_for_function("typeof window.MitchellTech?.cas === 'function'", timeout=10_000)
            context.set_offline(True)
            result = page.evaluate("""async (input) => {
                const calculator = window.MitchellTech;
                const before = {state: calculator.getState(), history: calculator.getHistory()};
                const arithmetic = calculator.calculate(input.arithmetic);
                const invalidReal = calculator.calculate(input.invalid_real);
                const after = {state: calculator.getState(), history: calculator.getHistory()};
                const symbolic = await calculator.cas(input.cas);
                return {version: calculator.version, online: navigator.onLine, arithmetic, invalidReal, symbolic, before, after};
            }""", plan["inputs"])
            result.update(browser=browser.version, requests=requests, page_errors=errors, workers=workers)
            (out / "browser.json").write_text(json.dumps(result, indent=2) + "\n")
            browser.close()
    finally:
        server.shutdown()
        thread.join()

def sum_terms(left, right, sign):
    degree=max(len(left), len(right))
    return [a + sign*b for a,b in zip(left + [0]*(degree-len(left)), right + [0]*(degree-len(right)))]

def polynomial(node):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return [node.value]
    if isinstance(node, ast.Name) and node.id == "x":
        return [0, 1]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return [-coefficient for coefficient in polynomial(node.operand)]
    assert isinstance(node, ast.BinOp), ast.dump(node)
    left = polynomial(node.left)
    right = polynomial(node.right)
    if isinstance(node.op, (ast.Add, ast.Sub)):
        return sum_terms(left, right, 1 if isinstance(node.op, ast.Add) else -1)
    assert isinstance(node.op, ast.Mult), ast.dump(node)
    coefficients = [0]*(len(left)+len(right)-1)
    for x, a in enumerate(left):
        for y, b in enumerate(right):
            coefficients[x+y] += a*b
    return coefficients

assert result["arithmetic"]["ok"] is True and result["arithmetic"]["value"] == 35*(8-3)+19 == plan["inputs"]["expected_arithmetic"]
assert result["invalidReal"]["ok"] is False and result["invalidReal"].get("error") and "value" not in result["invalidReal"]
assert result["before"] == result["after"]
assert result["symbolic"]["ok"] is True and len(result["symbolic"]["result"]) < 120
parsed = ast.parse(result["symbolic"]["result"], mode="eval")
coefficients = polynomial(parsed.body)
assert coefficients == plan["inputs"]["expected_coefficients"]
assert all(sum(n*x**i for i,n in enumerate(coefficients)) == 0 for x in (-5, 5))
assert not result["online"] and not errors and requests == [url] and any(u.startswith("blob:") for u in workers)
assert sha256((source / "index.html").read_bytes()).hexdigest() == plan["html_hash"]
print(json.dumps({"coefficients_in_ascending_degree": coefficients, "browser": result}, indent=2))
