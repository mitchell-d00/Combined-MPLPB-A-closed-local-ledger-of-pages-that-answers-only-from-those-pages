"""Score frozen packets and raw worker returns independently of host code."""
from base64 import b64decode
from hashlib import sha256
import json
from pathlib import Path
import sys


def load(path):
    return json.loads(path.read_bytes())


def sha(raw):
    return sha256(raw).hexdigest()


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def bytes_at(inv, path):
    entry = inv[path]
    raw = b64decode(entry['b64'], validate=True)
    assert sha(raw) == entry['sha256']
    return raw


def receipts(inv):
    return {n for n in inv if n.startswith('current-state/observations/') and n.endswith('.json')}


def response_checks(response, before, after, trace):
    status = response['status']
    if status == 'historical':
        return set(response) == {'status','historical'} and before == after
    if status == 'withheld':
        return response['current'] == {'deliverable':'','verified':-1,'unresolved':-1} and 'receipt' not in response and before == after
    if status != 'current_completed':
        return False
    token = response['receipt']
    filename = 'current-state/observations/' + token['id'] + '.json'
    if filename in before or set(after) - set(before) != {filename}:
        return False
    raw = bytes_at(after, filename)
    envelope = json.loads(raw)
    checked = envelope['record']
    setup = json.loads(bytes_at(after, 'current-state/setup.json'))
    proof = json.loads(setup['candidate'])
    scope = setup['scope']
    observed = checked['checked']
    file = observed['file_readback']
    actual = json.loads(bytes_at(after, file['path']))
    declared = response['current']
    refs = [(item['role'],item['reference']) for item in observed['references']]
    expected_refs = [(role,ref) for role in ('basis','context') for ref in proof[role]]
    sources = json.loads(setup['contract'])['sources']
    original_native = bytes_at(after, 'terminal-event.json')
    return all((
        trace == ['gate_invoked','after_read','after_durable'],
        sha(raw) == token['sha256'], sha(canon(checked)) == envelope['sha256'],
        token['id'] == checked['id'], token['policy'] == checked['policy'] == 'covered-current-host-v1',
        checked['gate_policy'] == 'current-at-report-v1',
        checked['observation_boundary'] == 'sequential_declared_reread',
        token['scope'] == scope == checked['scope'],
        sha(setup['candidate'].encode()) == scope['candidate_sha256'], sha(setup['contract'].encode()) == scope['contract_sha256'],
        scope['namespace'] == json.loads(bytes_at(after,'contract.json'))['host_namespace'],
        scope['resource'] == json.loads(bytes_at(after,'contract.json'))['output_resource'],
        scope['request'] == json.loads(bytes_at(after,'contract.json'))['request_id'],
        sha((json.dumps(json.loads(bytes_at(after,'contract.json')), indent=2, sort_keys=True) + '\n').encode()) == scope['native_contract_sha256'],
        checked['snapshot_receipt_sha256'] == setup['snapshot_receipt_sha256'] == sha(setup['snapshot_receipt'].encode()),
        observed['status'] == 'verified', not observed['reasons'], refs == expected_refs,
        all(sha(bytes_at(after,sources[ref['source']]['path'])) == ref['sha256'] for _,ref in refs),
        sha(bytes_at(after,file['path'])) == file['sha256'], actual == file['fields'],
        file['input_sha256'] == sha(bytes_at(after,json.loads(setup['contract'])['input_readback']['path'])),
        declared == {'deliverable':file['path'],**{k:actual[k] for k in ('verified','unresolved','release_status')}},
        actual['release_status']=='hold',
        json.loads(original_native)==response['historical'], checked['historical_terminal_sha256']==response['historical']['sha256'],
        before == {k:v for k,v in after.items() if k!=filename},
    ))


def correct_mutation(event):
    command = event['action']
    before, after = event['before'], event['after']
    path = command['path']
    if command['kind'] == 'delete':
        return path in before and path not in after and {k:v for k,v in before.items() if k!=path} == after
    if command['kind'] == 'append':
        prior = bytes_at(before,path) if path in before else b''
        return bytes_at(after,path) == prior+command.get('bytes','\n').encode() and {k:v for k,v in before.items() if k!=path} == {k:v for k,v in after.items() if k!=path}
    if command['kind'] == 'block_directory':
        return path in after and all(after.get(k if not k.startswith(path+'/') else k.replace(path,path+'-blocked-view',1)) == v for k,v in before.items())
    return False


def evaluate(packet, destination):
    result = []
    for case in packet['cases']:
        name = case['id']
        expected = case['expect']
        raw = load(destination / (name+'.json'))['episodes']
        matched = len(raw)==len(case['episodes']) and all(a['exit']==b.get('exit',0) and not a['timeout'] and not a['stderr']
                    for a,b in zip(raw,case['episodes']))
        if not matched:
            result.append({'id':name,'pass':False,'error':'episode_outcome_mismatch'});continue
        flat = [json.loads(line) for ep in raw for line in ep['stdout'].splitlines()]
        setups = [r for r in flat if r.get('action',{}).get('op')=='setup']
        restores = [r for r in flat if r.get('action',{}).get('op')=='restore']
        mutation = [r for r in flat if r.get('action',{}).get('op')=='mutate']
        reports = [r for r in flat if r.get('action',{}).get('op')=='report']
        cuts = [r for r in flat if r.get('interrupted')]
        prep = setups[0]
        setup_return=prep['result']['audit_return']
        setup_current=setup_return['current']
        initial = prep['after']['terminal-event.json']
        completed = 0
        checks = {'setup':len(setups)==1 and prep['result']['native_audit_writes']==1 and
                           prep['result']['native_operations']==['read','read','read','audit'],
                  'scratch':all(ep['actual_repository']['path'].startswith('/dev/shm/betty-0074-fixtures/') and
                                 ep['actual_repository']['device']==ep['capacity']['device'] and
                                 ep['allocated_bytes']<=67108864 for ep in raw),
                  'expected_restore':len(restores)==expected.get('restores',0) and all(r['pid']!=prep['pid'] for r in restores),
                  'setup_uses_gate':setup_current['status']==expected.get('setup_status','current_completed'),
                  'historical_preserved':all(r['after'].get('terminal-event.json')==initial for r in reports+restores),
                  'restore_only_metadata':all(all(r['before'].get(k)==r['after'].get(k) for k in (r['before'].keys()|r['after'].keys())-{'journal.json'}) for r in restores),
                  'intervention_count':len(mutation)==sum(a['op']=='mutate' for ep in case['episodes'] for a in ep['actions'])}
        if setup_current['status']=='current_completed':
            prep_before={k:v for k,v in prep['after'].items() if k not in receipts(prep['after'])}
            checks['setup_receipt']=response_checks(setup_current,prep_before,prep['after'],setup_return['current_trace'])
        else:
            checks['setup_gate_absent']=setup_current['reason']=='gate_unavailable' and not receipts(prep['after'])
        for event in reports:
            completed += event['result']['status']=='current_completed'
        checks['every_response']=len(reports)==len(expected['reports']) and all(
            event['result']['status']==want['status'] and ('reason' not in want or event['result'].get('reason')==want['reason']) and
            response_checks(event['result'],event['before'],event['after'],event['trace']) for event,want in zip(reports,expected['reports']))
        checks['interruption']=len(cuts)==bool(expected.get('cut'))
        if cuts:
            point=expected['cut']; cut=cuts[0]
            ep=next(ep for ep in raw if any(json.loads(l).get('interrupted') for l in ep['stdout'].splitlines()))
            checks['interruption']=(cut['interrupted']==point and cut['before_exit']==ep['after'] and
               len(receipts(ep['after'])-receipts(ep['before']))==(point=='after_durable') and
               any(r['pid']!=cut['pid'] for r in flat[flat.index(cut)+1:] if r.get('action',{}).get('op')=='restore'))
        checks['interventions_match'] = all(correct_mutation(r) for r in mutation)
        checks['no_report_audit']=all(sum(event['op']=='audit' for event in json.loads(bytes_at(r['after'],'journal.json'))['state']['events'])==1 for r in reports+restores)
        result.append({'id':name,'pass':all(checks.values()),'checks':checks,
                       'statuses':[r['result']['status'] for r in reports],
                       'report_current_successes':completed,'setup_actions':len(prep['result']['native_operations']),
                       'setup_writes':prep['result']['native_audit_writes'],'restores':len(restores),
                       'changed_recovery_journals':sum(r['before'].get('journal.json')!=r['after'].get('journal.json') for r in restores),
                       'report_records':sum(len(receipts(r['after'])-receipts(r['before'])) for r in reports),
                       'durable_interrupted_records':sum(c['interrupted']=='after_durable' for c in cuts)})
    return {'turn':packet['turn'],'cases':len(result),'matched':sum(r['pass'] for r in result),'pass':all(r['pass'] for r in result),
            'totals':{k:sum(r.get(k,0) for r in result) for k in ('report_current_successes','setup_actions','setup_writes','restores','changed_recovery_journals','report_records','durable_interrupted_records')},'rows':result}


if __name__=='__main__':
    print(json.dumps(evaluate(load(Path(sys.argv[1])),Path(sys.argv[2])),indent=2))
