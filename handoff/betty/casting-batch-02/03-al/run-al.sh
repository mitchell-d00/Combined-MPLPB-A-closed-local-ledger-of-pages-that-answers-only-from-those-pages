set -euo pipefail
d=$1
src=$2
copies=$3
mkdir -p "$d"
ln -s "$copies/original.zip" "$d/original.zip"
ln -s "$copies/review.zip" "$d/review.zip"
python3 "$src/review.py" "$d" "$src/PINS.json" > "$d/positive.stdout" 2> "$d/positive.stderr"
printf '%s\n' 0 > "$d/positive.exit"
python3 - "$src/PINS.json" "$d/changed.json" <<'PY'
import json,sys
from pathlib import Path
j=json.loads(Path(sys.argv[1]).read_text());j['original']='0'*64
Path(sys.argv[2]).write_text(json.dumps(j)+'\n')
PY
set +e
python3 "$src/review.py" "$d" "$d/changed.json" > "$d/contrast.stdout" 2> "$d/contrast.stderr"
code=$?
set -e
printf '%s\n' "$code" > "$d/contrast.exit"
test "$code" = 2
grep -q 'outer SHA-256 mismatch' "$d/contrast.stdout"
