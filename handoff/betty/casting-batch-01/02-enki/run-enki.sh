#!/usr/bin/env bash
set -u
record() {
    local name=$1
    shift
    date -u +%FT%TZ > "$run/$name.started"
    printf '%q ' "$@" > "$run/$name.command"
    printf '\n' >> "$run/$name.command"
    "$@" > "$run/$name.stdout" 2> "$run/$name.stderr"
    local result=$?
    printf '%s\n' "$result" > "$run/$name.exit"
    date -u +%FT%TZ > "$run/$name.finished"
    return "$result"
}
run=$(realpath "$1")
mkdir "$run/input" "$run/changed"
cat > "$run/input/dispatch.md" <<'SOURCE'
Record-ID: ENS-301
Subject: Juniper workshop dispatch
Date: 2025-02-14

The Juniper workshop assigned the report to room Elm.
SOURCE
cat > "$run/input/receipt.txt" <<'SOURCE'
Record-ID: ENS-302
Subject: Juniper workshop receipt
References: ENS-301

The Juniper workshop received the dispatch report.
SOURCE
cp "$run/input/"* "$run/changed/"
sed -i 's/room Elm/room Fir/' "$run/changed/dispatch.md"
record sort python3 -B -m mplpb_work.sorter sort "$run/input" --mode compare --output "$run/compare.json" || exit $?
record verified python3 -B -m mplpb_work.sorter verify "$run/compare.json" --sources "$run/input" || exit $?
record peruse python3 -B -m mplpb_work.sorter peruse "$run/compare.json" --sources "$run/input" --max-items 8 || exit $?
record contrast python3 -B -m mplpb_work.sorter verify "$run/compare.json" --sources "$run/changed"
contrast=$?
record final-sha sha256sum "$run/compare.json" || exit $?
[[ $contrast == 2 ]]
