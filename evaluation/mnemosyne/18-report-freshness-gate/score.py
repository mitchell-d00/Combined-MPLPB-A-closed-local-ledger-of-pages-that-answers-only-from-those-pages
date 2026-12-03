"""Score the retained nine-case result without running validation."""
import importlib.util
import json
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('freshness_score', here.parent / '17-report-freshness-baseline/score.py')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
print(json.dumps(base.score(here / 'packet', Path(sys.argv[1])), indent=2))
