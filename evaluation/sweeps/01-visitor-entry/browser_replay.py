"""Replay the frozen Sweeps browser cases in a fresh Chromium context."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from playwright.sync_api import expect, sync_playwright
from tools.browser_release_smoke import preview_server


def run(page, url, cases):
    errors, rows = [], []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.context.route("**/*", lambda route: route.continue_()
                       if route.request.url.startswith((url, "data:", "blob:")) else route.abort())
    page.goto(url, wait_until="domcontentloaded", timeout=120000)
    ready = "() => window.MPLPB && !document.querySelector('#workspace').hidden"
    page.wait_for_function(ready, timeout=150000)

    def call(method, *args):
        reply = page.evaluate("async ([method,args]) => await MPLPB[method](...args)", [method, args])
        if not reply["ok"]:
            raise ValueError(str(reply))
        return reply["data"]

    def ask(question):
        page.locator("#question").fill(question)
        page.locator("#ask-button").click()
        expect(page.locator("#results .outcome")).to_be_visible(timeout=60000)

    collections = {}
    for case in cases:
        identifier = case["id"]
        corpus = call("createCollection", "Sweeps " + identifier)["corpus"]
        collections[identifier] = corpus
        for source in case["sources"]:
            call("importSource", {"corpus": corpus, "title": "Visitor information",
                                  "url": f"https://example.org/sweeps/{source['id']}",
                                  "text": source["text"]})
    page.reload(wait_until="domcontentloaded")
    page.wait_for_function(ready, timeout=150000)
    page.locator("#profile").select_option("internal")

    for case in cases:
        corpus, question = collections[case["id"]], case["question"]
        row = {"id": case["id"], "question": question, "matched": False}
        try:
            data = call("query", question, {"corpus": corpus, "profile": "internal"})
            contract = data["reader"]["answer_contract"]
            row["contract"] = contract
            page.locator("#corpus").select_option(corpus)
            page.locator('[data-view="ask"]').first.click()
            ask(question)
            kind, expected = contract["kind"], case["expected"]
            headings = {"supported_answer": "SUPPORTED ANSWER", "abstain": "NO SUPPORTED ANSWER",
                        "conflict": "AMBIGUOUS"}
            expect(page.locator("#results .outcome")).to_have_text(headings[kind], timeout=60000)
            quotes = [c["quote"] for claim in contract["claims"] for c in claim["citations"]]
            if quotes:
                expect(page.locator("#results")).to_contain_text(quotes[-1])
                page.locator("#results [data-page]").first.click()
                expect(page.locator("#page-dialog .page-text")).to_contain_text(quotes[-1])
                page.locator("#close-dialog").click()
            row["matched"] = (contract["question"] == question and kind == expected["kind"]
                and contract["diagnostic"]["code"] == expected["diagnostic"]
                and len(contract["claims"]) == expected["claim_count"]
                and quotes == [c["quote"] for c in expected["citations"]]
                and all(part in contract["text"] for part in expected["answer_contains"]))
        except Exception as exc:
            row["execution_failure"] = f"{type(exc).__name__}: {exc}"
        rows.append(row)
    return rows, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("packet", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--browser", default="/usr/bin/chromium")
    parser.add_argument("--require-match", action="store_true")
    args = parser.parse_args()
    packet = json.loads(args.packet.read_bytes())
    with preview_server(args.site) as url, sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.browser)
        context = browser.new_context()
        rows, errors = run(context.new_page(), url, [c for c in packet["cases"] if c.get("browser")])
        browser.close()
    result = {"html_sha256": sha256((args.site / "index.html").read_bytes()).hexdigest(), "rows": rows,
              "page_errors": errors, "matches": sum(r["matched"] for r in rows),
              "execution_failures": sum("execution_failure" in r for r in rows)}
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    print(f'{result["matches"]}/{len(rows)} exact, {result["execution_failures"]} execution failures')
    return int(bool(errors) or result["execution_failures"] > 0
               or args.require_match and result["matches"] != len(rows))


if __name__ == "__main__":
    raise SystemExit(main())
