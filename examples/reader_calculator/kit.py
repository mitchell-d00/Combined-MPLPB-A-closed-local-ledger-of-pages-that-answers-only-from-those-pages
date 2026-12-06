"""Add two source-bound counts with the standalone Mitchell Tech calculator."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

from mplpb_answers.body_text import body_text
from mplpb_answers.pipeline import answer_query
from mplpb_combined.record import parse_page

CALCULATOR_SHA256 = "7b673ae049997f6e14f0aadaf122f1efb85e44bcd6624c4f03311260750c1242"
QUANTITY = re.compile(r"([0-9]{1,6}) ([A-Za-z][A-Za-z0-9-]{0,15})")


class EvidenceGap(ValueError):
    """The exact cited field, source binding or units could not be verified."""


def read_count(ledger, record_id, source_hash, field, units):
    result = answer_query(ledger, f"Inspect {field}", record_id=record_id, field=field)
    contract = result.contract
    if not contract["answer_supported"] or len(contract["claims"]) != 1:
        raise EvidenceGap(f"No supported exact field for {field}.")
    citations = contract["claims"][0]["citations"]
    if len(citations) != 1:
        raise EvidenceGap(f"Expected one exact citation for {field}.")
    cite = citations[0]
    if cite["source_id"] != record_id or cite["hash"] != source_hash:
        raise EvidenceGap(f"Source pin mismatch for {field}.")

    source = (ledger / cite["path"]).resolve()
    if not source.is_relative_to(ledger) or not source.is_file():
        raise EvidenceGap(f"Cited file is unavailable for {field}.")
    with source.open("rb") as stream:
        raw = stream.read(1_000_001)
    if len(raw) > 1_000_000:
        raise EvidenceGap(f"Cited file exceeds the example’s readback limit for {field}.")
    text = raw.decode("utf-8")
    record = parse_page(text, source.relative_to(ledger).as_posix())
    body = body_text(text)
    start, end = cite["body_start"], cite["body_end"]
    if (
        not record.intact or record.id != record_id or record.hash_actual != source_hash
        or record.status != "current" or body[start:end] != cite["quote"]
    ):
        raise EvidenceGap(f"Cited file changed or the saved quotation does not match for {field}.")

    quantity = QUANTITY.fullmatch(cite["value"])
    if not quantity:
        raise EvidenceGap(f"Expected a nonnegative integer count and unit for {field}.")
    if quantity[2] != units:
        raise EvidenceGap(f"Unit mismatch for {field}. Expected {units}, found {quantity[2]}.")
    return {"count": int(quantity[1]), "unit": units, "citation": cite, "file_sha256": sha256(raw).hexdigest()}


def calculate(html, chromium, left, right):
    with html.open("rb") as stream:
        content = stream.read(1_000_001)
    if len(content) > 1_000_000 or sha256(content).hexdigest() != CALCULATOR_SHA256:
        raise EvidenceGap("Calculator HTML does not match the documented source pin.")
    from playwright.sync_api import sync_playwright
    url = "http://localhost:8765/index.html"
    expression = f"{left}+{right}"
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=chromium)
        try:
            context = browser.new_context()
            context.route("**/*", lambda route: route.fulfill(body=content, content_type="text/html; charset=utf-8")
                          if route.request.url == url else route.abort())
            page = context.new_page()
            requests = []
            context.on("request", lambda request: requests.append(request.url))
            page.goto(url, wait_until="load", timeout=15_000)
            page.wait_for_function("typeof window.MitchellTech?.calculate === 'function'", timeout=10_000)
            context.set_offline(True)
            answer = page.evaluate(
                "expression => ({calculator: MitchellTech.calculate(expression), online: navigator.onLine})",
                expression,
            )
            result = answer["calculator"]
            if answer["online"] or requests != [url] or not result["ok"] or result["value"] != left + right:
                raise RuntimeError("Calculator response, network state or arithmetic check differed from expectations.")
            return {"browser": browser.version, "requests": requests, "online": answer["online"], "response": result}
        finally:
            browser.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("calculator_html", type=Path)
    parser.add_argument("--record-id", required=True)
    parser.add_argument("--source-hash", required=True)
    parser.add_argument("--field", action="append", required=True)
    parser.add_argument("--units", required=True)
    parser.add_argument("--chromium", default="/usr/bin/chromium")
    args = parser.parse_args()
    if len(args.field) != 2 or args.field[0].casefold() == args.field[1].casefold():
        parser.error("Supply two distinct --field labels.")
    try:
        inputs = [read_count(args.ledger.resolve(), args.record_id, args.source_hash, field, args.units)
                  for field in args.field]
        result = calculate(args.calculator_html, args.chromium, inputs[0]["count"], inputs[1]["count"])
    except (EvidenceGap, UnicodeError, OSError) as error:
        print(json.dumps({"status": "withheld", "reason": str(error), "calculator_called": False}))
        return 3
    print(json.dumps({"status": "computed", "inputs": inputs,
                      "result": {"count": result["response"]["value"], "unit": args.units}, "calculator": result}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
