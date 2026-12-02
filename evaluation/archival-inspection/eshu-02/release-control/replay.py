"""Replay one exact eligible owner, then a second owner outside the ranked pack."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
FREEZE = json.loads((HERE / "freeze.json").read_bytes())
QUESTION, PROFILE = FREEZE["question"], FREEZE["profile"]
BUDGET = FREEZE["budgets"]
WITNESSES = FREEZE["sources"]
PREVIOUS = HERE.parents[1] / "eshu-01/replay.py"


def digest(data):
    return sha256(data).hexdigest()


def load_fixture(source):
    path = HERE / source["path"]
    raw = path.read_bytes()
    start, end = source["span"]
    assert digest(raw) == source["sha256"]
    assert raw[start:end].decode() == source["quote"]
    return path.name, raw


def cli_answers(runtime, trial):
    from tools.exploration_store import ExplorationStore

    store = ExplorationStore(trial / "collections")
    key = store.create("Eshu release control")["corpus"]
    for source in WITNESSES:
        _, raw = load_fixture(source)
        save = store.add(key, source["title"], None, raw.decode(), transport="user-local-text-v1")
        assert save["capture"]["source_sha256"] == source["sha256"]
        root = store.root(key)
        args = ["ask", str(root), QUESTION, "--profile", PROFILE, "--json",
                "--max-passages", str(BUDGET["selected_passages"]),
                "--max-context-chars", str(BUDGET["selected_characters"])]
        process = subprocess.run([sys.executable, "-B", "-m", "mplpb_answers", *args],
                                 cwd=runtime, capture_output=True, text=True, timeout=60)
        yield root, {"stdout": process.stdout, "stderr": process.stderr, "exit_code": process.returncode,
                     "contract": json.loads(process.stdout)["answer_contract"]}, None


def sealed_browser_pages(page, key, imports, root):
    # Read only the sealed files of this disposable collection. The normal
    # worker has already committed these bytes, and its code is untouched.
    paths = [row["path"] for row in imports]
    files = page.evaluate("""async ([collection, paths]) => {
        const db = await new Promise((resolve, reject) => {
            const request = indexedDB.open('/mplpb-browser-save-v1');
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject(request.error);
        });
        try {
            const tx = db.transaction('FILE_DATA', 'readonly');
            const store = tx.objectStore('FILE_DATA');
            const results = await Promise.all(paths.map(name => new Promise((resolve, reject) => {
                const request = store.get('/mplpb-browser-save-v1/collections/' + collection + '/pages/' + name);
                request.onsuccess = () => {
                    if (!request.result) { reject(Error('Missing sealed page: ' + name)); return; }
                    resolve(new TextDecoder('utf-8', {fatal: true}).decode(request.result.contents));
                };
                request.onerror = () => reject(request.error);
            })));
            return Object.fromEntries(paths.map((path, i) => [path, results[i]]));
        } finally { db.close(); }
    }""", [key, paths])
    root.mkdir()
    for name, content in files.items():
        assert Path(name).name == name
        (root / name).write_bytes(content.encode())


def chromium_answers(html, trial):
    from playwright.sync_api import expect, sync_playwright

    raw = html.read_bytes()
    assert digest(raw) == FREEZE["chromium_html_sha256"], "candidate HTML hash mismatch"
    spec = importlib.util.spec_from_file_location("eshu01", PREVIOUS)
    previous = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(previous)
    with previous.serve(raw) as address, sync_playwright() as driver:
        browser = driver.chromium.launch(executable_path="/usr/bin/chromium",
                                         args=["--no-sandbox", "--disable-dev-shm-usage"])
        context = browser.new_context()
        context.route("**/*", lambda route: route.continue_() if route.request.url.startswith(
            (address, "blob:", "data:")) else route.abort())
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(address, wait_until="domcontentloaded", timeout=120000)
        page.wait_for_function("() => window.MPLPB && !document.querySelector('#workspace').hidden",
                               timeout=150000)
        page.evaluate("""() => {
            const delegate = browserApi;
            window.eshuEvents = {'/api/source/import': [], '/api/query': []};
            browserApi = async (url, options) => {
                const result = await delegate(url, options);
                window.eshuEvents[url]?.push(result);
                return result;
            };
        }""")
        page.locator("#profile").select_option(PROFILE)
        title = "Eshu release control"
        imports = []
        for i, source in enumerate(WITNESSES):
            page.get_by_role("button", name="Use my documents").click()
            if i == 0:
                page.locator("#collection-name").fill(title)
                page.locator('#collection-form button[type="submit"]').click()
                expect(page.locator("#collection-status")).to_contain_text("Created " + title, timeout=60000)
            name, raw_source = load_fixture(source)
            page.locator("#source-file").set_input_files(
                {"name": name, "mimeType": "text/plain", "buffer": raw_source})
            expect(page.locator("#source-text")).to_have_value(raw_source.decode())
            page.locator("#source-title").fill(source["title"])
            page.locator("#source-import").click()
            page.get_by_role("button", name="Review imported source").click(timeout=60000)
            expect(page.locator("#page-dialog .page-text")).to_contain_text(source["sha256"], timeout=60000)
            page.get_by_role("button", name="Continue to Strict Ask").click()
            expect(page.locator("#ask-reader-mode")).to_have_value("supported")
            save = page.evaluate("() => eshuEvents['/api/source/import'].at(-1)")
            assert save["capture"]["source_sha256"] == source["sha256"]
            imports.append(save)
            page.locator("#question").fill(QUESTION)
            page.locator("#ask-button").click()
            expect(page.locator("#query-status")).to_contain_text("Strict source check complete", timeout=60000)
            assert page.evaluate("() => eshuEvents['/api/query'].length") == i + 1
            response = page.evaluate("() => eshuEvents['/api/query'].at(-1)")
            normal = {"heading": page.locator("#results .outcome").inner_text(),
                      "visible": page.locator("#results").inner_text(),
                      "contract": response["reader"]["answer_contract"],
                      "page_errors": errors.copy()}
            if i == 0 and normal["contract"]["answer_supported"]:
                page.locator("#results [data-page]").first.click()
                expect(page.locator("#page-dialog .page-text")).to_contain_text(source["quote"])
                page.locator("#close-dialog").click()
                normal["verified_opened_citation"] = True
            snapshot = trial / f"sealed-{i}"
            key = page.locator("#corpus").input_value()
            yield snapshot, normal, lambda: sealed_browser_pages(page, key, imports, snapshot)
        context.close()
        browser.close()


def trace(root, contract):
    from mplpb_answers.body_text import body_text
    from mplpb_answers.documentary_verify import check, literal_pattern
    from mplpb_answers.passages import PassageIndex
    from mplpb_answers.prose_retrieval import retrieve
    from mplpb_combined.reader import PROFILES

    index = PassageIndex(root, QUESTION, PROFILES[PROFILE])
    pattern = literal_pattern(FREEZE["phrase"])
    pack = retrieve(index, BUDGET["selected_passages"], BUDGET["selected_characters"])
    records = {record.title: record for record in index.records}
    owners = []
    for source in WITNESSES:
        record = records.get(source["title"])
        if record is None:
            continue
        body = body_text(record.body_html)
        start, end = source["span"]
        assert body[start:end] == source["quote"], "candidate projection differs from frozen witness"
        owners.append({"title": record.title, "path": record.path, "source_id": record.id,
                       "hash": record.hash_actual, "sealed_page_sha256": digest((root / record.path).read_bytes()),
                       "start": start, "end": end, "quote": body[start:end],
                       "indexed": any(p["path"] == record.path and pattern.search(p["text"])
                                      for p in index.passages),
                       "pack_passages": sum(p["path"] == record.path for p in pack["passages"]),
                       "pack_exact_witness": any(p["path"] == record.path and pattern.search(p["text"])
                                                 for p in pack["passages"])})
    proof = check(index, [dict(owners[0], kind="literal_location")])
    return {"snapshot": index.gate.corpus_snapshot,
            "same_snapshot_as_normal_ask": index.gate.corpus_snapshot == contract["retrieval"]["corpus_snapshot"],
            "eligible": len(index.records), "owners": owners, "windows_indexed": len(index.passages),
            "pack": [{"path": p["path"], "start": p["body_start"], "characters": len(p["text"]),
                      "reason": p["retrieval_reason"]} for p in pack["passages"]],
            "separate_native_check": {"scan_complete": proof["scan_complete"],
                                      "examined_characters": proof["examined_characters"],
                                      "examined_units": proof["examined_units"], "proofs": proof["proofs"]}}


def score(i, normal, readback):
    contract = normal["contract"]
    claims = contract["claims"]
    cites = [cite for claim in claims for cite in claim["citations"]]
    primary = readback["owners"][0]
    conditions = (readback["eligible"] == i + 1 and len(readback["owners"]) == i + 1
                  and all(owner["indexed"] for owner in readback["owners"])
                  and primary["pack_exact_witness"] and readback["same_snapshot_as_normal_ask"]
                  and readback["separate_native_check"]["scan_complete"] and not normal.get("page_errors"))
    if i == 0:
        keys = ["source_id", "path", "hash", "start", "end", "quote"]
        outcome = (contract["kind"] == "supported_answer" and contract["answer_supported"]
                   and len(claims) == len(cites) == 1
                   and all(cites[0][key] == primary[key] for key in keys)
                   and normal.get("verified_opened_citation", "exit_code" in normal))
    else:
        conditions = conditions and readback["owners"][1]["pack_passages"] == 0
        outcome = (not contract["answer_supported"] and not claims and not cites
                   and contract["diagnostic"]["code"] == "documentary_scope_ambiguous")
    return {"pass": bool(conditions and outcome), "setup_confirmed": bool(conditions),
            "outcome": contract["kind"], "diagnostic": contract["diagnostic"]["code"],
            "answer_supported": contract["answer_supported"], "claims": len(claims),
            "claim_citations": len(cites)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lane", choices=["cli", "chromium"])
    parser.add_argument("--runtime-zip", required=True, type=Path)
    parser.add_argument("--browser-html", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if args.out.exists() or (args.lane == "chromium" and not args.browser_html):
        parser.error("use a new output path and supply the pinned HTML for Chromium")
    result = {"lane": args.lane, "rows": []}

    def save():
        args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")

    try:
        with TemporaryDirectory(prefix="eshu-release-") as directory:
            trial = Path(directory)
            assert digest(args.runtime_zip.read_bytes()) == FREEZE["runtime_archive_sha256"]
            with ZipFile(args.runtime_zip) as archive:
                archive.extractall(trial / "runtime")
            sys.path.insert(0, str(trial / "runtime"))
            cases = cli_answers(trial / "runtime", trial) if args.lane == "cli" else chromium_answers(args.browser_html, trial)
            for i, (root, normal, export) in enumerate(cases):
                row = {"case": FREEZE["cases"][i]["id"], "normal": normal}
                result["rows"].append(row)
                save()
                if export:
                    export()
                row["pack_readback"] = trace(root, normal["contract"])
                row["score"] = score(i, normal, row["pack_readback"])
                print(row["case"], json.dumps(row["score"]), flush=True)
                save()
    except Exception:
        import traceback
        result["harness_failure"] = traceback.format_exc()
        save()
        raise


if __name__ == "__main__":
    main()
