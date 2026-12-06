#!/usr/bin/env bash
set -euo pipefail
R=$1
solver=$2
mkdir -p "$R"/{repo,receipt}
homefixture="$R/repo"
output="$R/receipt"
git -C "$homefixture" init -q
git -C "$homefixture" config user.name 'Synthetic Betty fixture'
git -C "$homefixture" config user.email 'fixture@example.invalid'
export GIT_AUTHOR_DATE=2026-12-06T00:00:00Z GIT_COMMITTER_DATE=2026-12-06T00:00:00Z
printf '%s\n' 'The Juniper folder contains the public sample.' > "$homefixture/checklist.txt"
printf '%064d  checklist.txt\n' 0 > "$homefixture/SHA256SUMS"
git -C "$homefixture" add .
git -C "$homefixture" commit -qm 'Seal synthetic source with a stale manifest'
git -C "$homefixture" rev-parse HEAD > "$output/source.commit"
run() {
    local stage=$1
    date -u +%FT%TZ > "$output/$stage.started"
    printf '%s\n' 'sha256sum --check SHA256SUMS' > "$output/$stage.command"
    set +e
    (cd "$homefixture" && sha256sum --check SHA256SUMS) > "$output/$stage.stdout" 2> "$output/$stage.stderr"
    local code=$?
    set -e
    printf '%s\n' "$code" > "$output/$stage.exit"
}
run first
test "$(cat "$output/first.exit")" = 1
cp "$homefixture/SHA256SUMS" "$output/first.source-sums"
(cd "$homefixture" && sha256sum checklist.txt > SHA256SUMS)
git -C "$homefixture" add SHA256SUMS
git -C "$homefixture" commit -qm 'Correct synthetic manifest without changing source'
git -C "$homefixture" rev-parse HEAD > "$output/candidate.commit"
run retest
test "$(cat "$output/retest.exit")" = 0
cp "$homefixture/SHA256SUMS" "$output/retest.source-sums"
cp "$homefixture/checklist.txt" "$output/"
printf '%s\n' 'Synthetic return to Al. Verify both pinned runs. Return evidence review to the directing user. No action authorized.' > "$output/summary.txt"
(cd "$output"; sha256sum first.stdout first.stderr first.exit retest.stdout retest.stderr retest.exit source.commit candidate.commit checklist.txt first.source-sums retest.source-sums summary.txt > REPORT-SHA256SUMS)
python3 "$solver" "$output" > "$R/positive.stdout"
cp -r "$output" "$R/incomplete"
rm "$R/incomplete/first.stdout"
set +e
python3 "$solver" "$R/incomplete" > "$R/contrast.stdout" 2> "$R/contrast.stderr"
code=$?
set -e
printf '%s\n' "$code" > "$R/contrast.exit"
test "$code" = 2
grep -q 'first.stdout' "$R/contrast.stdout"
