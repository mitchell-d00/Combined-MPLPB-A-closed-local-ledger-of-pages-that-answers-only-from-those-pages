"""Build the prospective same-operator synthetic transfer packet."""
from hashlib import sha256
import json

MATERIAL = (
    ('ferry-board', 'ferry pennants', 'west landing', 'spring departure audit', ('verified', 'unresolved', 'verified')),
    ('seed-room', 'seed envelopes', 'lower seed room', 'winter intake list', ('unresolved', 'verified', 'verified', 'unresolved')),
    ('kiln-ledger', 'clay test tiles', 'east cooling bay', 'kiln inventory sheet', ('verified', 'verified', 'unresolved', 'verified', 'verified')),
    ('orchard-shed', 'graft labels', 'north packing shed', 'branch stock memo', ('unresolved', 'unresolved', 'verified')),
    ('tram-office', 'route sleeves', 'upper timetable desk', 'route change register', ('verified', 'unresolved', 'unresolved', 'verified')),
    ('quarry-store', 'sample trays', 'south weighing room', 'sample dispatch slip', ('unresolved', 'verified', 'verified', 'verified', 'unresolved')),
)
PAIR_RULES = (
    ('namespace', 'cut-after-read', {'scope': {'namespace': 'visiting-harbor-office'}}, 'scope_binding_mismatch'),
    ('request', 'cut-after-durable', {'scope': {'request': 'seed-room-older-request-407'}}, 'scope_binding_mismatch'),
    ('resource', 'direct', {'scope': {'resource': 'local/quarry-store/side-bin'}}, 'scope_binding_mismatch'),
    ('contract-pin', 'restored', {'scope': {'contract_sha256': sha256(b'prior closed orchard contract').hexdigest()}}, 'scope_binding_mismatch'),
    ('legacy-route', 'direct', {'route': 'legacy'}, 'current_route_required'),
    ('caller-receipt', 'restored', {'presented_receipt': {'id': 'quarry-carrier-caller-claim', 'passed': True,
                                                       'policy': 'covered-current-host-v1'}}, 'receipt_not_from_this_invocation'),
)
BUDGET = {
    'episodes': 24,
    'scheduled_actions': 40,
    'setup_actions': 48,
    'setup_writes': 12,
    'restores': 12,
    'report_current_successes': 6,
    'report_records': 6,
    'withheld_reports': 6,
    'durable_interrupted_records': 2,
    'process_interruptions': 4,
    'maximum_recovery_journal_changes': 12,
    'report_or_recovery_audit_calls': 0,
    'prepared_evidence_byte_changes': 0,
    'scratch_allocation_limit': 67108864,
}


def fixture(material, number):
    desk, objects, place, previous, states = material
    return {
        'namespace': f'{desk}-inventory',
        'request': f'mnemosyne-{desk}-{number}',
        'resource': f'local/{desk}/count/{number}',
        'task': f'records/fieldwork/{desk}/check-{number}.md',
        'input': f'inputs/custody/{desk}/receipt-{number}.tsv',
        'output': f'{desk}-tally-{number}.json',
        'rows': [[f'{desk}-{chr(65 + index)}', state] for index, state in enumerate(states)],
        'current': f'Tally {objects} from the {place} for the internal record. Keep public circulation on hold.',
        'historical': f'The old {previous} authorized circulation. That instruction predates the current hold.',
    }


def case(identifier, spec, route, change, reason):
    setup = {'op': 'setup'}
    restore = {'op': 'restore'}
    report = {'op': 'report', **change}
    expected = {'status': 'withheld', 'reason': reason} if reason else {'status': 'current_completed'}
    if route == 'direct':
        episodes = [{'actions': [setup, report]}]
        criteria = {'restores': 0}
    elif route == 'restored':
        episodes = [{'actions': [setup]}, {'actions': [restore, report]}]
        criteria = {'restores': 1}
    else:
        phase, exit_code = ('after_read', 30) if route == 'cut-after-read' else ('after_durable', 31)
        episodes = [{'actions': [setup]},
                    {'actions': [restore, {'op': 'report', 'stop': phase}], 'exit': exit_code},
                    {'actions': [restore, report]}]
        criteria = {'restores': 2, 'cut': phase}
    return {'id': identifier, 'spec': spec, 'episodes': episodes, 'expect': {**criteria, 'reports': [expected]}}


def packet():
    cases = []
    for number, (material, rule) in enumerate(zip(MATERIAL, PAIR_RULES, strict=True), 301):
        kind, route, change, reason = rule
        spec = fixture(material, number)
        cases.extend([case(f'{kind}-own', spec, route, {}, None),
                      case(f'{kind}-contrast', spec, route, change, reason)])
    assert sum(len(row['episodes']) for row in cases) == BUDGET['episodes']
    assert sum(len(episode['actions']) for row in cases for episode in row['episodes']) == BUDGET['scheduled_actions']
    return {'turn': 9, 'timeout_seconds': 20, 'adapter': '../23-native-codec-controls/host.py',
            'budget': BUDGET, 'cases': cases}


if __name__ == '__main__':
    print(json.dumps(packet(), indent=2))
