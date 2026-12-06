#!/usr/bin/env bash
set -euo pipefail
R=$1
repos=https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages
for spec in 'original:a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/RESULTS.md' 'note:494890e74afa02967f112bbb8a57b38022129d9a/handoff/al-notes/0039-janus-possible-paths.md'; do
 n=${spec%%:*}
 u="$repos/${spec#*:}"
 printf '%s\n' "curl -fsSL --max-time 35 $u" > "$R/$n.command"
 date -u +%FT%TZ > "$R/$n.started"
 set +e
 curl -fsSL --max-time 35 -o "$R/$n.body" -w '%{http_code}\n%{url_effective}\n' "$u" > "$R/$n.stdout" 2> "$R/$n.stderr"
 status=$?
 set -e
 printf '%s\n' "$status" > "$R/$n.exit"
 date -u +%FT%TZ > "$R/$n.finished"
 test "$status" = 0
done
