"""Read-only Themis evidence evaluation and frozen acceptance replay."""
import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


REASONS = {
    'open': 'The provider records an open review with no actual merge date.',
    'merged': 'The provider records a closed review with an actual merge date and integration commit.',
    'closed_unmerged': 'The provider records a closed review with no actual merge date.',
    'equivalent': 'The normalized historical and provider states agree.',
    'state_changed': 'The normalized historical state differs from the provider state.',
    'repaired_integrated': 'The retained failure connects to a repair, same-revision checks and actual integration.',
    'actionable': 'A current observation establishes a discrepancy against the stated obligation.',
    'cleared': 'The pinned current observation establishes the stated obligation.',
    'held_not_run': 'The active hold and recorded execution state preserve this item as held.',
    'retired_unrecovered': 'Custody and the stopping decision identify the unavailable original separately from any replacement.',
    'original_retained': 'The custody observation identifies the retained original.',
    'unavailable_fallback': 'The recorded download is unavailable and the verified fallback has its own identity.',
    'artifact_verified': 'The available artifact has a verified content digest.',
    'shared_sources': 'The source graph shows multiple views relying on a common root.',
    'distinct_sources': 'The views resolve to disjoint recorded roots. Reviewer independence requires its own evidence.',
    'coverage_gap': 'The feed is valid and lacks receipts for selected observed publications.',
    'coverage_observed': 'The verified feed covers every selected publication in this comparison.',
    'stable_snapshot': 'The observed main, boundary and PR snapshots agree at both observation points.',
    'stop_drift': 'The second observation differs from the original snapshot. A current verdict is withheld.',
    'superseded_integrated': 'The successor and pinned comparison establish content or contract integration.',
}
STATE_LABELS = {'draft': 'open', 'open': 'open', 'merged': 'merged',
                'closed': 'closed_unmerged', 'closed_unmerged': 'closed_unmerged'}


def is_hash(value, length):
    return isinstance(value, str) and re.fullmatch('[a-f0-9]{%d}' % length, value) is not None


def timestamp(value):
    if isinstance(value, str):
        try:
            parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
            if parsed.utcoffset() is not None:
                return parsed
        except ValueError:
            pass
    return None


def verdict(disposition, details=None, owner=None, next_check=None):
    return disposition, None, details or {}, owner, next_check


def unknown(observation):
    return 'unknown', observation, {}, None, None


def pr(facts):
    state = facts.get('state')
    merged_at = facts.get('merged_at')
    if state == 'closed' and timestamp(merged_at) and is_hash(facts.get('merge_sha'), 40):
        return verdict('merged', {'integration': facts['merge_sha']})
    if 'merged_at' in facts and merged_at is None and state in ('open', 'closed'):
        return verdict('open' if state == 'open' else 'closed_unmerged')
    return unknown('consistent provider state, actual merge date and integration commit')


def labels(facts):
    old = STATE_LABELS.get(facts.get('clio'))
    new = STATE_LABELS.get(facts.get('api'))
    if old is None or new is None:
        return unknown('recognized state labels')
    return verdict('equivalent' if old == new else 'state_changed', {'clio': old, 'api': new})


def lineage(facts):
    repair = facts.get('repair')
    integration = facts.get('integration') or {}
    if facts.get('failure') != 'FAIL' or not is_hash(repair, 40):
        return unknown('retained original failure and exact repair revision')
    if facts.get('retest') != repair or facts.get('regression') != repair:
        return unknown('passing retest and regression for the repair revision')
    if (integration.get('tested') != repair or not timestamp(integration.get('merged_at'))
            or not is_hash(integration.get('commit'), 40)):
        return unknown('actual integration of the tested revision')
    return verdict('repaired_integrated', {'historical_failure': 'FAIL', 'tested': repair,
                                          'integration': integration['commit']})


def regression(facts):
    obligation = facts.get('obligation')
    state = facts.get('status')
    if not obligation or state not in ('present', 'cleared'):
        return unknown('current observation against the stated obligation')
    if state == 'cleared':
        return verdict('cleared', {'obligation': obligation})
    if not facts.get('owner') or not facts.get('next_check'):
        return unknown('assigned owner and bounded next check for the current discrepancy')
    return verdict('actionable', {'obligation': obligation}, facts['owner'], facts['next_check'])


def hold(facts):
    if facts.get('active') is True:
        if facts.get('executed') is False:
            return verdict('held_not_run', {'execution': 'NOT_RUN'})
        return unknown('reconciled execution and hold status')
    return unknown('applicable hold and execution status')


def custody(facts):
    original, replacement = facts.get('original'), facts.get('replacement')
    if not original:
        return unknown('identity of the original custody item')
    if facts.get('status') == 'retained':
        return verdict('original_retained', {'original': original})
    if facts.get('status') != 'unavailable':
        return unknown('original custody status and stopping decision')
    if original == replacement:
        return unknown('distinct replacement identity')
    details = {'original': original}
    if replacement:
        details['replacement'] = replacement
    return verdict('retired_unrecovered', details)


def availability(facts):
    state = facts.get('status')
    if state == 'available' and is_hash(facts.get('artifact_sha256'), 64):
        return verdict('artifact_verified', {'artifact_sha256': facts['artifact_sha256']})
    if state == 'unavailable':
        if is_hash(facts.get('fallback_sha256'), 64):
            return verdict('unavailable_fallback', {'artifact': state, 'fallback_sha256': facts['fallback_sha256']})
        return unknown('retention or loss of the original after the unavailable download')
    return unknown('current artifact availability and verified content digest')


def ancestry(name, graph, visiting, visited):
    if name not in graph or name in visiting or not isinstance(graph[name], list):
        raise ValueError('Incomplete or cyclic source graph')
    visited.add(name)
    if not graph[name]:
        return {name}
    return set().union(*(ancestry(p, graph, visiting | {name}, visited) for p in graph[name]))


def provenance(facts):
    views = facts.get('views') or []
    if not views or len(set(views)) != len(views):
        return unknown('complete acyclic source dependencies')
    try:
        visited = set()
        roots = [ancestry(name, facts.get('parents', {}), set(), visited) for name in views]
    except (ValueError, RecursionError):
        return unknown('complete acyclic source dependencies')
    frequencies = Counter(root for branch in roots for root in branch)
    code = 'shared_sources' if any(n > 1 for n in frequencies.values()) else 'distinct_sources'
    return verdict(code, {'source_roots': sorted(frequencies), 'view_count': len(views),
                          'independent_confirmations': 0})


def feed(facts):
    through = facts.get('feed_through')
    candidates = facts.get('candidates')
    events = facts.get('events')
    if (facts.get('valid') is not True or not timestamp(through) or not isinstance(candidates, dict)
            or not isinstance(events, list) or not all(timestamp(v) for v in candidates.values())):
        return unknown('validated feed and eligible publication records')
    uncovered = sorted(set(candidates) - set(events))
    return verdict('coverage_gap' if uncovered else 'coverage_observed',
                   {'uncovered': uncovered, 'feed_through': through})


def complete_snapshot(item):
    if not isinstance(item, dict) or not is_hash(item.get('main'), 40):
        return False
    boundary, prs = item.get('boundary'), item.get('prs')
    if type(boundary) is not int or boundary <= 0 or not isinstance(prs, dict) or not prs:
        return False
    if not all(re.fullmatch('[1-9][0-9]*', key) and
               (is_hash(value, 40) or is_hash(value, 64)) for key, value in prs.items()):
        return False
    return max(map(int, prs)) == boundary


def snapshot(facts):
    before, after = facts.get('before'), facts.get('after')
    if not all(map(complete_snapshot, (before, after))):
        return unknown('complete before and after snapshots')
    changed = [key for key in ('main', 'boundary') if before[key] != after[key]]
    old, new = before['prs'], after['prs']
    changed.extend('pr:' + key for key in sorted(set(old) | set(new)) if old.get(key) != new.get(key))
    return verdict('stop_drift' if changed else 'stable_snapshot',
                   {'changed': changed, 'original': before, 'current_verdict': not changed})


def supersession(facts):
    if facts.get('matched') is True:
        return verdict('superseded_integrated')
    return unknown('verified successor content or contract reconciliation')


RULES = {
    'pr': (pr, ('pr',)),
    'labels': (labels, ('clio', 'api')),
    'lineage': (lineage, ('failure', 'repair', 'retest', 'regression', 'integration')),
    'regression': (regression, ('source', 'observation')),
    'hold': (hold, ('hold',)),
    'custody': (custody, ('custody',)),
    'availability': (availability, ('artifact',)),
    'provenance': (provenance, ()),
    'feed': (feed, ('feed', 'github')),
    'snapshot': (snapshot, ('before', 'after')),
    'supersession': (supersession, ('original', 'successor', 'comparison')),
}


def valid_pin(value):
    if not isinstance(value, str):
        return False
    parsed = urlsplit(value)
    return parsed.scheme == 'https' and bool(parsed.hostname and parsed.path.strip('/'))


def evaluate(item):
    rule, required = RULES[item['kind']]
    facts, pins = item['facts'], item['pins']
    if not item['id'] or not item['scope'] or not all(map(valid_pin, pins.values())):
        raise ValueError('An item needs an identity, named scope and valid evidence locators')
    disposition, missing, details, owner, next_check = rule(facts)
    needs = set(required)
    if disposition == 'retired_unrecovered':
        needs.add('decision')
        if 'replacement' in details:
            needs.add('replacement')
    if disposition == 'unavailable_fallback':
        needs.add('fallback')
    if item['kind'] == 'provenance' and disposition != 'unknown':
        needs.update(facts['parents'])
    missing_pins = sorted(needs - pins.keys())
    if disposition != 'unknown' and missing_pins:
        disposition, missing, details, owner, next_check = unknown('evidence pins: ' + ', '.join(missing_pins))
    reason = 'Unverified observation: ' + missing + '.' if missing else REASONS[disposition]
    return dict(id=item['id'], scope=item['scope'], disposition=disposition, reason=reason, pins=pins,
                missing=missing, details=details, owner=owner, next_check=next_check)


def evaluate_all(items):
    ids = [item['id'] for item in items]
    if len(ids) != len(set(ids)):
        raise ValueError('Duplicate item identities')
    return [evaluate(item) for item in items]


def verify_seal(directory):
    base = directory.parent
    seen = set()
    for row in (directory / 'SHA256SUMS').read_text().splitlines():
        digest, name = row.split('  ', 1)
        path = (directory / name).resolve()
        path.relative_to(base.resolve())
        if path in seen or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('Invalid prospective seal entry: ' + name)
        seen.add(path)
    if seen != {(directory / name).resolve() for name in
                ('PROTOCOL.md', 'fixtures.json', 'expected.json', '../THEMIS_CONTRACT_DRAFT.md')}:
        raise ValueError('Unexpected prospective seal inventory')


def accept(directory):
    verify_seal(directory)
    load = lambda name: json.loads((directory / name).read_text())
    items = load('fixtures.json')
    actual = evaluate_all(items)
    expected = load('expected.json')
    if [x['id'] for x in expected] != [x['id'] for x in actual]:
        raise ValueError('Frozen, expected and produced item inventories disagree')
    grades = []
    for item, row, wanted in zip(items, actual, expected):
        observed = {k: v for k, v in row.items() if k != 'reason'}
        grade = (observed == wanted and bool(row['reason']))
        grades.append(dict(id=row['id'], kind=item['kind'], passed=grade, expected=wanted,
                           uncertainty_only=row['disposition'] == 'unknown'))
    return {'verdicts': actual, 'grades': grades, 'passed': sum(x['passed'] for x in grades),
            'total': len(grades)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('accept', 'evaluate'))
    parser.add_argument('input', type=Path, help='Frozen directory or JSON item list')
    parser.add_argument('output', type=Path, help='New output path')
    args = parser.parse_args()
    if args.mode == 'accept':
        output = accept(args.input)
        passed = output['passed'] == output['total']
    else:
        items = json.loads(args.input.read_text())
        output = evaluate_all(items)
        passed = all(row['disposition'] == 'stable_snapshot'
                     for item, row in zip(items, output) if item['kind'] == 'snapshot')
    with args.output.open('x') as stream:
        json.dump(output, stream, indent=2, sort_keys=True)
        stream.write('\n')
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
