set -euo pipefail
R=$1
mkdir -p "$R"
raw=https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages
function get {
    local n=$1
    local u=$2
    printf '%s\n' "curl -fsSL $u" > "$R/$n.command"
    date -u +%FT%TZ > "$R/$n.started"
    curl -fsSL --max-time 35 -o "$R/$n.body" -w '%{http_code}\n%{url_effective}\n' "$u" > "$R/$n.stdout" 2> "$R/$n.stderr"
    printf '%s\n' "$?" > "$R/$n.exit"
}
get m-notes 'https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/projects/m-notes.json'
get boa 'https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/projects/al-betty-outside.json'
get assignment "$raw/ee78f37c000e36368b144bde9d44b0d7891c203b/handoff/al-notes/packets/0082/casting-batch-02.zip"
get betty "$raw/f8f8bf6c36ecbad84b316577c9898ea00cefa865/handoff/betty/casting-batch-02/04-betty/betty-evidence.zip"
get outside "$raw/97a8b19afe862c516c9cc7e010eb24c7a5f13f3d/handoff/betty/casting-batch-02/05-outside/outside-evidence.zip"
get al "$raw/5b72e7d62878c42f183dfd7923979a87ff8ac531/handoff/betty/casting-batch-02/03-al/al-evidence.zip"
