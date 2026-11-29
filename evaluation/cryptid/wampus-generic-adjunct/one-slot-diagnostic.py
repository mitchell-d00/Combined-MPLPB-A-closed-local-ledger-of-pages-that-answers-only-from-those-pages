import json
from pathlib import Path
import runpy
import sys
import traceback

runner, packet, mode = sys.argv[1:]
run = runpy.run_path(runner)['run']
case = next(row for row in json.loads(Path(packet).read_bytes()) if row['id']=='DEV-BUDGET-ONE')
if mode=='direct':
    case['question'] = case['question'].split(', ', 1)[1]
try:
    result = run(case)
except KeyError as error:
    assert error.args == ('verification',)
    traceback.print_exc()
else:
    answer = result['answer']
    print(answer['kind'],answer['diagnostic']['code'],len(answer['claims']))
