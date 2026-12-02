"""Build the public frozen Eshu-01 cases. All sources are synthetic."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def pad(text, sentence, minimum):
    while len(text) < minimum:
        text += sentence + " "
    return text


def main():
    FIXTURES.mkdir(exist_ok=True)
    cases = []

    def case(name, title, extension, anchor, witness, body, exact=True, replaced=None, boundary=None):
        destination = FIXTURES / f"{name}.{extension}"
        raw = body.encode()
        destination.write_bytes(raw)
        spans = []
        if exact:
            for quote in dict.fromkeys((witness, anchor)):
                start = body.index(quote)
                spans.append({"quote": quote, "char_range": [start, start + len(quote)],
                              "byte_range": [len(body[:start].encode()), len(body[:start + len(quote)].encode())],
                              "slice_sha256": digest(quote.encode())})
        sources = [{"file": destination.name, "sha256": digest(raw),
                    "bytes": len(raw), "characters": len(body)}]
        if replaced is not None:
            replacement = FIXTURES / f"{name}-new.{extension}"
            new_bytes = replaced.encode()
            replacement.write_bytes(new_bytes)
            sources.append({"file": replacement.name, "sha256": digest(new_bytes),
                            "bytes": len(new_bytes), "characters": len(replaced)})
        cases.append({"id": name, "title": title,
                      "question": f'Which document contains the exact words "{anchor}"?',
                      "literal": anchor, "intent": "exact source wording with no event claim",
                      "sources": sources, "spans": spans, "expected_support": exact,
                      "replacement_url": f"https://example.org/eshu/{name}" if replaced else None,
                      "required_excerpt_boundary": boundary})

    examples = (
        ("A", "Press room notes", "txt", "deep amber press inspection",
         "The final label reads deep amber press inspection.",
         "The inspection concerned an amber tray and a deep storage shelf near the press.",
         "The clerk checked the cabinet, reviewed delivery slips, and noted a missing label.", ""),
        ("B", "Quayside archive", "md", "north ferry lantern inventory",
         "The original entry reads north ferry lantern inventory.",
         "The lantern was in temporary storage; inventory checks covered the ferry and the north shed.",
         "The café clerk logged a brass hinge, a torn canvas cover, and a folded checklist.",
         "# Quayside stores ledger\n\n"),
    )
    for name, title, ext, anchor, witness, decoy, filler, heading in examples:
        case(name + "-short", title, ext, anchor, witness, heading + witness)
        prefix = pad("", decoy, 9900)
        prefix = pad(prefix, filler, 14850)
        body = heading + pad(prefix + witness + " ", filler, 22700).strip()
        case(name + "-long", title, ext, anchor, witness, body)
        if name == "A":
            case("C-lookalike", title, ext, anchor, witness,
                 pad("", decoy, 22700).strip(), exact=False)
        if name == "B":
            case("C-replaced", title, ext, anchor, witness, body, exact=False,
                 replaced=heading + "The inventory entry was removed from this revision.")

    # End one exact review excerpt between the subject and its material qualifier.
    lead = "east gallery admission"
    qualifier = "requires a dated ticket"
    prefix = "The clerk inventoried the cases. "
    prefix = pad(prefix, "The clerk inventoried the cases.", 940)
    prefix += "The notice recorded " + " " * (1024 - len(prefix) - len("The notice recorded ") - len(lead) - 1)
    body = pad(prefix + lead + " " + qualifier + ". ", "A guard recorded a new shift.", 9200).strip()
    # Multiple spaces in the raw prefix precede the witness. Both platforms must
    # point to the same literal phrase even though their capture metadata differs.
    case("C-boundary", "East gallery entry notice", "txt", lead + " " + qualifier,
         lead + " " + qualifier, body, boundary=1024)
    case("C-wrong-condition", "East gallery entry notice", "txt",
         lead + " requires no ticket", "", body, exact=False)
    protocol = {
        "schema": "eshu-normal-path-freeze-v1",
        "baseline": "7a72520afce777f2aa53888368bc5eb778d97a01",
        "shamash_pr": 189,
        "browser_sha256": "696780d663411e21acc6c2f33925383fd0d0c00ea83dd156bb3a59815a21bf1a",
        "native_zip_sha256": "4715847152ac2197d8c9789281674879ec1f293bddda869704173e8edf1ebe07",
        "profile": "internal",
        "budgets": {"passages": 12, "context_characters": 8000, "proof_characters": 200000,
                    "proof_statement_units": 1000},
        "first_stop_stages": ["import", "eligibility", "interpretation", "discovery", "proof", "citation"],
        "scoring": "Require a positive to complete with one claim and an exact frozen span tied to the current record. A control withholds with zero claims. Execution trouble is separate. Independently supplied evidence is diagnostic only.",
        "custody": "Public synthetic fixtures. One operator prepared, ran, and scored. No independent or fresh transfer claim.",
        "cases": cases,
    }
    (HERE / "freeze.json").write_text(json.dumps(protocol, indent=2) + "\n")


if __name__ == "__main__":
    main()
