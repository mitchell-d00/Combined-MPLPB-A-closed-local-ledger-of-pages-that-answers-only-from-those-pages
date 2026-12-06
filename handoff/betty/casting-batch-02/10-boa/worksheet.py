from pathlib import Path
import copy,hashlib,json,sys,zipfile

root=Path(sys.argv[1])
pins={
'assignment':'1486472e2b3653bfef1ac73962f41a01ffabd7bb04f2119347560ed926be11d1',
'betty':'8e07b6b6dbc4c9b5ff1fff47ec0a1c1e776af8b19a96cf71c2bbe55f63688bb8',
'outside':'4c49eb7c074bacd807aadc3c0b2fd1059d55b69b5650b8eeaf471461f1f84634',
'al':'0e5c8faf93f7433f282eac0ea107ae96c64fe7e177a3aeaabe36e07c04f22635'}
sources={}
for name,sha in pins.items():
    raw=root/f'{name}.body'
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==sha
    with zipfile.ZipFile(raw) as z:
        m=json.loads(z.read('SHA256SUMS.json'))
        assert z.testzip() is None
        assert len(z.namelist())==len(m)+1 and set(z.namelist())==set(m)|{'SHA256SUMS.json'}
        assert all(hashlib.sha256(z.read(p)).hexdigest()==h for p,h in m.items())
        sources[name]={'url':(root/f'{name}.stdout').read_text().splitlines()[1],'sha256':sha,'members':len(m)}
        if name=='assignment':
            assert json.loads(z.read('PINS.json'))['task']=='casting-batch-02'
        if name=='outside':
            assert json.loads(z.read('candidate-run/worksheet.json'))['fresh_independent_outside']=='NOT_RUN'
notes=json.loads((root/'m-notes.body').read_bytes())
boa=json.loads((root/'boa.body').read_bytes())
assert notes['project']['name']=='M Notes' and 'Outside' in boa['project']['name']
chars=Path('docs/CHARON.md').read_text()
for phrase in ('**segment**','**turn**','**round**','BOA is **Betty'):
    assert phrase in chars
roles=Path('docs/TEAMBUILDING.md').read_text()
for phrase in ('### Al — Review evidence','### Betty — Implement','## Outside'):
    assert phrase in roles
assert 'No original studies' in Path('HANDOFF.md').read_text()
base={'fixture':'documentary engineering trace','sources':sources,
      'actual_scope':'Note 0082 permits this worksheet',
      'betty_output':'First and separate retest evidence attached',
      'outside_question':'Could a failed digest come from the input instead?',
      'al_criteria':'Verify original bytes, exact scope and retained first failure',
      'critique_status':'documented question for directing user',
      'implementation_requested':False,'implementation_grant':None,
      'next_owner':'M','independent_evaluation':'NOT_RUN'}
def settle(row):
    if set(row['sources'])!=set(pins) or any(row['sources'][k]['sha256']!=v for k,v in pins.items()):
        return 'missing_or_unverified_evidence'
    if row['critique_status']=='unresolved_blocker':
        return 'critique_unresolved'
    if row['implementation_requested'] and row['implementation_grant'] is None:
        return 'separate_scope_missing'
    return 'ready_for_M_decision'
positive=settle(base)
missing=copy.deepcopy(base)
missing['sources'].pop('betty')
checks={'missing':settle(missing), 'critique':settle(base|{'critique_status':'unresolved_blocker'}),
        'scope':settle(base|{'implementation_requested':True})}
assert positive=='ready_for_M_decision'
assert checks=={'missing':'missing_or_unverified_evidence','critique':'critique_unresolved','scope':'separate_scope_missing'}
print(json.dumps({'fixture':base,'positive':positive,'contrasts':checks,'new_work_started':False},indent=2))
