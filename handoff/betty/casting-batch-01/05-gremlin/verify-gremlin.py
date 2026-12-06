from collections import deque
import hashlib
import json
from pathlib import Path
import sys

run = Path(sys.argv[1])
raw_show = json.loads((run/'show.stdout').read_bytes())
raw_impact = json.loads((run/'impact.stdout').read_bytes())
assert raw_show['snapshot_only'] is raw_impact['snapshot_only'] is True
node, = raw_show['nodes']
assert node['id']=='ledger' and 'ledger' in raw_impact['direct']
evidence, = node['evidence']
assert evidence['path']=='docs/departments/ledger.md'
raw=Path(evidence['path']).read_bytes()
assert hashlib.sha256(raw).hexdigest()==evidence['sha256']
proposals=[(rel['from'],rel['to']) for rel in raw_impact['review_relations'] if rel['basis']=='proposal']
assert ('study:archival-inspection','ledger') in proposals
paths = {node: [node] for node in raw_impact['direct']}
frontier = deque(raw_impact['direct'])
while frontier:
    node_id = frontier.popleft()
    for edge in raw_impact['review_relations']:
        if (edge['basis']!='proposal' and edge['kind'] in ('depends_on','uses_data')
                and edge['to']==node_id and edge['from'] not in paths):
            dependent=edge['from']
            paths[dependent]=paths[node_id]+[dependent]
            frontier.append(dependent)
assert set(paths)-set(raw_impact['direct'])==set(raw_impact['potential_dependents'])
assert paths['study:archival-inspection']==['ledger','reader','study:archival-inspection']
assert (run/'check.exit').read_text().strip()=='0'
assert (run/'contrast.exit').read_text().strip()=='0'
print(json.dumps({'component':node['id'],'original_evidence':evidence,
    'direct':raw_impact['direct'],'proposed_links':proposals,'independent_nonproposal_paths':paths,
    'snapshot_self_reports_freshness':False,'current_byte_check':'passed',
    'fixture_contrasts':'stale modified bytes detected; proposed link excluded'},indent=2))
