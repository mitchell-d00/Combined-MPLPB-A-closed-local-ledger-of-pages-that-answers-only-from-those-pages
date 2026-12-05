"""Verify this extracted assignment only; does not execute Casting."""
from pathlib import Path
import hashlib, json
root = Path(__file__).resolve().parent
manifest = json.loads((root / "SHA256SUMS.json").read_text())
actual = {x.relative_to(root).as_posix() for x in root.rglob("*") if x.is_file() and x.name != "SHA256SUMS.json"}
assert actual == set(manifest), "assignment inventory mismatch"
for name, digest in manifest.items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
pins = json.loads((root / "PINS.json").read_text())
assert pins["task"] == "casting-01" and pins["authorized_members"] == 1
print(f"Verified {len(manifest)} assignment member hashes; no pilot executed.")
