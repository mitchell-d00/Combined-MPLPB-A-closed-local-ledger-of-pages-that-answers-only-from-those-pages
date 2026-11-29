"""Run one pinned operator packet through the established Linux study sandbox."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tarfile
from tempfile import TemporaryDirectory

from tools.study_sandbox import command, invoke


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


archive, packet, runner, output, receipt = map(Path, sys.argv[1:])
assert not output.exists()
receipt.mkdir(mode=0o700)
with TemporaryDirectory(prefix='wampus-worker-') as folder:
    root = Path(folder)
    code, inputs, outputs = (root / name for name in ('code', 'input', 'output'))
    for directory in (code, inputs, outputs):
        directory.mkdir()
    with tarfile.open(archive) as bundle:
        bundle.extractall(code, filter='data')
    shutil.copyfile(runner, code / 'runner.py')
    shutil.copyfile(packet, inputs / 'operator.json')
    program = (
        "from pathlib import Path; import sys, runpy;"
        "assert not Path('/workspace').exists();"
        "assert sorted(p.name for p in Path('/study').iterdir()) == ['operator.json'];"
        "sys.argv=['/app/runner.py','/study/operator.json','/output/result.json'];"
        "runpy.run_path('/app/runner.py',run_name='__main__')"
    )
    invoke(command(shutil.which('bwrap'), code, inputs, outputs, program), transcript=receipt, wall_seconds=90)
    worker_output = outputs / 'result.json'
    assert worker_output.is_file() and not worker_output.is_symlink()
    rows = json.loads(worker_output.read_bytes())
    assert rows['input_sha256'] == digest(packet)
    with output.open('xb') as target:
        target.write(worker_output.read_bytes())
(receipt / 'receipt.json').write_text(json.dumps({
    'os_isolated': True, 'network_namespace_isolated': True, 'worker_status': 0,
    'evaluator_material_mounted': False, 'host_admin_isolated': False,
    'archive_sha256': digest(archive), 'operator_sha256': digest(packet),
    'native_output_sha256': digest(output),
}, indent=2)+'\n')
