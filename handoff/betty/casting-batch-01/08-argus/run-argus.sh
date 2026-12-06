#!/usr/bin/env bash
set -euo pipefail
R=$1
source=$2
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
base=97231bec37df2d40beaece2489015214c94009a7
head=6f2e493d3c04e60617f86d8f2e1e300251b3e606
record positive python3 -B -m test_tools.argus --root "$source" --base "$base" --head "$head" --component argus-pr-watch
record original git -C "$source" show "$head:test_tools/argus.py"
fixture="$R/fixture"
mkdir -p "$fixture/docs/gremlin" "$fixture/docs/departments"
git -C "$fixture" init -q
git -C "$fixture" config user.name 'Argus synthetic fixture'
git -C "$fixture" config user.email 'argus-fixture@example.invalid'
export GIT_AUTHOR_DATE=2026-12-06T00:00:00Z GIT_COMMITTER_DATE=2026-12-06T00:00:00Z
printf '%s\n' 'The Juniper timer reads the room schedule.' > "$fixture/docs/witness.txt"
cp "$fixture/docs/witness.txt" "$R/fixture-first.txt"
python3 - "$fixture" <<'PY'
from pathlib import Path
import json,hashlib,sys
p=Path(sys.argv[1])
map_data={'schema':'gremlin-map-v1','nodes':[{'id':'timer','paths':['docs/timer']},{'id':'schedule','paths':['docs/schedule']}],
          'relations':[{'from':'timer','to':'schedule','kind':'depends_on','basis':'documentation',
                        'evidence':[{'path':'docs/witness.txt','sha256':hashlib.sha256((p/'docs/witness.txt').read_bytes()).hexdigest()}]}]}
(p/'docs/gremlin/map.json').write_text(json.dumps(map_data,indent=2)+'\n')
(p/'docs/departments/components.json').write_text(json.dumps({'exact_overrides':{},'root_components':{'docs':'delivery-operations'}})+'\n')
PY
git -C "$fixture" add .
git -C "$fixture" commit -qm 'Freeze synthetic witness'
first=$(git -C "$fixture" rev-parse HEAD)
printf '%s\n' 'The Juniper timer reads the studio schedule.' > "$fixture/docs/witness.txt"
cp "$fixture/docs/witness.txt" "$R/fixture-changed.txt"
git -C "$fixture" commit -qam 'Change witness bytes while retaining the digest'
changed=$(git -C "$fixture" rev-parse HEAD)
record stale python3 -B -m test_tools.argus --root "$fixture" --base "$first" --head "$changed" --component timer
git -C "$fixture" rm -q docs/witness.txt
git -C "$fixture" commit -qm 'Remove witness'
missing=$(git -C "$fixture" rev-parse HEAD)
record unavailable python3 -B -m test_tools.argus --root "$fixture" --base "$first" --head "$missing" --component timer
git -C "$fixture" status --porcelain > "$R/fixture-status.stdout"
cp "$fixture/docs/gremlin/map.json" "$R/fixture-map.json"
printf '%s\n' "$first" "$changed" "$missing" > "$R/fixture-pins.txt"
