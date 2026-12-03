"""Run the unchanged #214 reporter exactly once against the committed baseline."""
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '14-citation-proof-matrix'))
from observe import probe, write_first

write_first(Path(sys.argv[1]), probe(here / 'packet', lambda checker, raw, pin: checker.report(raw, pin)))
