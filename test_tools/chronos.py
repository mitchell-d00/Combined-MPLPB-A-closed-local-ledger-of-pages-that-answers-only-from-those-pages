"""Local, read-only timeline navigation except for explicit index refresh."""
import argparse
from collections import deque
import html
import json
from pathlib import Path
import re
import subprocess

from mplpb_answers.body_text import body_text
from mplpb_answers.passages import PassageIndex
from mplpb_answers.pipeline import answer_query
from mplpb_combined.reader import PROFILES
from mplpb_combined.ledger import write
from mplpb_work.historical_verifier import verification_snapshot
from test_tools import gremlin


CATALOG = 'docs/chronos/catalog.json'
INDEX = 'docs/chronos/index.json'
AUTHORITIES = ('docs/gremlin/map.json', 'docs/gremlin/registry.json',
               'docs/results.json', 'docs/OPEN_WORK.md', 'docs/TEST_INDEX.md')
VERSION = 'chronos-index-v1'
LINKS = {'scoped_repair':'documented', 'prerequisite':'documented', 'examined_in':'documented',
         'possible_reference':'candidate', 'possible_identity':'candidate'}
MAX_PAGE = 64
MAX_DEPTH = 2
REVISION = re.compile(r'[a-f0-9]{40}')


def git(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], capture_output=True)


def pinned_bytes(root, pin):
    revision, path = pin['commit'], gremlin.relative(pin['path'])
    if not REVISION.fullmatch(revision):
        return None
    source = git(root, 'show', revision + ':' + path)
    return source.stdout if source.returncode == 0 and gremlin.sha(source.stdout) == pin['sha256'] else None


def ancestry(root, earlier, later):
    if any(not REVISION.fullmatch(rev) or git(root, 'cat-file', '-e', rev+'^{commit}').returncode
           for rev in (earlier, later)):
        return 'unknown'
    if earlier == later:
        return 'same_revision'
    if git(root, 'merge-base', '--is-ancestor', earlier, later).returncode == 0:
        return 'ancestor'
    if git(root, 'merge-base', '--is-ancestor', later, earlier).returncode == 0:
        return 'descendant'
    # Absence of a path in a shallow repository is not evidence of no relation.
    shallow = git(root, 'rev-parse', '--is-shallow-repository')
    return 'unrelated' if shallow.returncode == 0 and shallow.stdout.strip() == b'false' else 'unknown'


def _read_json(root, path):
    return json.loads(gremlin.safe(root, path).read_bytes())


def metadata(event):
    return {key:event[key] for key in ('id', 'revision_id', 'timeline', 'event_kind', 'subjects')
            if event['timeline']=='project' or key!='revision_id'}


class Chronos:
    def __init__(self, root, catalog=CATALOG):
        self.root = Path(root)
        self.catalog_path = catalog
        self.catalog = _read_json(self.root, catalog)
        self.peer = _read_json(self.root, AUTHORITIES[0])
        if self.catalog['schema'] != 'chronos-catalog-v1' or self.peer['schema'] != 'gremlin-map-v1':
            raise ValueError('Unsupported catalog or peer index')
        self.events = {event['id']:event for event in self.catalog['events']}
        self.nodes = {node['id']:node for node in self.peer['nodes']}
        if len(self.events) != len(self.catalog['events']) or len(self.events) > 256 or len(self.catalog['links']) > 512:
            raise ValueError('Duplicate event ID or catalog bound exceeded')
        if any(LINKS.get(link['kind'])!=link['evidence_status']
               for link in self.catalog['links']):
            raise ValueError('Link kind and evidence status disagree')
        project_links = {'scoped_repair', 'prerequisite'}
        for link in self.catalog['links']:
            if link['from'] not in self.events or link['to'] not in self.events:
                continue
            endpoints = tuple(self.events[link[end]]['timeline'] for end in ('from','to'))
            if ((link['kind'] in project_links and endpoints!=('project','project'))
                    or (link['kind']=='examined_in' and endpoints!=('source','project'))
                    or (link['kind'].startswith('possible_') and endpoints!=('source','source'))):
                raise ValueError('Link kind cannot join these timelines')
        self.pins = self.catalog['pins']
        self.verified = {name:pinned_bytes(self.root, pin) for name,pin in self.pins.items()}
        self.unresolved = sorted(name for name,value in self.verified.items() if value is None)
        self.unresolved += sorted({subject for event in self.events.values()
                                   for subject in event['subjects'] if subject not in self.nodes})
        self.unresolved += sorted({link[end] for link in self.catalog['links'] for end in ('from','to')
                                   if link[end] not in self.events})
        self.unresolved += sorted({ref for row in self.catalog['events'] + self.catalog['links']
                                   for ref in row['evidence_refs'] if ref not in self.pins})
        digests = {name:gremlin.fingerprint(gremlin.safe(self.root, name)) for name in (*AUTHORITIES,catalog)}
        manifest = {'schema':VERSION, 'inputs':digests, 'events':[metadata(self.events[k]) for k in sorted(self.events)],
                    'coverage':{timeline:sum(row['timeline']==timeline for row in self.events.values())
                                for timeline in ('project','source')},
                    'unresolved':sorted(set(self.unresolved))}
        self.index = dict(manifest, snapshot=gremlin.sha(gremlin.encoded(manifest)))

    def refresh(self):
        if self.index['unresolved']:
            return False
        gremlin.safe(self.root, INDEX).write_text(json.dumps(self.index, indent=2)+'\n')
        return True

    def freshness(self):
        if self.index['unresolved']:
            return 'unresolved'
        try:
            old = _read_json(self.root, INDEX)
        except (OSError, ValueError):
            return 'missing_index'
        try:
            inputs_current = all(gremlin.fingerprint(gremlin.safe(self.root,path))==digest
                                 for path,digest in self.index['inputs'].items())
        except (OSError, ValueError):
            return 'unresolved'
        return 'current' if inputs_current and old == self.index else 'stale'

    def _source(self, event, ledger, profile, scope):
        spec = event['source']
        if ledger is None:
            return {'status':'source_unavailable'}
        if profile is not None and profile != spec['profile']:
            return {'status':'scope_or_profile_mismatch'}
        try:
            questions = json.loads(self.verified['questions'])
            question = next(row['question'] for row in questions if row['id']==spec['question_id'])
            if scope is not None and scope != question:
                return {'status':'scope_or_profile_mismatch'}
            original = self.pins[spec['original_pin']]
            source_map = json.loads(self.verified['map'])
            locators = [row for row in source_map['sources'] if row['id']==spec['id']]
            if (len(locators)!=1 or locators[0]['sha256']!=original['sha256']
                    or not original['path'].endswith('/'+locators[0]['file'])):
                return {'status':'source_reference_unresolved'}
            chosen = spec['profile']
            snapshot = verification_snapshot(ledger, question, chosen)
            index = PassageIndex(ledger, question, PROFILES[chosen])
            records = [r for r in index.records if r.id==spec['id'] and not r.derived_from and r.kind=='page']
            if len(records) != 1:
                excluded = [item['reason'].lower() for item in index.gate.excluded if item['id']==spec['id']]
                if len(records)>1 or any('duplicate' in reason or 'ambiguous' in reason for reason in excluded):
                    return {'status':'source_conflict'}
                if any('external' in reason or 'not-for' in reason or 'withheld' in reason for reason in excluded):
                    return {'status':'source_restricted'}
                return {'status':'source_unavailable'}
            record = records[0]
            if (record.path,record.hash_actual)!=(spec['path'],spec['hash']):
                return {'status':'source_changed'}
            body = body_text(record.body_html)
            start,end = spec['start'],spec['end']
            if (not 0<=start<end<=len(body) or end-start>1000
                    or gremlin.sha(body[start:end].encode())!=spec['quote_sha256']):
                return {'status':'witness_unverified'}
            # Reuse the native strict literal reader. A candidate relationship
            # remains a candidate even when its printed words are checked.
            answer = answer_query(ledger, question, PROFILES[chosen]).contract
            verified = (answer['answer_supported'] and any(
                c['source_id']==record.id and c['path']==record.path and c['hash']==record.hash_actual
                and c['body_start']<=start<end<=c['body_end']
                for claim in answer['claims']
                if claim.get('proposition',{}).get('relation')=='source_literal_occurrence'
                for c in claim['citations']))
            if verification_snapshot(ledger, question, chosen)!=snapshot:
                return {'status':'source_changed'}
            quote = body[start:end]
            if event['event_kind']=='printed_dateline':
                dates = [t['literal'] for t in event['times'] if t['role']=='document_dateline']
                verified = verified and len(dates)==1 and bool(re.fullmatch(r'[A-Za-z .-]+, '+re.escape(dates[0]),quote))
            if verified:
                return {'status':'verified_printed_witness','coordinates':spec,'quote':quote,
                        'printed_pages':locators[0]['printed_pages'],'_snapshot':snapshot}
        except (OSError, ValueError, KeyError, TypeError, StopIteration):
            return {'status':'source_unavailable'}
        return {'status':'witness_unverified'}

    def read(self, *, event=None, component=None, timeline=None, cursor=0, limit=12, depth=0,
             ledger=None, profile=None, scope=None, peer=False):
        if not 1<=limit<=MAX_PAGE or not 0<=depth<=MAX_DEPTH or cursor<0:
            raise ValueError('Read bounds exceeded')
        current = self.freshness()
        result = {'schema':'chronos-read-v1','snapshot':self.index['snapshot'],
                  'gremlin_sha256':self.index['inputs'][AUTHORITIES[0]],
                  'coverage':self.index['coverage'],'limits':{'max_page':MAX_PAGE,'depth':depth,'limit':limit},
                  'freshness':current,'unresolved':self.index['unresolved'],'events':[],'links':[],
                  'peer':None,'revisited':False,'truncated':False,'next_cursor':None}
        if current!='current':
            result['status']=current
            return result
        if event is not None and event not in self.events or component is not None and component not in self.nodes:
            result['status']='unresolved_identifier'
            return result

        # Event traversal has one bounded work queue and visits each canonical
        # ID once. Peer context is a shallow read on the already pinned map.
        selected = [self.events[event]] if event is not None else [
            row for row in self.events.values() if (component is None or component in row['subjects'])
            and (timeline is None or timeline==row['timeline'])]
        if event is None:
            selected.sort(key=lambda row:(next((t['literal'] for t in row['times'] if t.get('literal')
                          and row['timeline']=='project'),''),row['id']))
        queue = deque((row['id'],0) for row in selected[cursor:cursor+limit])
        visited = set()
        matched, snapshots = {}, {}
        inspected = 0
        while queue and len(matched)<limit and inspected<MAX_PAGE:
            id, distance = queue.popleft()
            inspected += 1
            if id in visited:
                result['revisited']=True
                continue
            visited.add(id)
            row = self.events[id]
            shown = metadata(row)
            details = None
            if row['timeline']=='source':
                details = self._source(row,ledger,profile,scope)
                shown['source_state'] = details['status']
            if details is None or details['status']=='verified_printed_witness':
                shown.update(times=row['times'],assessment=row['assessment'],
                             evidence={ref:self.pins[ref] for ref in row['evidence_refs']})
                if details is not None:
                    snapshots[id] = details.pop('_snapshot')
                    shown['witness'] = details
                if 'receipt' in row:
                    shown['receipt'] = row['receipt']
            matched[id]=shown
            if distance<depth:
                for link in self.catalog['links']:
                    if id in (link['from'],link['to']):
                        other = link['to'] if id==link['from'] else link['from']
                        queue.append((other,distance+1))
        for id,snapshot in snapshots.items():
            try:
                unchanged = verification_snapshot(ledger,snapshot['question'],snapshot['profile'])==snapshot
            except (OSError, ValueError, KeyError):
                unchanged = False
            if not unchanged:
                matched[id] = dict(metadata(self.events[id]),source_state='source_changed')
        result['expansion_steps'] = inspected
        result['events']=list(matched.values())
        if len(selected)>cursor+limit:
            result['next_cursor']=cursor+limit
        all_links = [link for link in self.catalog['links'] if link['from'] in matched or link['to'] in matched]
        result['truncated']=bool(queue or result['next_cursor'] is not None or len(all_links)>limit)
        for link in all_links[:limit]:
            safe = dict(link)
            endpoints = (self.events[link['from']],self.events[link['to']])
            if any(endpoint['timeline']=='source' and 'witness' not in matched.get(endpoint['id'],{})
                   for endpoint in endpoints):
                safe.update(basis=None,evidence_refs=[],evidence_status='source_detail_withheld')
            result['links'].append(safe)
        if peer and matched:
            ids = {subject for row in matched.values() for subject in row['subjects']}
            dependencies = [edge for edge in self.peer['relations'] if ids & {edge['from'],edge['to']}]
            work = [item for item in self.peer['open_work'] if item['component'] in ids]
            result['peer'] = {'components':[{'id':id,'label':self.nodes[id]['label']} for id in sorted(ids)[:limit]],
                              'relationships':dependencies[:limit],'open_work':work[:limit],
                              'authorities':['docs/TEST_INDEX.md','docs/results.json','docs/OPEN_WORK.md'],
                              'truncated':any(len(xs)>limit for xs in (ids,dependencies,work))}
        result['status']='truncated' if result['truncated'] else 'ok' if matched else 'no_matches_in_coverage'
        return result

    def example_ledger(self, root):
        corpus = json.loads(self.verified['corpus'])
        for source in corpus['sources']:
            write(root,doc_id=source['id'],title=source['original_path'],scope='original historical document',
                  origin='machine',when='2026-11-16T00:00Z',
                  body_html='<pre>'+html.escape(source['text'])+'</pre>')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path.cwd())
    sub = parser.add_subparsers(dest='command',required=True)
    for command in ('refresh','check'):
        sub.add_parser(command)
    for command in ('component','event','context'):
        query = sub.add_parser(command)
        query.add_argument('id')
        query.add_argument('--ledger',type=Path)
        query.add_argument('--timeline',choices=('project','source'))
        query.add_argument('--profile')
        query.add_argument('--scope')
        query.add_argument('--depth',type=int,default=0)
        query.add_argument('--limit',type=int,default=12)
        query.add_argument('--cursor',type=int,default=0)
    args = parser.parse_args()
    service = Chronos(args.root)
    if args.command in ('refresh','check'):
        if args.command=='refresh':
            service.refresh()
        status = service.freshness()
        print(json.dumps({'freshness':status,'snapshot':service.index['snapshot'],
                          'coverage':service.index['coverage'],'unresolved':service.index['unresolved']},indent=2))
        return 0 if status=='current' else 1
    selector = {'component':args.id} if args.command=='component' else {'event':args.id}
    result = service.read(**selector,timeline=args.timeline,ledger=args.ledger,profile=args.profile,scope=args.scope,
                          cursor=args.cursor,limit=args.limit,depth=args.depth,peer=args.command=='context')
    print(json.dumps(result,indent=2))
    return 0 if result['status'] in ('ok','truncated','no_matches_in_coverage') else 1


if __name__=='__main__':
    raise SystemExit(main())
