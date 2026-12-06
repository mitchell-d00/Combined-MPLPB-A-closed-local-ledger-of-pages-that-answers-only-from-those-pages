#!/usr/bin/env bash
set -euo pipefail
D=$1
mode=$2
domain=https://nabu-observation-index.games-inc-5395.chatgpt.site
repos=https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/e17e1b47c936708e5fc61c645fd3fb83e3c3ecfb
fetch() {
    local name=$1
    local uri=$2
    printf '%s\n' "curl -fsSL --max-time 30 $uri" > "$D/$name.command"
    date -u +%FT%TZ > "$D/$name.started"
    set +e
    curl -fsSL --max-time 30 -D "$D/$name.headers" -o "$D/$name.body" -w '%{http_code}\n%{url_effective}\n' "$uri" > "$D/$name.stdout" 2> "$D/$name.stderr"
    local status=$?
    printf '%s\n' "$status" > "$D/$name.exit"
    date -u +%FT%TZ > "$D/$name.finished"
    set -e
    return "$status"
}
if [[ "$mode" == all ]]; then
    fetch root "$domain/"
    fetch catalog "$domain/api/v1/projects.json"
    fetch shamash "$domain/projects/shamash/"
fi
if [[ "$mode" == evidence ]]; then
    fetch original-receipt "$repos/evaluation/newcomer-navigation/released-verification/verification.json"
    exit 0
fi
fetch project "$domain/api/v1/projects/shamash.json"
fetch guide "$repos/docs/MPLPB.md"
fetch prerequisites "$repos/docs/INSTALLATION.md"
fetch quickstart "$repos/README.md"
fetch original "$repos/evaluation/newcomer-navigation/README.md"
fetch released-contract "$repos/.well-known/mplpb.json"
fetch dated "$repos/handoff/modular-hub-literal-functions/CHANGE-RECORD.json"
fetch original-receipt "$repos/evaluation/newcomer-navigation/released-verification/verification.json"
