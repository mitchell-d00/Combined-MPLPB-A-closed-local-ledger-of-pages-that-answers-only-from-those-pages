"""Prepare genuine synthetic foreign receipts before the codec-control freeze."""
from base64 import b64decode, b64encode
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

repo = Path(sys.argv[1]).resolve(strict=True)
shared = repo / 'evaluation/mnemosyne'
stage = Path(__file__).resolve().parent
sys.path[:0] = [str(shared), str(shared/'20-host-route-baseline'), str(shared/'21-host-route-storage-baseline')]
from binding_lab import build, complete, saved
from gate import digest, encode
from storage import budget, capacity, verify_scope
from worker import fixture


def wrap(raw):
    return b64encode(raw).decode()


def unpack(field):
    raw = b64decode(field['b64'], validate=True)
    assert digest(raw) == field['sha256']
    return raw


def compact(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


failed = shared / '22-host-mandatory-gate'
raw = json.loads((failed/'evidence/first/unchanged-direct.json').read_bytes())['episodes'][0]['after']
contract_raw = unpack(raw['contract.json']); own = json.loads(contract_raw)
event_raw = unpack(raw['terminal-event.json']); event = json.loads(event_raw)
assert event['sha256'] == digest(encode(event['event']))
assert event['event']['contract_sha256'] == digest(encode(own))
assert digest(unpack(raw['lens-register.json'])) == event['event']['readback']['sha256']
root = Path(os.environ['TMPDIR']).resolve(strict=True)
observed = capacity(root)
base = json.loads((failed/'packet.json').read_bytes())['cases'][0]['spec']
foreign = {}
with TemporaryDirectory(prefix='0075-codec-origin-', dir=root) as scratch:
    work = Path(scratch)
    for id, changes in [('N4', {'request':'scope-lens-foreign-534'}), ('N5', {'namespace':'foreign-instrument-cabinet'})]:
        spec = base | changes
        scope = {'namespace':spec['namespace'],'request_id':spec['request'],'resource':spec['resource']}
        host = build(work/id, fixture(spec), scope, False)
        exact_root = verify_scope(root, host.repository, observed['device'])
        complete(host)
        retained = saved(host)
        envelope = json.loads(retained['terminal-event.json'])
        assert envelope['sha256'] == digest(encode(envelope['event']))
        assert envelope['event']['contract_sha256'] == digest(encode(host.contract))
        assert digest(host.path.read_bytes()) == host.readback()['sha256']
        delta = sorted(key for key in own if own[key] != host.contract.get(key))
        if id == 'N5':
            assert delta == ['host_namespace'], delta
        foreign[id]={'contract':host.contract,'contract_bytes':wrap(encode(host.contract)),
                     'envelope_bytes':wrap(retained['terminal-event.json']),
                     'stored':{k:wrap(v) for k,v in retained.items()},'operations':[e['op'] for e in host.events],
                     'native_output_writes':host.writes,'delta':delta,'root':exact_root}
    assert budget(work) <= observed['fixture_budget_bytes']

proofdir = shared / '18-report-freshness-gate'
trail = json.loads((proofdir/'evidence/first.json').read_bytes())['probes'][0]
proof_contract = (proofdir/'packet/01/contract.json').read_bytes()
proof_candidate = (proofdir/'packet/01/candidate.json').read_bytes()
proof_receipt = compact(trail['validation'])
assert (digest(proof_contract), digest(proof_candidate), digest(proof_receipt)) == (
    trail['contract_sha256'], trail['validation']['candidate_sha256'], trail['validation_sha256'])
assert trail['report']['status']=='proof_checked'
proof = {'contract':wrap(proof_contract),'candidate':wrap(proof_candidate),'receipt':wrap(proof_receipt),
         'contract_sha256':digest(proof_contract),'candidate_sha256':digest(proof_candidate),'receipt_sha256':digest(proof_receipt)}


def native_case(id, expected, *, contract=contract_raw, envelope=event_raw):
    return {'id':id, 'domain':'native','expected':expected,'contract':wrap(contract),'envelope':wrap(envelope)}


expect = {'status':'accepted','request':own['request_id'],'namespace':own['host_namespace'],
          'native_event_sha256':event['sha256'],'native_contract_sha256':digest(encode(own))}
changed_event = {**event, 'event':{**event['event'],'reason':'different event text'}}
changed_contract = {**own,'output_resource':'local/changed-resource'}
wrong_codec = {**event,'sha256':digest(compact(event['event']))}
cases = [native_case('P1',expect),native_case('P2',expect,envelope=json.dumps(event,separators=(',',':')).encode()),
         {'id':'P3','domain':'proof','proof':proof,'expected':{'status':'accepted', **{k:proof[k] for k in ('contract_sha256','candidate_sha256','receipt_sha256')}}},
         native_case('P4',expect),
         native_case('N1',{'status':'rejected','reason':'native_event_seal_mismatch'},envelope=encode(changed_event)),
         native_case('N2',{'status':'rejected','reason':'native_contract_binding_mismatch'},contract=encode(changed_contract)),
         native_case('N3',{'status':'rejected','reason':'native_event_seal_mismatch'},envelope=encode(wrong_codec)),
         native_case('N4',{'status':'rejected','reason':'native_request_binding_mismatch'},envelope=b64decode(foreign['N4']['envelope_bytes'])),
         native_case('N5',{'status':'rejected','reason':'native_contract_binding_mismatch'},envelope=b64decode(foreign['N5']['envelope_bytes'])),
         native_case('N6',{'status':'rejected','reason':'native_envelope_schema_mismatch'},envelope=proof_receipt)]
for name,value in [('packet.json',{'cases':cases,'timeout':20,'device':observed['device']}),('foreign-setup.json',foreign)]:
    with (stage/name).open('x') as stream:
        json.dump(value,stream,indent=2);stream.write('\n')
print('Prepared two real native foreign setups and ten frozen control inputs.')
