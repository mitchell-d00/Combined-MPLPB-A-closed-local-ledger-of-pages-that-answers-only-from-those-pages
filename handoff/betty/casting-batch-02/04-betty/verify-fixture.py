import hashlib,json,re,sys
from pathlib import Path
d=Path(sys.argv[1])
records={n:h for h,n in (line.split('  ',1) for line in (d/'REPORT-SHA256SUMS').read_text().splitlines())}
for filename,digest in records.items():
    member=d/filename
    if not member.is_file() or hashlib.sha256(member.read_bytes()).hexdigest()!=digest:
        print(json.dumps({'status':'incomplete','member':filename,'reason':'Missing or mismatched required first or retest evidence.'}))
        raise SystemExit(2)
old=(d/'source.commit').read_text().strip()
new=(d/'candidate.commit').read_text().strip()
assert old!=new and re.fullmatch('[0-9a-f]{40}',old) and re.fullmatch('[0-9a-f]{40}',new)
assert (d/'first.exit').read_text().strip()=='1' and (d/'retest.exit').read_text().strip()=='0'
assert 'FAILED' in (d/'first.stdout').read_text() and 'OK' in (d/'retest.stdout').read_text()
assert hashlib.sha256((d/'checklist.txt').read_bytes()).hexdigest()==(d/'retest.source-sums').read_text().split()[0]
print(json.dumps({'status':'local fixture complete','source':old,'retest':new,'files':len(records),'next':'Al for worksheet review'}))
