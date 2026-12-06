#!/usr/bin/env bash
set -euo pipefail
run=$1
record() {
    local name=$1
    shift
    date -u +%FT%TZ > "$run/$name.started"
    printf '%q ' "$@" > "$run/$name.command"
    printf '\n' >> "$run/$name.command"
    set +e
    "$@" > "$run/$name.stdout" 2> "$run/$name.stderr"
    local result=$?
    set -e
    printf '%s\n' "$result" > "$run/$name.exit"
    date -u +%FT%TZ > "$run/$name.finished"
    return "$result"
}
record check python3 -B -m test_tools.gremlin check
record show python3 -B -m test_tools.gremlin show ledger
record impact python3 -B -m test_tools.gremlin impact mplpb_combined/ledger.py
record contrast python3 -B -m unittest tests.test_gremlin.GremlinTests.test_changed_source_is_rejected_as_stale tests.test_gremlin.GremlinTests.test_proposed_dependency_never_becomes_established_impact -v
