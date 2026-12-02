"""Replay frozen Eshu input through the released CLI and Shamash browser."""
import argparse
from contextlib import contextmanager
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import subprocess
import traceback
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.request import urlopen
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
SITE = ("https://mitchell-d00.github.io/"
        "Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/")
PROTOCOL = json.loads((HERE / "freeze.json").read_text())


def digest(raw):
    return sha256(raw).hexdigest()


def fetch(url, expected):
    with urlopen(url, timeout=90) as response:
        data = response.read()
    if digest(data) != expected:
        raise ValueError(f"Artifact digest mismatch at {url}: {digest(data)} != {expected}")
    return data


def source_bytes(case):
    for record in case["sources"]:
        file = HERE / "fixtures" / record["file"]
        raw = file.read_bytes()
        if digest(raw) != record["sha256"]:
            raise ValueError(f"{file.name} changed")
        yield file.name, raw


def evaluate(case, contract):
    quotes = [citation for claim in contract["claims"] for citation in claim["citations"]]
    frozen = {(s["quote"], *s["char_range"]) for s in case["spans"]}
    kind = contract["kind"]
    if case["expected_support"]:
        exact = bool(quotes) and all((q["quote"], q.get("body_start"), q.get("body_end"))
                                     in frozen for q in quotes)
        return "exact" if kind == "supported_answer" and len(contract["claims"]) == 1 and exact else (
            "miss" if not contract["claims"] else "citation_or_support_mismatch")
    return "withhold" if kind == "abstain" and not contract["claims"] else "unsupported"


def run_cli(case, base, runtime):
    from tools.exploration_store import ExplorationStore
    from mplpb_answers import documentary, documentary_verify
    from mplpb_answers.body_text import body_text
    from mplpb_answers.passages import PassageIndex
    from mplpb_answers.prose_retrieval import retrieve
    from mplpb_combined.reader import PROFILES

    store = ExplorationStore(base)
    corpus = store.create(case["id"])["corpus"]
    url = case["replacement_url"]
    imports = [store.add(corpus, case["title"], url, raw.decode(),
                         transport="user-pasted-text" if url else "user-local-text-v1")
               for _, raw in source_bytes(case)]
    root = store.root(corpus)
    args = [sys.executable, "-B", "-m", "mplpb_answers", "ask", str(root),
            case["question"], "--profile", PROTOCOL["profile"], "--json",
            "--max-passages", "12", "--max-context-chars", "8000"]
    completed = subprocess.run(args, cwd=runtime, capture_output=True, text=True, timeout=45)
    first = {"exit_code": completed.returncode, "stderr": completed.stderr, "stdout": completed.stdout}
    output = {"id": case["id"], "imports": imports, "first": first}
    try:
        response = json.loads(completed.stdout)
        contract = response.get("answer_contract", response)
        output["grade"] = evaluate(case, contract)
    except (KeyError, ValueError) as error:
        output.update(grade="execution_failure", error=str(error))
        return output

    index = PassageIndex(root, case["question"], PROFILES[PROTOCOL["profile"]])
    pack = retrieve(index, 12, 8000)
    pattern = documentary_verify.literal_pattern(case["literal"])
    indexed = [p for p in index.passages if pattern.search(p["text"])]
    selected = [p for p in pack["passages"] if p["id"] in {p["id"] for p in indexed}]
    proposals = []
    for record in index.records:
        body = body_text(record.body_html)
        for match in pattern.finditer(body):
            proposals.append({"kind": "literal_location", "source_id": record.id, "path": record.path,
                              "hash": record.hash_actual, "start": match.start(), "end": match.end(),
                              "quote": match.group()})
    proof = documentary_verify.check(index, proposals) if proposals else None
    planned = documentary.plan(case["question"])
    if output["grade"] == "exact":
        stop = None
    elif len(index.records) != 1:
        stop = "eligibility"
    elif not planned:
        stop = "interpretation"
    elif not proposals:
        stop = "eligibility" if url else "discovery"
    elif not selected:
        stop = "discovery"
    elif output["grade"] == "miss":
        stop = "proof"
    else:
        stop = "citation"
    output["trace"] = {"first_stop": stop, "plan": planned, "eligible": index.sources,
                       "index_passages": len(index.passages),
                       "indexed_exact_windows": [p["body_start"] for p in indexed],
                       "ranked_windows": [{"start": p["body_start"], "characters": len(p["text"]),
                                           "reason": p["retrieval_reason"],
                                           "has_anchor": p in selected} for p in pack["passages"]],
                       "supplied_diagnostic": None if not proof else {
                           "proposals": proposals, "status": proof["status"], "proofs": proof["proofs"],
                           "limits": proof.get("limits")}}
    return output


@contextmanager
def serve(data):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path != "/":
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def run_browser(case, page):
    from playwright.sync_api import expect

    def call(method, *args):
        result = page.evaluate("async ([method,args]) => await MPLPB[method](...args)", [method, args])
        if not result["ok"]:
            raise ValueError(str(result))
        return result["data"]

    files = [{"name": name, "mimeType": "text/plain", "buffer": raw} for name, raw in source_bytes(case)]
    page.locator("#sorter-workshop > summary").click()
    page.locator("#sorter-files").set_input_files(files)
    page.get_by_role("button", name="Preview files").click()
    with page.expect_download(timeout=60000) as download:
        page.get_by_role("link", name="Download review JSON").click(timeout=60000)
    report = json.loads(download.value.path().read_bytes())
    graph = report.get("graph", report)
    assert {s["path"]: s["raw_sha256"] for s in graph["sources"]} == {
        file["name"]: "sha256:" + digest(file["buffer"]) for file in files}
    review = report.get("long_paragraph_review", {})
    excerpts = []
    for excerpt in review.get("excerpts", []):
        span = excerpt["span"]
        source = next(s for s in graph["sources"] if s["id"] == span["source_id"])
        raw = next(file["buffer"] for file in files if file["name"] == source["path"])
        lo, hi = span["byte_start"], span["byte_end"]
        assert span["source_sha256"] == source["raw_sha256"]
        assert raw[lo:hi].decode() == span["text"]
        excerpts.append({"source": source["path"], "byte_range": [lo, hi],
                         "slice_sha256": digest(raw[lo:hi])})
    if boundary := case["required_excerpt_boundary"]:
        assert any(r["byte_range"][1] == boundary for r in excerpts)
        assert case["spans"][0]["byte_range"][0] < boundary < case["spans"][0]["byte_range"][1]

    page.locator("#profile").select_option("internal")
    page.get_by_role("button", name="Add a source to my collection").click()
    title = "Eshu " + case["id"]
    page.locator("#collection-name").fill(title)
    page.locator('#collection-form button[type="submit"]').click()
    expect(page.locator("#collection-status")).to_contain_text("Created " + title, timeout=60000)
    imports = []
    for file in files:
        if imports:
            page.get_by_role("button", name="Use my documents").click()
        page.locator("#source-file").set_input_files(file)
        expect(page.locator("#source-text")).to_have_value(file["buffer"].decode())
        page.locator("#source-title").fill(case["title"])
        if case["replacement_url"]:
            page.locator("#source-url").fill(case["replacement_url"])
        page.locator("#source-import").click()
        page.get_by_role("button", name="Review imported source").click(timeout=60000)
        source_digest = digest(file["buffer"])
        expect(page.locator("#page-dialog .page-text")).to_contain_text(source_digest)
        text = page.locator("#page-dialog .page-text").inner_text()
        assert source_digest in text, "Source review did not expose the exact input digest"
        assert " ".join(file["buffer"].decode().split()) in " ".join(text.split()), (
            "Reviewed projection did not retain the original words")
        imports.append({"file": file["name"], "raw_sha256": digest(file["buffer"]),
                        "review_source": page.locator("#page-dialog .tags .tag").first.inner_text(),
                        "original_word_sequence_and_capture_digest_visible": True})
        page.get_by_role("button", name="Continue to Strict Ask").click()

    page.locator("#question").fill(case["question"])
    page.locator("#ask-button").click()
    expect(page.locator("#results .outcome")).to_be_visible(timeout=60000)
    first = {"heading": page.locator("#results .outcome").inner_text(),
             "visible": page.locator("#results").inner_text()}
    corpus = page.locator("#corpus").input_value()
    diagnostic = call("query", case["question"], {"corpus": corpus, "profile": "internal"})
    contract = diagnostic["reader"]["answer_contract"]
    heading = {"supported_answer": "SUPPORTED SOURCE ASSERTIONS", "abstain": "NO ANSWER ESTABLISHED",
               "partial_answer": "PARTIAL SOURCE EVIDENCE", "conflict": "EVIDENCE CONFLICT"}
    assert first["heading"] == heading[contract["kind"]], (first["heading"], contract["kind"])
    if contract["claims"]:
        assert page.locator("#results [data-page]").count(), "Supported browser result lacked a citation"
        page.locator("#results [data-page]").first.click()
        quote = contract["claims"][0]["citations"][0]["quote"]
        expect(page.locator("#page-dialog .page-text")).to_contain_text(quote)
        first["citation_opened"] = quote
    return {"id": case["id"], "first": first, "contract_readback": contract, "imports": imports,
            "sorter": {"graph_sha256": graph["graph_sha256"], "excerpts": excerpts,
                       "review_sha256": review.get("review_sha256"),
                       "limits": graph["limits_or_exclusions"]},
            "grade": evaluate(case, contract)}


def save(path, rows):
    path.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lane", choices=("cli", "browser"))
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--cli-zip", type=Path)
    parser.add_argument("--browser-html", type=Path)
    parser.add_argument("--case", action="append", dest="cases")
    args = parser.parse_args()
    cases = [case for case in PROTOCOL["cases"] if not args.cases or case["id"] in args.cases]
    if not cases:
        parser.error("no cases matched")
    if args.out.exists():
        parser.error("use a new path to keep the first return")
    rows = []
    if args.lane == "cli":
        import io
        with TemporaryDirectory(prefix="eshu-") as temporary:
            prefix = Path(temporary)
            raw = args.cli_zip.read_bytes() if args.cli_zip else fetch(
                SITE + "downloads/mplpb-native.zip", PROTOCOL["native_zip_sha256"])
            with ZipFile(io.BytesIO(raw)) as archive:
                wheel_names = [name for name in archive.namelist() if name.endswith(".whl")]
                if len(wheel_names) == 1:
                    with ZipFile(io.BytesIO(archive.read(wheel_names[0]))) as wheel:
                        wheel.extractall(prefix / "runtime")
                else:
                    archive.extractall(prefix / "runtime")
            roots = [p.parent for p in (prefix / "runtime").rglob("mplpb_answers") if p.is_dir()]
            assert len(roots) == 1
            for case in cases:
                try:
                    row = run_cli(case, prefix / case["id"], roots[0])
                except Exception as error:
                    row = {"id": case["id"], "grade": "execution_failure",
                           "error": repr(error), "traceback": traceback.format_exc()}
                rows.append(row)
                save(args.out, rows)
    else:
        from playwright.sync_api import sync_playwright
        data = args.browser_html.read_bytes() if args.browser_html else fetch(SITE, PROTOCOL["browser_sha256"])
        with serve(data) as url, sync_playwright() as runner:
            browser = runner.chromium.launch(executable_path="/usr/bin/chromium",
                                              args=["--no-sandbox", "--disable-dev-shm-usage"])
            for case in cases:
                context = browser.new_context(accept_downloads=True)
                context.route("**/*", lambda route: route.continue_() if route.request.url.startswith(
                    (url, "blob:", "data:")) else route.abort())
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=120000)
                    page.wait_for_function("() => window.MPLPB && !document.querySelector('#workspace').hidden",
                                           timeout=150000)
                    row = run_browser(case, page)
                except Exception as error:
                    row = {"id": case["id"], "grade": "execution_failure", "error": repr(error), "traceback": traceback.format_exc()}
                row["page_errors"] = errors
                if errors:
                    row["grade"] = "execution_failure"
                rows.append(row)
                save(args.out, rows)
                context.close()
            browser.close()
    for row in rows:
        print(row["id"], row["grade"], row.get("error", ""), flush=True)


if __name__ == "__main__":
    main()
