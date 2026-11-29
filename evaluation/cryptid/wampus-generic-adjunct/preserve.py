from pathlib import Path
import json
import subprocess
import sys

study, output = map(Path, sys.argv[1:3])
freeze = json.loads((study / 'FREEZE.json').read_bytes())
if sys.argv[3] == 'assemble':
    cases = [json.loads(subprocess.check_output(['git','show', f"{freeze['baseline']}:{path}"]))
             for path in freeze['consumed_case_paths']]
    with output.open('x') as stream:
        json.dump(cases, stream, indent=2)
else:
    before, after = (json.loads(Path(path).read_bytes()) for path in sys.argv[3:])
    assert before['input_sha256'] == after['input_sha256']
    fields = freeze['consumed_contract_fields']
    rows = []
    for left,right in zip(before['rows'],after['rows'],strict=True):
        assert left['id']==right['id']
        if 'answer' not in left or 'answer' not in right:
            row = dict(id=left['id'], pass_=False, execution_failure=[left.get('error'),right.get('error')])
        else:
            differences = [name for name in fields if left['answer'].get(name)!=right['answer'].get(name)]
            row = dict(id=left['id'], pass_=not differences, differences=differences, kind=right['answer']['kind'])
        rows.append(row)
    with output.open('x') as stream:
        json.dump(rows,stream,indent=2)
        stream.write('\n')
    assert all(row['pass_'] for row in rows)
