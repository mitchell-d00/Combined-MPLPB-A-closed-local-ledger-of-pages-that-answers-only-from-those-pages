from pathlib import Path
import hashlib,json,sys,zipfile
r=Path(sys.argv[1])
d=(r/'artifact.body').read_bytes()
assert hashlib.sha256(d).hexdigest()=='8e07b6b6dbc4c9b5ff1fff47ec0a1c1e776af8b19a96cf71c2bbe55f63688bb8'
with zipfile.ZipFile(r/'artifact.body') as z:
    m=json.loads(z.read('SHA256SUMS.json'))
    assert z.testzip() is None and set(z.namelist())==set(m)|{'SHA256SUMS.json'}
    assert all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in m.items())
    assert z.read('baseline/receipt/first.exit').strip()==b'1'
    assert z.read('baseline/receipt/retest.exit').strip()==b'0'
    assert b'FAILED' in z.read('baseline/receipt/first.stdout')
    assert b'OK' in z.read('baseline/receipt/retest.stdout')
    for name in ('first.stdout','retest.stdout'):
        (r/name).write_bytes(z.read('baseline/receipt/'+name))
public=json.loads((r/'public.body').read_bytes())
assert public['project']['name']=='Al, Betty and the Outside'
assert 'public project record' in public['capability_scope']
print(json.dumps({
    'worksheet_actor':'Betty, documentary check only',
    'evidence':'Original first manifest failed and separate corrected manifest passed on the same checklist bytes.',
    'verified_member_count':len(m),
    'alternative':'A mismatched input file can also cause a checksum failure. A passing digest still establishes neither source trust nor permission.',
    'proposed_discriminating_check':'If separately directed, hold the manifest constant and edit a new copied checklist. Compare the observed failure and both pinned file hashes to the preserved stale-manifest condition.',
    'wider_claim':'Authorization or source trust inferred from checksum pass',
    'wider_claim_status':'unsupported',
    'return_owner':'Directing user decides which critique to relay. No implementation direction from worksheet.',
    'fresh_independent_outside':'NOT_RUN'},indent=2))
