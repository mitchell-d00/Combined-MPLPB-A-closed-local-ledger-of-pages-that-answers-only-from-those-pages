"""Score-only entry point for the frozen fresh transfer packet."""
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "02-progress"))
from score import score

def load(path):
    return json.loads(Path(path).read_text())

result = score(load(sys.argv[1]), load(here / "rubric.json"))
print(json.dumps(result, indent=2)+"\n", end="")
