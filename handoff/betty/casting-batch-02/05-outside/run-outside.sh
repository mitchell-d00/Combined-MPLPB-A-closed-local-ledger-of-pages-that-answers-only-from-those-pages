set -euo pipefail
D=$1
mkdir -p "$D"
for spec in 'public:https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/projects/al-betty-outside.json' 'artifact:https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/f8f8bf6c36ecbad84b316577c9898ea00cefa865/handoff/betty/casting-batch-02/04-betty/betty-evidence.zip'; do
 n=${spec%%:*}; u=${spec#*:}
 printf '%s\n' "curl -fsSL $u" > "$D/$n.command"
 date -u +%FT%TZ > "$D/$n.started"
 curl -fsSL --max-time 30 -o "$D/$n.body" -w '%{http_code}\n%{url_effective}\n' "$u" > "$D/$n.stdout" 2> "$D/$n.stderr"
 printf '%s\n' "$?" > "$D/$n.exit"
done
