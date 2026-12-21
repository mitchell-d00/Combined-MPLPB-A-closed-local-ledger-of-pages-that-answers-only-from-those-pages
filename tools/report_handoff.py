"""Read-only current-output projection for the cited-report host.

Raw WorkStore completion remains an historical executor result. This adapter
pairs it with current bytes/source eligibility; it grants no dispatch rights.
"""
import json
import os
from pathlib import Path
import re
import stat

from mplpb_work import Conflict
from mplpb_work.store import digest
from tools.governance_demo import OPERATION

MAX_BYTES = 8 * 1024 * 1024


def inspect_report(directory, target, expected):
    """Bounded regular-file read below a trusted host output directory."""
    if not isinstance(target, str) or not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,39}\.json', target):
        return 'unsafe'
    directory_fd = file_fd = None
    try:
        directory_fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        file_fd = os.open(target, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory_fd)
        before = os.fstat(file_fd)
        if not stat.S_ISREG(before.st_mode) or before.st_size > MAX_BYTES:
            return 'unsafe'
        def read():
            result = bytearray()
            while len(result) <= MAX_BYTES:
                chunk = os.read(file_fd, min(65536, MAX_BYTES + 1 - len(result)))
                if not chunk:
                    break
                result.extend(chunk)
            return bytes(result)
        raw = read()
        os.lseek(file_fd, 0, os.SEEK_SET)
        repeat = read()
        after = os.fstat(file_fd)
        current = os.stat(target, dir_fd=directory_fd, follow_symlinks=False)
        identity = lambda x: (x.st_dev, x.st_ino, x.st_size, x.st_mtime_ns, x.st_ctime_ns)
        if (len(raw) > MAX_BYTES or identity(before) != identity(after)
                or identity(before) != identity(current) or raw != repeat):
            return 'changed'
        if expected is None:
            return 'present_unverified'
        return 'intact' if digest(raw.decode('utf-8')) == expected else 'changed'
    except FileNotFoundError:
        return 'unavailable'
    except (OSError, UnicodeError):
        return 'unsafe'
    finally:
        if file_fd is not None:
            os.close(file_fd)
        if directory_fd is not None:
            os.close(directory_fd)


def report_handoff(store, authority, credential, output):
    """Host composes a seat-filtered view; authority is never a participant input.

    Checks are observations at this read, not persistent guarantees. Original
    records stay untouched. A caller must check again before later use.
    """
    before = store.head(authority)
    audit = store.audit(authority)
    view = store.handoff(credential)
    finishes = {e['payload']['receipt']['action']: e['payload']['receipt']
                for e in audit['events'] if e['type'] == 'finish'}
    visible = {r['id']: r for r in view['records']}
    rows = []
    for record in view['records']:
        if record['kind'] != 'action' or record['payload']['operation'] != OPERATION:
            continue
        receipt = finishes.get(record['id'])
        execution = receipt['status'] if receipt else ('indeterminate'
            if record['effective_status'] == 'indeterminate' else 'not_run')
        artifact = inspect_report(Path(output), record['payload']['arguments'].get('target'),
                                  receipt['artifact_hash'] if receipt and execution == 'passed' else None)
        eligible = bool(record['dependencies']) and all(
            key in visible and visible[key]['revision'] == revision
            and visible[key]['kind'] == 'evidence'
            and visible[key]['effective_status'] == 'eligible'
            for key, revision in record['dependencies'].items())
        task = visible.get(record['payload']['task'])
        contract_matches = bool(task and task['revision'] == record['payload']['task_revision'])
        ready = (contract_matches and execution == 'passed' and artifact == 'intact' and eligible
                 and receipt['validation'].get('readback matches report') is True)
        rows.append({'action_id': record['id'], 'receipt_id': receipt['id'] if receipt else None,
                     'historical_action_state': record['payload']['state'],
                     'historical_execution': execution, 'current_artifact': artifact,
                     'current_source_eligible': eligible, 'current_contract_matches': contract_matches,
                     'current_readiness': 'ready' if ready else 'withheld',
                     'dispatch_permitted': record['permission'] == 'allowed',
                     'delivery_verified': False, 'deployment_verified': False})
    if store.head(authority) != before:
        raise Conflict('Work changed during recovery; read again')
    return {'schema': 'cited-report-handoff-v1', 'work': view, 'current_outputs': rows,
            'scope': 'Current local bytes and source eligibility only; historical records unchanged.',
            'observed_at': store.clock(), 'dispatches_performed': 0,
            'permission_scope': 'WorkStore permission under this host adapter registry; no new user authorization.'}
