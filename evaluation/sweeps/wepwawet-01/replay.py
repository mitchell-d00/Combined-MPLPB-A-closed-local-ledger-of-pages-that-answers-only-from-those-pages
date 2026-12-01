"""Read-only inspection of reviewed question suggestions against existing native routes."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from mplpb_answers.frames import normalize
from mplpb_answers.synonym_graph import build, open_index


def checked(path, digest):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"Digest mismatch: {path.name}")
    return json.loads(raw)


def span(text, part):
    if not part:
        return None
    hits = list(re.finditer(re.escape(part), text, re.I))
    if len(hits) != 1:
        return None
    hit = hits[0]
    return {"text": hit[0], "start": hit.start(), "end": hit.end()}


def bind(suggestion, observation):
    original = suggestion["question"]
    native = observation["native"]
    if native["question"] != original:
        raise ValueError("Original question differs from the native request")
    frame = observation["frame"]
    phrase = span(original, suggestion["phrase"])
    subject = span(original, suggestion["subject"])
    conditions = suggestion["conditions"]
    uncovered = []
    end = 0
    for bound in sorted((bound for bound in (phrase, subject) if bound), key=lambda x: x["start"]):
        residue = original[end:bound["start"]].strip()
        if residue:
            uncovered.append(residue)
        end = max(end, bound["end"])
    last = original[end:].strip(" ?.\n")
    if last:
        uncovered.append(last)
    alternatives = native.get("question_normalization", {}).get("candidate_fields", [])
    unresolved = conditions[:]
    request = None
    if suggestion["relation"] == "admission_hours":
        unresolved = list(dict.fromkeys([*conditions, *uncovered]))
        state = "unresolved_clauses"
        if (not unresolved and phrase and subject and frame and frame["relation"] == "admission_hours"
                and frame["entity"] == normalize(suggestion["subject"])):
            request = {"rule": "admission_hours", "subject": frame["entity"], "conditions": [],
                       "original_question": original, "eligibility_question": original}
            state = "verified_existing_rule"
    else:
        state = "competing_labels" if len(alternatives) > 1 else "unresolved_rule"
    return {"id": suggestion["id"], "question": original, "reviewed_relation": suggestion["relation"],
            "phrase_span": phrase, "subject_span": subject, "conditions": conditions,
            "uncovered_question_text": uncovered, "verified_request": request,
            "unresolved": unresolved, "alternatives": alternatives, "state": state,
            "native": native, "source_sha256": observation["source_sha256"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("freeze", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    parent = args.freeze.parent.parent / "xaman-ek"
    freeze = json.loads(args.freeze.read_bytes())
    entries = {r["id"]: r for r in checked(parent / "map.json", freeze["map_sha256"])["rows"]}
    observations = {r["id"]: r for r in checked(parent / "FIRST.json", freeze["map_first_sha256"])["rows"]}
    rows = []
    for spec in freeze["case_specs"]:
        key = spec["case"]
        row = bind(entries[key], observations[key])
        request = row["verified_request"]
        row["matched"] = ((request["rule"] if request else None) == spec["request"]
                          and row["unresolved"] == spec["unresolved"]
                          and row["state"] == spec["state"]
                          and row["native"]["diagnostic"]["code"] == spec["diagnostic"]
                          and (request is not None or row["native"]["claims"] == []))
        rows.append(row)
    trap = freeze["extra_time"]
    original = Path("evaluation/persona-corpus-transfer")
    checked(original / "panel.json", trap["panel_sha256"])
    catalog = checked(original / "synonyms.json", trap["catalog_sha256"])
    with TemporaryDirectory(prefix="wepwawet-index-") as work:
        database = Path(work) / "graph.sqlite"
        build(database, catalog)
        with open_index(database) as graph:
            lookup = graph.lookup(trap["collection"], trap["question"])
    unresolved = [clause for clause in trap["unresolved"] if span(trap["question"], clause)]
    rows.append({"id": trap["case"], "question": trap["question"], "lookup": lookup,
                 "unresolved": unresolved, "verified_request": None, "native": None,
                 "state": "lookup_only",
                 "matched": lookup["status"] == trap["expected_lookup"]
                 and unresolved == trap["unresolved"] and trap["expected_request"] is None})
    result = {"native_pin": freeze["native_pin"], "matches": sum(r["matched"] for r in rows),
              "executions": len(rows), "rows": rows}
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, ensure_ascii=False, indent=2)
        out.write("\n")
    for row in rows:
        print(row["id"], row["state"], row["matched"])
    return int(result["matches"] != result["executions"])


if __name__ == "__main__":
    raise SystemExit(main())
