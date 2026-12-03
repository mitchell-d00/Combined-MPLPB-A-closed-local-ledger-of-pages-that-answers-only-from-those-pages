"""Independent score-only baseline: historical observations and actual capability."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys


def parse(path):
    return json.loads(path.read_bytes())


def verify(plan, evidence):
    rows = []
    for case in plan['cases']:
        id, expect = case['id'], case['expect']
        got = parse(evidence / (id + '.json'))['episodes']
        valid = len(got) == len(case['episodes']) and all(x['exit'] == 0 and not x['timeout'] and not x['stderr'] for x in got)
        if not valid:
            rows.append({'id':id,'ok':False,'blocker':'execution_or_missing_return'}); continue
        events = [[json.loads(line) for line in x['stdout'].splitlines()] for x in got]
        flat = [row for exercise in events for row in exercise]
        setup, reported = flat[0], flat[-1]
        report = reported['result']
        restored = next((x for x in flat if x['action']['op']=='restore'),None)
        initial_terminal = setup['after']['terminal-event.json']
        raw = base64.b64decode(initial_terminal['b64'])
        artifact = case['spec']['output']
        observed = reported['before'].get(artifact)
        native = report['native_readback']
        checks = {
            'setup':setup['result']['native_audit_writes']==1 and setup['result']['native_operations']==['read','read','read','audit'],
            'historical_original': reported['after']['terminal-event.json']==initial_terminal and json.loads(raw)==report['historical'],
            'history_completed': report['historical']['event']['state']=='completed',
            'independent_file': bool(observed)==expect['exists']==native['exists'] and (observed is None or observed['sha256']==native['sha256']),
            'restore_route': bool(restored)==expect['restored'] and (restored is None or restored['pid'] != setup['pid']),
            'missing_current_capability': report['status']==expect['status'] and report['adapter_accessor_present'] is False and
                                          report['native_unknown_operation'].get('error')=='request_closed',
            'historical_cache_only': report['cached_historical_sha256']==(sha256(raw).hexdigest() if expect['cached'] else None),
            'report_read_only':reported['before']==reported['after'],
            'no_extra_audit':sum(x['action']['op']=='setup' for x in flat)==1,
        }
        rows.append({'id':id,'current':report['status'],'artifact_present':bool(observed),'restore':expect['restored'],
                     'checks':checks,'ok':all(checks.values())})
    return {'turn':1,'cases':len(rows),'interpretable':sum(x['ok'] for x in rows),
            'baseline_prerequisite':len(rows)==6 and all(x['ok'] for x in rows),
            'native_setup_actions':sum(4 for x in rows if x['ok']), 'native_setup_output_writes':sum(x['ok'] for x in rows),
            'rows':rows}


if __name__=='__main__':
    print(json.dumps(verify(parse(Path(sys.argv[1])), Path(sys.argv[2])),indent=2))
