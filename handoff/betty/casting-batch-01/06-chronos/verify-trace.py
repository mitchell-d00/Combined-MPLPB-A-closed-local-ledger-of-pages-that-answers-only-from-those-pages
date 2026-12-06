from pathlib import Path
import hashlib
import json
import sys

r=Path(sys.argv[1])
event = json.loads((r/'event.stdout').read_bytes())
contrast = json.loads((r/'no-history.stdout').read_bytes())
assert event['status']=='ok' and event['freshness']=='current'
row, = event['events']
date, = row['times']
assert (date['literal'],date['role'],date['basis_ref'])==('2026-11-28T15:44:54Z','merge','repair')
repair=row['evidence']['repair']
assert repair['commit']=='cabcd140ee438b0a63784faa2c0fc4b2a8c54e66'
assert repair['sha256']==hashlib.sha256((r/'evidence.stdout').read_bytes()).hexdigest()
assert contrast['status']=='unresolved' and not contrast['events'] and 'repair' in contrast['unresolved']
assert (r/'no-history.exit').read_text().strip()=='1'
head, author, committer=(r/'git-times.stdout').read_text().splitlines()
assert repair['commit']==head and author.endswith('-05:00') and committer.endswith('-05:00')
print(json.dumps({'event':row['id'],'declared_time':date,'git_author_time':author,
                  'git_committer_time':committer,'original_blob':repair,
                  'missing_history_status':contrast['status'],'disclosed_events':len(contrast['events'])},indent=2))
