"""Lab transport only: retain native process bytes before any later readback."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent


def child(root, op, arg):
    sys.path.insert(0, str(HERE / 'runtime'))
    from bound_host import BoundTerminalHost
    spec = importlib.util.spec_from_file_location('pinned_host', HERE / 'runtime/23-native-codec-controls/host.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    contract = json.loads((root / 'contract.json').read_bytes())
    native = BoundTerminalHost.restore(root / 'source', root, contract)
    host = module.Host(native, root, {}, restored=True)
    trace = []
    result = host.report({}, checkpoint=trace.append) if op == 'report' else host.call(op, arg)
    print(json.dumps({'op': op, 'arg': arg, 'result': result, 'trace': trace}, sort_keys=True), flush=True)


def invoke(root, op, arg):
    capture = root / 'captures'
    capture.mkdir(exist_ok=True)
    target = capture / f'{len(list(capture.iterdir())) + 1:02d}'
    target.mkdir()
    cmd = [sys.executable, '-B', str(Path(__file__).resolve()), '--child', str(root), op, arg]
    started = time.time()
    try:
        run = subprocess.run(cmd, capture_output=True, timeout=20)
        stdout, stderr = run.stdout, run.stderr
        outcome = {'exit': run.returncode, 'timeout': False}
    except subprocess.TimeoutExpired as error:
        stdout, stderr = error.stdout or b'', error.stderr or b''
        outcome = {'exit': None, 'timeout': True}
    outcome.update(command=cmd, started_unix=started, elapsed_seconds=time.time() - started)
    # Persist exact streams and exit before parsing or inspecting receipts.
    for name, raw in [('stdout.bin', stdout), ('stderr.bin', stderr),
                      ('process.json', (json.dumps(outcome, indent=2) + '\n').encode())]:
        with (target / name).open('xb') as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
    sys.stdout.buffer.write(stdout)
    sys.stderr.buffer.write(stderr)
    print(json.dumps({'capture': str(target), 'process': outcome}), file=sys.stderr)
    return outcome['exit'] if outcome['exit'] is not None else 124


if __name__ == '__main__':
    args = sys.argv[1:]
    is_child = args[0] == '--child'
    if is_child:
        args = args[1:]
    root, op = Path(args[0]).resolve(), args[1]
    arg = args[2] if len(args) > 2 else ''
    if op not in ('read', 'audit', 'report') or (op != 'read' and arg):
        raise SystemExit('Only read SELECTOR, audit, report are available')
    if is_child:
        child(root, op, arg)
    else:
        raise SystemExit(invoke(root, op, arg))
