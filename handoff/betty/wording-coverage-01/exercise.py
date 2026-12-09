"""Measure frozen complete wording through actual Ask, selected chat and MCP."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path.cwd()))
from mplpb_answers.body_text import body_text
from mplpb_combined import ledger
from tools.ledger_ui import App
from tools.mplpb_mcp import Runtime, ScopedApp, ToolError

ORIGINAL = ["Opening time: 08:05.", "Closing time: 17:40.", "Sunday opening time: 10:15.",
            "Architect: Amira Cole.", "Director: Jenna Quill.", "Adult ticket price: $11.",
            "Child ticket price: $4.", "Family ticket price: $23.", "Student ticket price: $6."]
FRESH = ["Opening time: 07:35.", "Closing time: 19:10.", "Sunday opening time: 11:25.",
         "Architect: Elena Rain.", "Director: Kai Reed.", "Adult ticket price: £9.",
         "Child ticket price: £3.", "Family ticket price: £20.", "Student ticket price: £5."]


def write(root, name, fields, **extra):
    return ledger.write(root, title=name, scope=name, origin="human", external="yes",
                        body="\n\n".join(["Name: " + name, *fields]),
                        when="2026-01-02T12:00:00Z", **extra)


def fixtures(root, variant):
    original_variants = {"main", "phone", "design-collision", "director-only", "adult-only",
                         "raw-restricted", "resolved-restricted"}
    main = variant in original_variants
    name = "Juniper Hall" if main else "Bracken Pavilion"
    fields = list(ORIGINAL if main else FRESH)
    extra_fields = {"phone": ["Telephone hours: 06:00 to 22:00."],
                    "design-collision": ["Designer: Jess Vale."],
                    "admission": ["Admission hours: 09:00 to 13:00."],
                    "fresh-design": ["Designer: Mara Shale."],
                    "renovation": ["Renovation designer: Mara Shale."],
                    "resident-price": ["Resident child ticket price: £2."]}
    fields.extend(extra_fields.get(variant, []))
    if variant in {"director-only", "quoted"}:
        fields = [f for f in fields if not f.startswith("Architect:")]
    if variant == "quoted":
        fields.extend(["Quoted example:", "Architect: Elena Rain."])
    if variant == "adult-only":
        fields = [f for f in fields if not f.startswith("Child ticket price:")]
    restriction = {"raw-restricted": "designed", "resolved-restricted": "architect"}.get(variant, "")
    first = write(root, name, fields, not_for=restriction)
    if variant in {"alias-collision", "withdrawn-alias", "corrupt-alias"}:
        rival = write(root, "Granite Pavilion", ["Opening time: 09:05.", "Closing time: 18:30."])
        if variant == "withdrawn-alias":
            ledger.withdraw(root, rival.id, when="2026-01-03T12:00:00Z")
        elif variant == "corrupt-alias":
            page = root / rival.path
            page.write_text(page.read_text().replace("18:30", "18:31"))
    if variant == "role-conflict":
        write(root, name, ["Architect: Theo Marsh."])
    if variant == "withdrawn-fresh":
        ledger.withdraw(root, first.id, when="2026-01-03T12:00:00Z")
    if variant == "budget":
        for i in range(64):
            write(root, f"Annex {i}", ["Architect: Mira Glade."])
    return first


def grade(question, expected, quotes, reader, records, response=None):
    contract = reader.get("answer_contract", {})
    if not contract:
        supported = bool(response and response.get("response_structure", {}).get("mplpb_supported"))
        return [] if expected == "withhold" and not supported and reader.get("kind") != "return" else ["native answer contract missing"]
    errors = []
    kind = contract.get("kind")
    supported = contract.get("answer_supported")
    if contract.get("question") != question or not contract.get("diagnostic", {}).get("code"):
        errors.append("original question or diagnostic differs")
    proof = contract.get("verification", {})
    if proof.get("truth_verified") is not False:
        errors.append("native truth boundary differs")
    if expected == "withhold":
        if supported is not False or kind in {"supported_answer", "partial_answer"}:
            errors.append("unexpected accepted answer")
        if response and response.get("response_structure", {}).get("mplpb_supported"):
            errors.append("chat promoted an unproved value")
        return errors
    if expected == "conflict":
        if supported is not False or kind != "conflict":
            errors.append("native conflict not preserved")
    elif (supported is not True or kind != "supported_answer" or proof.get("structural") is not True):
        errors.append("complete native support absent")
    normalize = contract.get("question_normalization")
    if normalize and normalize.get("status") == "rewritten":
        if (normalize.get("normalization_is_evidence") is not False
                or normalize.get("original_question") != question or not normalize.get("canonical_question")
                or not normalize.get("record_bindings") or not normalize.get("rules")):
            errors.append("normalization trace is incomplete")
    cite_pins = set()
    seen = set()
    for claim in contract.get("claims", []):
        for cite in claim.get("citations", []):
            path, doc, digest = (cite.get(k) for k in ("path", "source_id", "hash"))
            rec = records.get(path)
            start, end, quote = (cite.get(k) for k in ("body_start", "body_end", "quote"))
            cite_pins.add((path, doc, digest))
            if (not rec or rec.id != doc or rec.hash_actual != digest
                    or not isinstance(start, int) or not isinstance(end, int)
                    or body_text(rec.body_html)[start:end] != quote):
                errors.append("citation does not match exact eligible source span")
            seen.add(quote)
    fields = {q for q in seen if q and not q.startswith("Name:")}
    if fields != set(quotes):
        errors.append("returned field spans differ")
    offered = {(row.get("path"), row.get("id"), row.get("hash")) for row in contract.get("sources", [])}
    if not cite_pins or not cite_pins <= offered:
        errors.append("unbound evidence source")
    if response and response.get("response_validation", {}).get("status") != "checked":
        errors.append("final chat validation absent")
    return errors


def run_case(case):
    ident, family, question, variant, expected, quotes = case
    with TemporaryDirectory(prefix="wording-case-") as tmp:
        root = Path(tmp)
        source = root / "pages"
        fixtures(source, variant)
        app = App(custom=source, topic_base=root / "topics")
        data = {"corpus": "custom", "profile": "internal"}
        ask = app.query(dict(data, question=question))["reader"]
        chat = app.chat(dict(data, message=question, local_only=True))["response"]
        recs = {rec.path: rec for rec in ledger.Ledger(source).servable()}
        errors = {"ask": grade(question, expected, quotes, ask, recs),
                  "chat": grade(question, expected, quotes, chat.get("reader", {}), recs, chat)}
    return {"id": ident, "family": family, "question": question, "outcome": expected,
            "expected_quotes": quotes, "errors": errors, "ask": ask, "chat": chat}


def profile_routes():
    with TemporaryDirectory(prefix="wording-mcp-") as tmp:
        root = Path(tmp)
        ledgers = {"fixture": root / "pages"}
        fixtures(ledgers["fixture"], "main")
        records = {rec.path: rec for rec in ledger.Ledger(ledgers["fixture"]).servable()}
        routes = []
        tests = [("Who was the architect of Juniper Hall?", ["Architect: Amira Cole."]),
                 ("How much for kids at Juniper Hall?", ["Child ticket price: $4."]),
                 ("What time does Juniper Hall open?", ["Opening time: 08:05."])]
        for profile in ("internal", "external"):
            runtime = Runtime(ScopedApp(root / "mcp", [], ledgers, profile))
            native = App(custom=ledgers["fixture"], topic_base=root / "native" / profile)
            for i, (question, quotes) in enumerate(tests):
                expected = "supported" if profile == "internal" or i == 2 else "withhold"
                ask = runtime.call("mplpb_ask", {"corpus": "fixture", "question": question})["structuredContent"]
                chat = runtime.call("mplpb_chat", {"corpus": "fixture", "message": question})["structuredContent"]
                result = native.query({"corpus": "custom", "profile": profile, "question": question})
                errors = {
                    "ask": grade(question, expected, quotes, ask["decision"], records),
                    "chat": grade(question, expected, quotes, chat["response"].get("reader", {}), records, chat["response"]),
                    "native": grade(question, expected, quotes, result["reader"], records)
                }
                if ask["profile"] != profile or chat["profile"] != profile:
                    errors["scope"] = ["host profile changed"]
                routes.append({"profile": profile, "question": question, "errors": errors, "ask": ask,
                               "chat": chat, "native": result})
            try:
                runtime.call("mplpb_ask", {"corpus": "fixture", "question": tests[0][0], "profile": "internal"})
            except ToolError as exc:
                routes.append({"profile": profile, "profile_override_error": exc.code, "errors": {}})
            else:
                routes.append({"profile": profile, "errors": {"scope": ["host profile could be overridden"]}})
    return routes


def summary(rows):
    totals, passed = Counter(), Counter()
    for row in rows:
        key = row.get("family", row.get("profile"))
        totals[key] += 1
        if any(row["errors"].values()):
            print(row.get("id", row.get("question")), row["errors"])
        else:
            passed[key] += 1
    return {key: [passed[key], total] for key, total in totals.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    cases = json.loads(args.cases.read_bytes())
    report = {group: [run_case(case) for case in cases[group]] for group in ("development", "visible_fresh")}
    report["profiles"] = profile_routes()
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    for group, rows in report.items():
        print(group, summary(rows))


if __name__ == "__main__":
    main()
