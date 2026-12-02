"""Freeze the synthetic out-of-pack duplicate without running MPLPB."""
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANCHOR = "deep amber press inspection"
PRIMARY = HERE.parents[1] / "eshu-01/fixtures/A-long.txt"
PRIMARY_QUOTE = "The final label reads deep amber press inspection."
DUPLICATE_QUOTE = "The next leaf quotes deep amber press inspection."
FILLER = "We log old lids, tin bins, ink pots, wax pads, and kit tabs. "


def source(path, data, title, quote):
    raw = data.encode()
    start = data.index(quote)
    return {"path": path, "title": title, "sha256": sha256(raw).hexdigest(),
            "bytes": len(raw), "quote": quote, "span": [start, start + len(quote)]}


def main():
    # Keep the exact match in a full-size late window. Other duplicate windows
    # have no query terms. At 21,500 chars the last window is also full size.
    length = 21500
    prefix = FILLER * 252
    buffer = prefix + DUPLICATE_QUOTE + " "
    suffix = (FILLER * 400)[:length - len(buffer) - 1] + "."
    text = buffer + suffix
    assert len(text) == length and text.count(ANCHOR) == 1
    (HERE / "accession-register.txt").write_bytes(text.encode())

    frozen = {
        "schema": "eshu-two-eligible-owners-release-control-v1",
        "authorization": "Al's release verification direction for #191",
        "main_at_freeze": "7a72520afce777f2aa53888368bc5eb778d97a01",
        "reader_revision": "b34e29bef3c7796e675ea3d92c9fe21ce7777381",
        "prior_pr_head": "13a06d2698cce88480b1ef14058d1e656e460841",
        "runtime_archive_sha256": "3b97362f524de48940cf0157d791ea3fe858a4d78f36a103f14e0b6772cd5d35",
        "chromium_html_sha256": "7014ed162d3d203eac7b709952143ba4db104c69867c2708a37fb62a8ea677b4",
        "question": f'Which document contains the exact words "{ANCHOR}"?',
        "phrase": ANCHOR,
        "profile": "internal",
        "budgets": {"selected_passages": 12, "selected_characters": 8000, "proof_characters": 200000,
                    "proof_units": 1000},
        "cases": [
            {"id": "ES2-R-ONE", "source_count": 1,
             "expected": "One supported textual-occurrence claim with one exact citation to the primary whole witness."},
            {"id": "ES2-R-TWO", "source_count": 2,
             "expected": "Complete ambiguity check, zero claims, zero claim citations and answer_supported false."},
        ],
        "sources": [
            source("../../eshu-01/fixtures/A-long.txt", PRIMARY.read_text(), "Press room notes", PRIMARY_QUOTE),
            source("accession-register.txt", text, "Cabinet accession register", DUPLICATE_QUOTE),
        ],
        "pack_control": "The primary witness must reach the selected pack in each case. In the second case both full original witnesses must be current, eligible and indexed. Every duplicate-source passage must be outside the selected pack. Confirm the browser pack by reevaluating from its own sealed original pages and matching the corpus snapshot.",
        "score": "Score the first normal reader offer in each lane. Diagnostic readback is separate and cannot change the first result. A clarification or partial with claims fails the claim-free control even if the supported-answer flag is false. A setup or replay failure is not a refusal. Report every first result.",
        "custody": "Public synthetic fixtures; one operator. No independent score or product deployment claim.",
    }
    (HERE / "freeze.json").write_text(json.dumps(frozen, indent=2) + "\n")


if __name__ == "__main__":
    main()
