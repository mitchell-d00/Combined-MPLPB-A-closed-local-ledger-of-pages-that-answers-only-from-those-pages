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
python3 - "$R" <<'PY'
import json,sys
from pathlib import Path
r=Path(sys.argv[1])
first={'id':'synthetic-garden-fixture','turn':'synthetic-only','actor':'Betty','phase':'returned',
       'observed_at':'2026-12-06T00:00:00Z','summary':'Synthetic fixture only. No actual work is asserted.',
       'evidence':['https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/749d7807f72daa997f5ef7a6c03ea4a3ee8e9856'],'visibility':'open'}
for name,event in {'open':first,'altered':first|{'summary':'Different synthetic text for the same fixture ID.'},
                   'held':first|{'id':'synthetic-nonsecret-held','visibility':'blind'}}.items():
    (r/(name+'.json')).write_text(json.dumps(event,indent=2)+'\n')
PY
record append python3 -B -m tools.imp_ticker append --event "$R/open.json" --feed "$R/fixture-feed.json"
cp "$R/fixture-feed.json" "$R/first-feed.json"
record verify python3 -B -m tools.imp_ticker check --feed "$R/fixture-feed.json"
record duplicate python3 -B -m tools.imp_ticker append --event "$R/open.json" --feed "$R/fixture-feed.json"
cmp "$R/first-feed.json" "$R/fixture-feed.json"
altered=0
record altered python3 -B -m tools.imp_ticker append --event "$R/altered.json" --feed "$R/fixture-feed.json" || altered=$?
test "$altered" = 1
cmp "$R/first-feed.json" "$R/fixture-feed.json"
held=0
record held python3 -B -m tools.imp_ticker append --event "$R/held.json" --feed "$R/fixture-feed.json" || held=$?
test "$held" = 1
cmp "$R/first-feed.json" "$R/fixture-feed.json"
record final-verify python3 -B -m tools.imp_ticker check --feed "$R/fixture-feed.json"
