"""Score retained Turn 9 bytes and frozen effects without invoking a host."""
from collections import Counter
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '23-native-codec-controls'))
from host_score import bytes_at, canon, evaluate, receipts, sha


def load(path):
    return json.loads(path.read_bytes())


def audits(inventory):
    journal = json.loads(bytes_at(inventory, 'journal.json'))
    return [event for event in journal['state']['events'] if event['op'] == 'audit']


def changed_prepared(before, after):
    mutable = receipts(before) | receipts(after) | {'journal.json'}
    return sum(before.get(path) != after.get(path) for path in (before.keys() | after.keys()) - mutable)


def cut_check(event, before, phase):
    after = event['before_exit']
    added = receipts(after) - receipts(before)
    expected_trace = ['gate_invoked', 'after_read']
    if phase == 'after_durable':
        expected_trace.append('after_durable')
    valid = (event['trace'] == expected_trace and event['interrupted'] == phase and
             len(added) == (phase == 'after_durable') and
             before == {name: entry for name, entry in after.items() if name not in added})
    if valid and added:
        filename = next(iter(added))
        envelope = json.loads(bytes_at(after, filename))
        record = envelope['record']
        setup = json.loads(bytes_at(after, 'current-state/setup.json'))
        valid = (sha(canon(record)) == envelope['sha256'] and
                 filename == f"current-state/observations/{record['id']}.json" and
                 record['policy'] == 'covered-current-host-v1' and
                 record['scope'] == setup['scope'] and record['checked']['status'] == 'verified')
    return valid


def score(packet, first):
    official = evaluate(packet, first)
    raw = first.with_name(first.name + '-raw')
    totals = Counter()
    captures_match = declarations_match = cut_boundaries_match = True
    for case, row in zip(packet['cases'], official['rows'], strict=True):
        observations = load(first / f"{case['id']}.json")['episodes']
        for index, (episode, observation) in enumerate(zip(case['episodes'], observations, strict=True), 1):
            directory = raw / case['id'] / f'{index:02d}'
            stdout = (directory / 'stdout.bin').read_bytes()
            status = load(directory / 'process.json')
            captures_match &= (
                stdout == observation['stdout'].encode() and
                (directory / 'stderr.bin').read_bytes() == observation['stderr'].encode() and
                status == {key: observation[key] for key in ('exit', 'timeout')}
            )
            totals['episodes'] += 1
            totals['maximum_scratch_allocated_bytes'] = max(
                totals['maximum_scratch_allocated_bytes'], observation['allocated_bytes'])
            events = [json.loads(line) for line in stdout.splitlines()]
            declarations_match &= len(episode['actions']) == len(events)
            previous = observation['before']
            for action, event in zip(episode['actions'], events):
                totals['scheduled_actions'] += 1
                if event.get('interrupted'):
                    totals['process_interruptions'] += 1
                    before, after = previous, event['before_exit']
                    cut_boundaries_match &= cut_check(event, before, action.get('stop'))
                else:
                    declarations_match &= event['action'] == action
                    before, after = event['before'], event['after']
                    if action['op'] == 'report' and event['result']['status'] == 'withheld':
                        totals['withheld_reports'] += 1
                if action['op'] != 'setup':
                    totals['prepared_evidence_byte_changes'] += changed_prepared(before, after)
                    totals['report_or_recovery_audit_calls'] += int(audits(before) != audits(after))
                previous = after
        row['first_returns_saved'] = len(observations)
    totals.update(official['totals'])
    budget = packet['budget']
    checks = {
        'raw_streams_and_exit_records': captures_match,
        'scheduled_declarations': declarations_match,
        'cut_boundary_readback': cut_boundaries_match,
        'exact_counts': all(totals[key] == expected for key, expected in budget.items()
                            if key not in {'maximum_recovery_journal_changes', 'scratch_allocation_limit'}),
        'scratch_limit': totals['maximum_scratch_allocated_bytes'] <= budget['scratch_allocation_limit'],
        'recovery_write_limit': totals['changed_recovery_journals'] <= budget['maximum_recovery_journal_changes'],
    }
    return {**official, 'pass': official['pass'] and all(checks.values()),
            'totals': dict(totals), 'supplemental_checks': checks}


if __name__ == '__main__':
    print(json.dumps(score(load(Path(sys.argv[1])), Path(sys.argv[2])), indent=2))
