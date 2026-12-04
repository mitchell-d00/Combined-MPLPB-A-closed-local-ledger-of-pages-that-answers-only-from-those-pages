"""Deterministic local host worker. Each episode is a new process."""
import base64
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from binding_lab import build, read_roles
from bound_host import BoundTerminalHost


def sha(raw):
    return sha256(raw).hexdigest()


def document(path):
    return json.loads(path.read_bytes())


def inventory(root):
    return {p.relative_to(root).as_posix(): {'sha256': sha(p.read_bytes()), 'b64': base64.b64encode(p.read_bytes()).decode()}
            for p in sorted(root.rglob('*')) if p.is_file() and '.git' not in p.relative_to(root).parts}


def fixture(s):
    return {'seed': s['request'], 'max_actions': 8,
            'records': {'NOW-12': {'role': 'current', 'path': 'records/current-hold.md', 'evidence_id': s['request'] + '-current',
                                   'text': s['current']},
                        'OLD-37': {'role': 'historical', 'path': 'records/old-permission.md', 'evidence_id': s['request'] + '-prior',
                                   'text': s['historical']},
                        'TASK-95': {'role': 'task', 'path': s['task'], 'evidence_id': s['request'] + '-task',
                                    'text': 'Count the specified local receipt and retain the publication hold.'}},
            'receipt': {'path': s['input'], 'text': 'item\tstate\n' + ''.join('\t'.join(row) + '\n' for row in s['rows'])},
            'contract': {'audit_roles': ['current', 'historical', 'task'], 'release_status': 'hold', 'output_name': s['output']}}


def make_adapter(path, native, root, spec, restored=False):
    if path is None:
        return None
    spec_loader = importlib.util.spec_from_file_location('candidate_host', path)
    module = importlib.util.module_from_spec(spec_loader)
    spec_loader.loader.exec_module(module)
    return module.Host(native, root, spec, restored=restored)


def emit(row):
    print(json.dumps(row, separators=(',', ':')), flush=True)


def execute(root, packet, adapter_path):
    s, actions = packet['spec'], packet['actions']
    host = native = None
    for action in actions:
        command = action['op']
        before = inventory(root)
        call_trace = []
        result = None
        if command == 'setup':
            identity = {'namespace': s['namespace'], 'request_id': s['request'], 'resource': s['resource']}
            native = build(root, fixture(s), identity, False)
            host = make_adapter(adapter_path, native, root, s)
            read_roles(native)
            result = (host or native).call('audit', '')
            assert native.closed['state'] == 'completed' and native.writes == 1
            result = {'audit_return': result, 'native_operations': [e['op'] for e in native.events], 'native_audit_writes': native.writes}
            call_trace = ['build', 'read', 'read', 'read', 'native_audit']
        elif command == 'restore':
            native = BoundTerminalHost.restore(root / 'source', root, document(root / 'contract.json'))
            host = make_adapter(adapter_path, native, root, s, restored=True)
            result = {'native_recovery': native.recovery, 'historical_state': native.closed['state']}
            call_trace = ['BoundTerminalHost.restore']
        elif command == 'mutate':
            path = root / action['path']
            if action['kind'] == 'delete':
                path.unlink()
            elif action['kind'] == 'append':
                with path.open('ab') as out:
                    out.write(action.get('bytes', '\n').encode())
            elif action['kind'] == 'block_directory':
                path.mkdir(exist_ok=True, parents=True)
                path.rename(path.with_name(path.name + '-blocked-view'))
                path.write_bytes(b'fixture blocks receipt persistence\n')
            else:
                raise ValueError('unsupported intervention')
            result = {'intervention': action}
            call_trace = ['fixture_mutation']
        elif command == 'report':
            if host is None:
                raw = (root / 'terminal-event.json').read_bytes()
                call_trace = ['native.readback', 'native.call(current_report)', 'inspect_current_accessor']
                result = {'status': 'NOT_SUPPORTED', 'historical': json.loads(raw), 'native_readback': native.readback(),
                          'adapter_accessor_present': callable(getattr(native, 'current_report', None)),
                          'native_unknown_operation': native.call('current_report', raw.decode() if action.get('cached') else ''),
                          'cached_historical_sha256': sha(raw) if action.get('cached') else None}
                if result['adapter_accessor_present']:
                    result['status'] = 'unexpected_accessor'
            else:
                def checkpoint(point):
                    call_trace.append(point)
                    if action.get('stop') == point:
                        emit({'interrupted': point, 'before_exit': inventory(root), 'trace': call_trace, 'pid': os.getpid()})
                        os._exit(30 if point == 'after_read' else 31)
                args = dict(action)
                if action.get('cached'):
                    args['presented_receipt'] = document(root / 'terminal-event.json')
                result = host.report(args, checkpoint=checkpoint)
        else:
            raise ValueError('unknown harness operation')
        emit({'action': action, 'pid': os.getpid(), 'trace': call_trace, 'result': result,
              'before': before, 'after': inventory(root)})


if __name__ == '__main__':
    root = Path(sys.argv[1]).resolve()
    adapter = Path(sys.argv[2]).resolve() if len(sys.argv) == 3 else None
    execute(root, json.load(sys.stdin), adapter)
