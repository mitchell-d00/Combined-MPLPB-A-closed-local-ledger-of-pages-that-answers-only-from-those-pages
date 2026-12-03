"""Run the frozen prospective current-report candidate once."""
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / '14-citation-proof-matrix'), str(here.parent / '17-report-freshness-baseline')]
from current_report import report
from observe import probe, write_first

write_first(Path(sys.argv[1]), probe(here / 'packet', report))
