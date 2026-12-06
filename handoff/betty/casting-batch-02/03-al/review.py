import hashlib,json,sys,zipfile
from pathlib import Path
work=Path(sys.argv[1])
pins=json.loads(Path(sys.argv[2]).read_bytes())
def verify(name):
    file=work/(name+'.zip')
    if hashlib.sha256(file.read_bytes()).hexdigest()!=pins[name]:
        raise ValueError(name+' outer SHA-256 mismatch')
    z=zipfile.ZipFile(file)
    entries=dict((n,h) for h,n in (line.split('  ',1) for line in z.read('SHA256SUMS').decode().splitlines()))
    assert z.testzip() is None and len(z.namelist())==len(entries)+1 and set(z.namelist())==set(entries)|{'SHA256SUMS'}
    assert all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in entries.items())
    return z,len(entries)
try:
    original,n=verify('original')
    review,r=verify('review')
except (OSError,ValueError,AssertionError) as e:
    print(json.dumps({'claim':'unverified','reason':str(e),'grade_awarded':False}))
    raise SystemExit(2)
result=json.loads(review.read('REVIEW.json'))
metrics=result['retained_results']
assert n==75 and r==10 and metrics['first_candidate']['python'].startswith('29/30') and metrics['retest']['python']=='30/30'
stderr=original.read('first/python.stderr').decode()
assert 'test_history_reports_retained_head_without_live_verification' in stderr
(work/'retained-first-error.txt').write_text(stderr)
(work/'reviewed-disposition.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'claim':'The extracted Charon retest passed 30 selected Python tests.',
 'scope':'Stored engineering measurement, with original 29/30 first outcome preserved.',
 'verified_member_counts':[n,r],'uncertainty':'No naive-user time, success rate, or independent Outside result.',
 'proposed_next_check':'If authorized, use one new public unrelated-PR distractor and inspect whether the exact assigned head and verified evidence are selected instead. Keep actual permission scope constant.',
 'would_support':'A bounded verified selection on that fixture.',
 'would_disconfirm':'Selecting the distractor, guessing a pin, or advancing with missing evidence.',
 'next_owner':'M decides scope; this is Betty checking a worksheet, not an Al judgment.'},indent=2))
