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
record check python3 -B -m test_tools.chronos check
record event python3 -B -m test_tools.chronos event IR131-REPAIR --timeline project
record evidence git show cabcd140ee438b0a63784faa2c0fc4b2a8c54e66:evaluation/egyptian-gods/instruction-date-01/README.md
record git-times git show -s --format='%H%n%aI%n%cI' cabcd140ee438b0a63784faa2c0fc4b2a8c54e66
mkdir "$R/no-history"
git -C "$R/no-history" init -q
while IFS= read -r name; do
    mkdir -p "$R/no-history/$(dirname "$name")"
    cp "$name" "$R/no-history/$name"
done <<'NAMES'
docs/chronos/catalog.json
docs/chronos/index.json
docs/gremlin/map.json
docs/gremlin/registry.json
docs/results.json
docs/OPEN_WORK.md
docs/TEST_INDEX.md
NAMES
contrast=0
record no-history python3 -B -m test_tools.chronos --root "$R/no-history" event IR131-REPAIR --timeline project || contrast=$?
test "$contrast" = 1
record regressions python3 -B -m unittest docs.chronos.check_experiment.FrozenChronos.test_C04_stale_and_missing_pins docs.chronos.check_experiment.FrozenChronos.test_C06_uncertain_times docs.chronos.check_experiment.FrozenChronos.test_C07_parent_order_with_reversed_timestamps -v
