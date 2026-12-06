#!/usr/bin/env bash
set -euo pipefail
R=$1
record() {
    local name=$1
    shift
    date -u +%FT%TZ > "$R/$name.started"
    printf '%q ' "$@" > "$R/$name.command"
    printf '\n' >> "$R/$name.command"
    set +e
    "$@" > "$R/$name.stdout" 2> "$R/$name.stderr"
    local result=$?
    set -e
    printf '%s\n' "$result" > "$R/$name.exit"
    date -u +%FT%TZ > "$R/$name.finished"
    return "$result"
}
fetch() {
    local n=$1
    local u=$2
    record "$n" curl -fsSL --max-time 35 -o "$R/$n.body" -w '%{http_code}\n%{url_effective}\n' "$u"
}
repo=https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages
original="$repo/336272229a3a359d9a0a664eb02bbda204f5e9a0/evaluation/archival-inspection/handoff-matched"
fetch original "$original/evidence/memory/first-return.json"
fetch results "$original/RESULTS.md"
fetch note "$repo/10f40db1835832df512a9984c2d85412063bacfd/handoff/al-notes/0061-al-to-outside-and-betty-preflight.md"
fetch pr "https://api.github.com/repos/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pulls/196"
cmp "$R/original.body" docs/clio/evidence/196-memory-first-return.json
record reconstructed python3 -B docs/clio/check_switches.py
mkdir -p "$R/changed/evidence"
cp docs/clio/continuation-switches.json "$R/changed/"
cp docs/clio/check_switches.py "$R/changed/"
cp docs/clio/evidence/196-memory-first-return.json "$R/changed/evidence/"
printf '\n' >> "$R/changed/evidence/196-memory-first-return.json"
rejection=0
record changed python3 -B "$R/changed/check_switches.py" || rejection=$?
test "$rejection" = 1
cmp "$R/original.body" docs/clio/evidence/196-memory-first-return.json
