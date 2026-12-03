"""Reproduce the first eight retained outcomes, without scoring the incomplete packet."""
import json
from pathlib import Path
import runpy
p=Path(__file__).resolve().parent
packet=json.loads((p.parent/'packet.json').read_bytes())
base=p.parents[1]/'23-native-codec-controls/host_score.py'
scorer=runpy.run_path(str(base))['evaluate']
first=p/'first'
retained=set(x.stem for x in first.glob('*.json'))
subset=[row for row in packet['cases'] if row['id'] in retained]
assert len(packet['cases'])==10 and len(subset)==8
unretained=[row['id'] for row in packet['cases'] if row['id'] not in retained]
assert unretained==['missing-observation-record','irrelevant-file']
log=(p/'first.log').read_text()
assert 'NotADirectoryError' in log and 'missing-observation-record/current-state/observations/' in log
partial=scorer({**packet,'cases':subset},first)
result={'status':'TECHNICAL_BLOCKER','frozen_packet_cases':len(packet['cases']),
        'retained_first_returns':len(subset),'partial_rows_matched':partial['matched'],
        'full_first_score':'NOT_AVAILABLE','unretained_by_case':{'missing-observation-record':'runner_abort_before_evidence_retention',
        'irrelevant-file':'not_started'},'verified_totals_from_retained_rows_only':partial['totals'],'rows':partial['rows']}
print(json.dumps(result,indent=2))
