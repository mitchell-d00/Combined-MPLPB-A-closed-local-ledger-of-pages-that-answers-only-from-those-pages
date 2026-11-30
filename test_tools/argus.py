"""Inspect Gremlin relationship evidence between two committed revisions."""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
import re
import subprocess

from test_tools import gremlin
from tools.audit_departments import department_for


MAP = 'docs/gremlin/map.json'
OWNERSHIP = 'docs/departments/components.json'
IDENTIFIER = re.compile(r'[a-z0-9][a-z0-9:._-]*')


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.PIPE)


def commit(root, revision):
    return git(root, 'rev-parse', '--verify', '--end-of-options', revision + '^{commit}').decode().strip()


def read_json(root, revision, path):
    return json.loads(git(root, 'cat-file', 'blob', revision + ':' + path))


def read_map(root, revision):
    report = read_json(root, revision, MAP)
    if report['schema'] != 'gremlin-map-v1':
        raise ValueError(f'Unsupported Gremlin map at {revision}')
    nodes = {row['id']: row for row in report['nodes']}
    if len(nodes) != len(report['nodes']) or not all(IDENTIFIER.fullmatch(key) for key in nodes):
        raise ValueError(f'Invalid or duplicate component IDs at {revision}')
    edges = defaultdict(list)
    for edge in report['relations']:
        key = edge['from'], edge['kind'], edge['to']
        if key[0] not in nodes or key[2] not in nodes or key[1] not in gremlin.RELATIONS:
            raise ValueError(f'Invalid relationship at {revision}: {key}')
        if edge['basis'] not in gremlin.BASES or not edge['evidence']:
            raise ValueError(f'Unknown relationship basis or missing evidence at {revision}: {key}')
        # Gremlin can attach an indexed coverage link and a curated link to
        # the same pair. Preserve both sets of witnesses in that relationship.
        edges[key].append(edge)
    return nodes, edges


def touched_paths(root, base, head, snapshots):
    changed = git(root, 'diff', '--no-ext-diff', '--no-renames', '--name-only', '-z', base, head, '--')
    paths = sorted(set(changed.decode().split('\0')) - {''} - gremlin.EXCLUDED_CONTENT)
    touched = defaultdict(set)
    # Both snapshots matter when a component drops a path in the candidate.
    for revision, nodes in snapshots:
        ownership = read_json(root, revision, OWNERSHIP)
        for path in paths:
            gremlin.relative(path)
            try:
                touched[department_for(path, ownership)].add(path)
            except KeyError:
                pass  # A removed or new path can belong only to the other snapshot.
        scoped = [(node['id'], prefix) for node in nodes.values() for prefix in node['paths']]
        for component, prefix in scoped:
            touched[component].update(path for path in paths if gremlin.under(path, prefix))
    return set(paths), touched


def evidence_digest(root, revision, path):
    path = gremlin.relative(path)
    entry = git(root, '--literal-pathspecs', 'ls-tree', '-z', revision, '--', path)
    # Git symlinks are also blobs. Only ordinary files can witness a map edge.
    if not entry.startswith((b'100644 blob ', b'100755 blob ')):
        return None
    try:
        return gremlin.sha(git(root, 'cat-file', 'blob', revision + ':' + path))
    except subprocess.CalledProcessError:
        return None


def inspect(root, base, head, components=()):
    base, head = commit(root, base), commit(root, head)
    old_nodes, old_edges = read_map(root, base)
    new_nodes, new_edges = read_map(root, head)
    selected = set(components)
    unknown = selected - (old_nodes.keys() | new_nodes.keys())
    if unknown:
        raise ValueError('Unknown Gremlin component: ' + ', '.join(sorted(unknown)))
    changed, affected = touched_paths(root, base, head, ((base, old_nodes), (head, new_nodes)))
    hashes = {}
    chunks = defaultdict(list)
    totals = Counter()
    for key in sorted(old_edges.keys() | new_edges.keys()):
        source, kind, target = key
        if selected and source not in selected and target not in selected:
            continue
        before, after = old_edges.get(key, []), new_edges.get(key, [])
        edges = after or before
        evidence_paths = {row['path'] for edge in edges for row in edge['evidence']}
        path_changes = affected[source] | affected[target] | (evidence_paths & changed)
        refs = []
        for edge in after:
            for expected in edge['evidence']:
                path = expected['path']
                if path not in hashes:
                    hashes[path] = evidence_digest(root, head, path)
                actual = hashes[path]
                state = 'unavailable' if actual is None else 'matches' if actual == expected['sha256'] else 'stale'
                refs.append({**expected, 'basis': edge['basis'], 'head_sha256': actual, 'status': state})
        states = {ref['status'] for ref in refs}
        if not after:
            status = 'removed'
        elif 'unavailable' in states:
            status = 'unavailable'
        elif 'stale' in states:
            status = 'stale'
        elif before != after or path_changes:
            status = 'review'
        else:
            status = 'unchanged'
        totals[status] += 1
        chunks[source].append({'kind': kind, 'to': target, 'bases': sorted({edge['basis'] for edge in edges}), 'status': status,
                               'changed_paths': sorted(path_changes), 'evidence': refs})
    return {
        'schema': 'argus-relationship-watch-v1', 'base': base, 'head': head,
        'selected_components': sorted(selected), 'checked_evidence_paths': len(hashes),
        'totals': dict(sorted(totals.items())),
        'chunks': [{'component': source, 'relationships': edges} for source, edges in sorted(chunks.items())],
    }


def markdown(report):
    lines = ['## Argus relationship watch', '', f"Base `{report['base']}` · Head `{report['head']}`", '']
    counts = ', '.join(f'{count} {state}' for state, count in report['totals'].items())
    lines.extend([counts or 'No mapped relationships matched the selection.', '',
                  '| Component | Relationship | Status |', '| --- | --- | --- |'])
    for chunk in report['chunks']:
        for edge in chunk['relationships']:
            if edge['status'] != 'unchanged':
                lines.append(f"| `{chunk['component']}` | `{edge['kind']}` → `{edge['to']}` | {edge['status']} |")
    lines.extend(['', 'Al and Betty review these findings against their notes.'])
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=gremlin.ROOT)
    parser.add_argument('--base', required=True)
    parser.add_argument('--head', default='HEAD')
    parser.add_argument('--component', action='append', default=[])
    parser.add_argument('--format', choices=('json', 'markdown'), default='json')
    args = parser.parse_args()
    try:
        report = inspect(args.root, args.base, args.head, args.component)
    except (KeyError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(2, f'Argus could not inspect the requested revisions: {error}\n')
    print(markdown(report) if args.format == 'markdown' else json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
