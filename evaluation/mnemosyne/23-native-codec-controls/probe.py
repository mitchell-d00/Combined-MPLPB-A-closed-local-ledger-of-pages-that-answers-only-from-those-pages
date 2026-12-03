"""Read-only actual adapter verification in an isolated process."""
from base64 import b64decode
from pathlib import Path
import json
import os
import sys
from types import SimpleNamespace

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'21-host-route-storage-baseline'))
from host import Host, ProofChecker, raw_sha256
from storage import verify_scope

root = Path(sys.argv[1]).resolve(strict=True)
case = json.load(sys.stdin)
observed = verify_scope(Path(os.environ['TMPDIR']), root, int(sys.argv[2]))
if case['domain'] == 'native':
    native = SimpleNamespace(contract=json.loads((root/'contract.json').read_bytes()))
    host = Host(native,root,{})
    try:
        envelope = host.historical()
    except ValueError as error:
        verdict = {'status':'rejected','reason':str(error)}
    else:
        verdict={'status':'accepted','request':native.contract['request_id'],'namespace':native.contract['host_namespace'],
                 'native_event_sha256':envelope['sha256'],'native_contract_sha256':host.contract_pin}
else:
    proof = case['proof']
    contract,candidate,receipt = (b64decode(proof[key],validate=True) for key in ('contract','candidate','receipt'))
    pin = raw_sha256(receipt)
    observed_proof = ProofChecker({pin:receipt},root,contract).report(candidate,pin)
    assert observed_proof['status']=='proof_checked'
    verdict={'status':'accepted','contract_sha256':raw_sha256(contract),'candidate_sha256':raw_sha256(candidate),'receipt_sha256':pin}
print(json.dumps({'id':case['id'],'result':verdict,'pid':os.getpid(),'root':observed},sort_keys=True))
