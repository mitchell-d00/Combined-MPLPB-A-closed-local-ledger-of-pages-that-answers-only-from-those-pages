"""Readiness of a host-bound output at a fresh local observation boundary."""

from .errors import WorkError
from .local_artifacts import inspect
from .store import digest

BINDING_SCHEMA = 'mnemosyne-output-binding-v1'
REPORT_SCHEMA = 'mnemosyne-current-output-v1'
ELIGIBLE_SUPPORT = {'eligible', 'supported_under_scope', 'passed', 'accepted', 'done', 'completed'}
MAX_SUPPORT_RECORDS = 256
MAX_SUPPORT_EDGES = 2048


def storage_binding(state, execution, storage):
    """Build a host binding from the saved execution and checked STORE bytes."""
    return {
        'schema': BINDING_SCHEMA,
        'workspace_id': state['workspace_id'],
        'execution_receipt_id': execution['id'],
        'execution_sha256': digest(execution),
        'task_id': execution['task'],
        'task_revision': execution['task_revision'],
        'action_id': execution['action'],
        'action_revision': execution['action_revision'],
        'profile': execution['profile'],
        'input_pins': dict(execution['input_pins']),
        'relative_path': storage['relative_path'],
        'raw_sha256': storage['raw_sha256'],
    }


def _version(state, ident, revision):
    history = state['history'].get(ident, ())
    return history[revision - 1] if 0 < revision <= len(history) else None


def _task_constraints(record):
    payload = record['payload']
    return (payload['goal'], set(payload['criteria']), payload['review_budget'], record['dependencies'])


def _task_matches(state, original, current, execution_id):
    if not original or not current or original['kind'] != 'task' or current['kind'] != 'task':
        return False
    if original['payload']['state'] != 'open':
        return False
    if current['revision'] == original['revision']:
        return True
    return (
        current['revision'] == original['revision'] + 1
        and current['payload']['state'] == 'done'
        and _task_constraints(original) == _task_constraints(current)
        and any(state['records'].get(ref, {}).get('receipt') == execution_id
                for ref in current['payload']['acceptance'])
    )


def _action_contract(record):
    return ({key: value for key, value in record['payload'].items() if key != 'state'},
            record['dependencies'])


def _check_support(state, required, result):
    """Resolve saved prerequisite versions and compare them to current records."""
    pending = list(required.items())
    seen = set()
    edges = len(pending)
    while pending:
        ident, expected = pending.pop()
        key = (ident, expected)
        if key in seen:
            continue
        if len(seen) >= MAX_SUPPORT_RECORDS:
            result['reasons'].append({'code': 'support_budget_exceeded'})
            break
        seen.add(key)
        current = state['records'].get(ident)
        saved = _version(state, ident, expected)
        checked = {'record_id': ident, 'expected_revision': expected,
                   'actual_revision': current['revision'] if current else None}
        if current and current['kind'] == 'evidence':
            checked['source'] = {field: current['payload'][field]
                                 for field in ('corpus', 'source_id', 'source_hash')}
        result['support'].append(checked)
        if saved is None or current is None:
            result['reasons'].append({'code': 'support_missing', 'record_id': ident})
            continue
        if current['revision'] != expected:
            result['reasons'].append({'code': 'support_revision_changed', 'record_id': ident})
            continue

        prerequisites = dict(saved['dependencies'])
        if saved['kind'] == 'task':
            prerequisites.update(saved['payload']['acceptance'])
        elif saved['kind'] == 'decision':
            prerequisites.update(saved['payload']['failed_attempts'])
        edges += len(prerequisites)
        if edges > MAX_SUPPORT_EDGES:
            result['reasons'].append({'code': 'support_budget_exceeded'})
            break
        pending.extend(prerequisites.items())


def current_output_report(store, state, execution_id, storage_id):
    """Evaluate an output using verified work state and the native eligibility rules."""
    execution = state['receipts'].get(execution_id)
    result = {
        'schema': REPORT_SCHEMA,
        'status': 'withheld',
        'workspace_id': state['workspace_id'],
        'execution_receipt_id': execution_id,
        'storage_receipt_id': storage_id,
        'historical_execution': None,
        'profile': None,
        'output': None,
        'support': [],
        'reasons': [],
    }

    def stop(code, status='withheld'):
        result['status'] = status
        result['reasons'].append({'code': code})
        return result

    if execution is None:
        return stop('execution_missing')
    result['historical_execution'] = {
        'status': execution['status'],
        'action_id': execution['action'],
        'task_id': execution['task'],
        'artifact_hash': execution['artifact_hash'],
    }
    receipt = next((entry for entry in state['external_receipts'] if entry['id'] == storage_id), None)
    if receipt is None:
        return stop('storage_receipt_missing')
    if receipt['execution_receipt'] != execution_id or receipt['action'] != execution['action']:
        return stop('receipt_relationship_mismatch')
    if receipt['kind'] != 'STORE' or not receipt.get('transition_checked'):
        return stop('checked_store_required')
    if execution['status'] != 'passed':
        return stop('execution_not_passed')

    storage = receipt.get('local_storage')
    binding = receipt.get('readiness_binding')
    if (not storage or not binding or not execution.get('profile')
            or binding.get('schema') != BINDING_SCHEMA):
        return stop('readiness_binding_unavailable', 'unverified')
    if not storage['matches_expected'] or binding != storage_binding(state, execution, storage):
        return stop('readiness_binding_mismatch')
    result['profile'] = profile = binding['profile']

    action_id, task_id = binding['action_id'], binding['task_id']
    action, task = state['records'].get(action_id), state['records'].get(task_id)
    original_action = _version(state, action_id, binding['action_revision'])
    original_task = _version(state, task_id, binding['task_revision'])
    if (not original_action or not action or original_action['kind'] != 'action'
            or action['kind'] != 'action' or action['payload']['task'] != task_id
            or action['payload']['task_revision'] != binding['task_revision']
            or action['payload']['state'] != 'completed'
            or _action_contract(action) != _action_contract(original_action)):
        return stop('action_contract_changed')
    if not _task_matches(state, original_task, task, execution_id):
        return stop('task_contract_changed')
    inputs = binding['input_pins']
    if inputs != dict(original_task['dependencies'], **original_action['dependencies']):
        return stop('input_binding_mismatch')

    _check_support(state, dict(inputs, **task['payload']['acceptance']), result)
    if not result['reasons']:
        cache = {}
        for ident in sorted(inputs):
            if store._effective(state, state['records'][ident], profile, cache) not in ELIGIBLE_SUPPORT:
                result['reasons'].append({'code': 'support_ineligible', 'record_id': ident})
        if not result['reasons'] and store._effective(state, task, profile, cache) != task['payload']['state']:
            result['reasons'].append({'code': 'support_ineligible', 'record_id': task_id})

    resource, expected = binding['relative_path'], binding['raw_sha256']
    output = {'relative_path': resource, 'expected_raw_sha256': expected,
              'raw_sha256': None, 'bytes': None}
    result['output'] = output
    try:
        checked = inspect(store.directory, resource, expected)
    except WorkError:
        result['reasons'].append({'code': 'output_unavailable'})
    else:
        output.update(raw_sha256=checked['raw_sha256'], bytes=checked['bytes'])
        if not checked['matches_expected']:
            result['reasons'].append({'code': 'output_digest_mismatch'})
    if not result['reasons']:
        result['status'] = 'ready'
    return result
