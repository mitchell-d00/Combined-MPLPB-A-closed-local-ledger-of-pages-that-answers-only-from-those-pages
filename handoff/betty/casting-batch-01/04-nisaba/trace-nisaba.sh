#!/usr/bin/env bash
set -euo pipefail
D=$1
start=https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/4edbc5681f7b318b3b57f4a1ac4a4aa3761db568
candidate=https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/141374727a0890b163d3e296c61bef8ab4a5b7dc
function fetch {
    local name=$1
    local uri=$2
    printf '%s\n' "curl -fsSL --max-time 35 $uri" > "$D/$name.command"
    date -u +%FT%TZ > "$D/$name.started"
    set +e
    curl -fsSL --max-time 35 -o "$D/$name.body" -w '%{http_code}\n%{url_effective}\n' "$uri" > "$D/$name.stdout" 2> "$D/$name.stderr"
    local status=$?
    printf '%s\n' "$status" > "$D/$name.exit"
    date -u +%FT%TZ > "$D/$name.finished"
    set -e
    return "$status"
}
fetch paper "$start/docs/research/mcphetridge-method/README.md"
fetch evidence "$start/docs/research/mcphetridge-method/evidence.json"
fetch candidate-handoff "$candidate/HANDOFF.md"
fetch archived-ci 'https://api.github.com/repos/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/44767918075'
cmp "$D/paper.body" docs/research/mcphetridge-method/README.md
cmp "$D/evidence.body" docs/research/mcphetridge-method/evidence.json
