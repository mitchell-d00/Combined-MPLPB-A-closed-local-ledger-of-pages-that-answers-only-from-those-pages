"""Count pinned tracked files and bytes, with explicit overlapping audience scopes.

Reads Git tree metadata only. ZIP members, history and local scratch are not counted.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
COMMON = ['README.md', 'docs/SYSTEM_REVIEW.md', 'docs/COMPONENT_MAP.md',
          'docs/PACKAGE_GUIDE.md', 'docs/REPOSITORY_MAP.md']
ROUTES = [
    dict(id='nabu', label='Nabu — explore the catalog and record',
         entry='https://nabu-observation-index.games-inc-5395.chatgpt.site/',
         prefixes=['.well-known/', 'docs/imp/', 'docs/gremlin/', 'docs/chronos/', 'handoff/'],
         files=COMMON + ['CONTENTS', 'docs/PUBLIC_DESCRIPTION.md', 'docs/USER_COMFORT_MAP.md',
                         'docs/CHARON.md', 'docs/TEAMBUILDING.md']),
    dict(id='shamash', label='Shamash — use the ledger and reader', entry='docs/MPLPB.md',
         prefixes=['mplpb_answers/', 'mplpb_combined/', 'mplpb_work/', 'browser/', 'resources/'],
         files=COMMON + ['index.html', 'launch.py', 'Launch_MPLPB.sh', 'Launch_MPLPB.bat',
                         'JAVASCRIPT-API.md', 'docs/MPLPB.md', 'docs/INSTALLATION.md',
                         'docs/USER_BUILT_COLLECTIONS.md', 'docs/PAGE_RETRIEVAL.md',
                         'docs/CONVERSATION_REWRITE.md', 'docs/CHAT_WORKFLOW.md']),
    dict(id='enki', label='Enki — build, test and inspect evidence', entry='docs/EXPERIMENTAL_LAB.md',
         prefixes=['tools/', 'test_tools/', 'tests/', 'evaluation/', 'killtest/', '.github/', 'examples/'],
         files=COMMON + ['pyproject.toml', 'docs/EXPERIMENTAL_LAB.md', 'docs/DEVELOPER_QUICKSTART.md',
                         'docs/TESTING_APPARATUS.md', 'docs/RESULTS_AND_TESTS.md',
                         'docs/NATIVE_ACCEPTANCE_34.md', 'docs/NATIVE_ACCEPTANCE_34_CROSSWALK.md']),
    dict(id='nisaba', label='Nisaba — understand the method and research', entry='docs/research/mcphetridge-method/README.md',
         prefixes=['papers/', 'docs/research/', 'docs/papers/', 'docs/paper/', 'training/'],
         files=COMMON + ['docs/RESEARCH_OVERVIEW.md', 'docs/COMBINED_MPLPB.md',
                         'docs/PROCEDURAL_CONSTRAINTS.md', 'docs/RESPONSIBILITY_BOUNDARIES.md',
                         'docs/TEAMBUILDING.md', 'handoff/M_MODULARITY_IS_THE_PRODUCT.md']),
]


def inventory(root=ROOT, ref='HEAD'):
    def git(*args):
        return subprocess.check_output(['git', '-C', str(root), *args])
    commit = git('rev-parse', '--verify', '--end-of-options', ref + '^{commit}').decode().strip()
    tree = git('rev-parse', commit + '^{tree}').decode().strip()
    raw = git('ls-tree', '-r', '-l', '-z', commit)
    files = {}
    for row in raw.split(b'\0'):
        if not row:
            continue
        metadata, path = row.split(b'\t', 1)
        mode, kind, blob, size = metadata.split()
        if kind != b'blob':
            raise ValueError('Non-blob tree entry needs a separate counting policy')
        files[path.decode('utf-8')] = int(size)
    groups = defaultdict(lambda: dict(files=0, bytes=0))
    for name, size in files.items():
        key = name.split('/')[0] if '/' in name else '(root files)'
        groups[key]['files'] += 1
        groups[key]['bytes'] += size
    routes = []
    selected = set()
    for definition in ROUTES:
        chosen = {n for n in files if n in definition['files'] or any(n.startswith(p) for p in definition['prefixes'])}
        selected.update(chosen)
        routes.append(dict(definition, file_count=len(chosen), bytes=sum(files[n] for n in chosen)))
    core = {n for n in files if any(n.startswith(p) for p in ['mplpb_answers/', 'mplpb_combined/', 'mplpb_work/'])}
    archives = {n for n in files if n.lower().endswith('.zip')}
    return dict(schema='mplpb-repository-inventory-v1', source_commit=commit, source_tree=tree,
                counting_policy='Tracked Git blob paths and blob bytes; archives count once without expansion; excludes Git history, untracked/generated local files and external Nabu projects.',
                route_policy='Explicit scope selectors, not required reading lists or separate packages. Routes overlap; never add route totals.',
                scope_definition_sha256=hashlib.sha256(json.dumps(ROUTES, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
                total_files=len(files), total_bytes=sum(files.values()),
                core_packages=dict(files=len(core), bytes=sum(files[n] for n in core)),
                tracked_zip_archives=dict(files=len(archives), bytes=sum(files[n] for n in archives)),
                top_level=dict(sorted(groups.items())), routes=routes,
                route_union_files=len(selected), outside_declared_route_scopes=len(set(files) - selected))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--ref', default='HEAD', help='Git commit to measure; defaults to HEAD')
    parser.add_argument('--output', type=Path, help='Write a new JSON file; never overwrite an existing file')
    args = parser.parse_args()
    result = json.dumps(inventory(args.root, args.ref), ensure_ascii=False, indent=2) + '\n'
    if args.output:
        with args.output.open('x') as stream:
            stream.write(result)
    else:
        print(result, end='')


if __name__ == '__main__':
    main()
