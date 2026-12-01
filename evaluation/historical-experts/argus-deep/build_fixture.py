"""Create fixed public synthetic source files and their exact span inventory."""
from hashlib import sha256
import html
import json
from pathlib import Path

from mplpb_answers.body_text import body_text
from mplpb_combined.record import parse_page, render_page

ROOT = Path(__file__).resolve().parent
FIXTURES = ROOT / "fixtures"
CASES = []

def source(case, number, doc, *, declaration="", narrative="", status="current", extra=""):
    """The document identity inside the body is independent of the ledger ID."""
    folder = FIXTURES / case["id"]
    folder.mkdir(parents=True, exist_ok=True)
    record_id = f"SRC-{number:04d}"
    date = f"2024-01-{number:02d}"
    header = f"Document ID: {doc}\nUpdated: {date} v1\n{declaration}".rstrip()
    body_html = "<pre>" + html.escape(f"{header}\nAbstract\n{narrative}") + "</pre>" + extra
    fields = {"document-id": record_id, "scope": "public pilot archive office opening hours",
              "status": status, "origin": "human", "origin-depth": "0", "updated": "2024-02-01T00:00Z",
              "external": "yes"}
    title = "Public synthetic archival record"
    raw = render_page(fields, title, body_html).encode()
    name = record_id.lower() + ".html"
    target = folder / name
    target.write_bytes(raw)
    record = parse_page(raw.decode(), name)
    case["records"][record_id] = {"path": name, "document": doc, "declared_revision": "v1",
                                  "sha256": sha256(raw).hexdigest(), "ledger_hash": record.hash_actual,
                                  "status": status}
    return record

def witness(case, record, kind, quote, key):
    body = body_text(record.body_html)
    assert body.count(quote) == 1
    start = body.index(quote)
    case["gold"][key] = {"source_id": record.id, "hash": record.hash_actual, "path": record.path,
                         "kind": kind, "start": start, "end": start + len(quote), "quote": quote}

def start(case_id, question, strict_supported=False, stop=None, mutation=None):
    data = {"id": case_id, "question": question, "seed": "SRC-0001", "records": {}, "gold": {},
            "strict_supported": strict_supported, "expected_stop": stop, "mutation": mutation}
    CASES.append(data)
    return data

def crowded(case_id, prefix, location, title):
    left, goal = f"{prefix}-002", f"{prefix}-013"
    question = f"Trace the declared dates of {left} and {goal} in the {location} archive."
    case = start(case_id, question, stop="source_or_character_budget")
    # The seed covers the lexical query and lists the late target last.
    related = "Related: " + ", ".join(f"{prefix}-{n:03d} v1" for n in range(2, 14))
    seed = source(case, 1, f"{prefix}-001", declaration=related, narrative=question)
    witness(case, seed, "related", related, "seed_reference")
    for n in range(2, 14):
        note = f"Cross-index entry mentions {goal} in the {location} archive." if n == 12 else title
        row = source(case, n, f"{prefix}-{n:03d}", narrative=note)
        if n in (2, 13):
            witness(case, row, "declared_date", f"Updated: 2024-01-{n:02d} v1",
                    "earlier_requested_date" if n == 2 else "late_requested_date")

crowded("AD-01", "HBR", "harbor", "Harbor working entry.")
crowded("AD-02", "DCK", "dock", "Dock routing entry.")

case = start("AD-03", "Trace the declared relation to SUG-002 in the wagon archive.",
             stop="unresolved_target_identifier")
source(case, 1, "SUG-001", declaration="Related: might inspect SUG-002 v1")
source(case, 2, "SUG-002")

case = start("AD-04", "Trace the declared relation to AMB-002 in the bridge archive.",
             stop="ambiguous_target")
source(case, 1, "AMB-001", declaration="Related: AMB-002 v1")
source(case, 2, "AMB-002")
source(case, 3, "AMB-002")

case = start("AD-05", "Trace the declared relation to LAT-002 in the signal archive.",
             stop="needs_recheck", mutation={"record": "SRC-0003", "from": "retired", "to": "current",
                                             "target": "LAT-002", "before_matches": 1, "after_matches": 2})
source(case, 1, "LAT-001", declaration="Related: LAT-002 v1")
source(case, 2, "LAT-002")
source(case, 3, "LAT-002", status="retired")

case = start("AD-06", "Trace the declared relation to WDW-002 in the store archive.",
             stop="needs_recheck", mutation={"record": "SRC-0002", "from": "current", "to": "retired",
                                             "target": "WDW-002", "before_matches": 1, "after_matches": 0})
source(case, 1, "WDW-001", declaration="Related: WDW-002 v1")
source(case, 2, "WDW-002")

case = start("AD-07", "What time does Elm Reach Office open?", strict_supported=True)
source(case, 1, "OFF-001", declaration="Related: OFF-002 v1",
       extra="<p>Name: Elm Reach Office</p><p>Opening time: 08:45.</p>")
source(case, 2, "OFF-002")
case["strict_quotes"] = ["Name: Elm Reach Office", "Opening time: 08:45."]

packet = {"baseline": "11b9007074e9cf8a19f7f1a7b9c2554ec4249687", "profile": "internal",
          "limits": {"max_hops": 2, "max_sources": 12, "max_chars": 200000},
          "gain_cases": ["AD-01", "AD-02"], "cases": CASES}
(ROOT / "packet.json").write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n")
