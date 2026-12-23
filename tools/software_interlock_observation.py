"""Run the authored interlock observation into a new, non-overwriting evidence folder."""
import argparse
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import platform
import traceback
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def sha(value):
    return hashlib.sha256(value).hexdigest()


class Results(unittest.TextTestResult):
    def startTest(self, test):
        super().startTest(test)
        self.rows.append({'case': test._testMethodName, 'outcome': 'ERROR'})

    def addSuccess(self, test):
        super().addSuccess(test)
        self.rows[-1]['outcome'] = 'PASS'

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.rows[-1]['outcome'] = 'FAIL'


def run(output):
    protocol_path = ROOT / 'evaluation/software-interlock-01/protocol.json'
    protocol = json.loads(protocol_path.read_text())
    output.mkdir(parents=True, exist_ok=False)
    observed = output / 'observed'
    observed.mkdir()
    inputs = protocol['source_files'] + ['evaluation/software-interlock-01/protocol.json']
    frozen = {name: (ROOT / name).read_bytes() for name in inputs}
    freeze = {'schema': 'software-interlock-freeze-v1', 'scope': protocol['scope'],
              'frozen_at': datetime.now(timezone.utc).isoformat(),
              'files': {name: sha(body) for name, body in frozen.items()}}
    (output / 'freeze.json').write_text(json.dumps(freeze, indent=2) + '\n')
    with zipfile.ZipFile(output / 'frozen-inputs.zip', 'x', zipfile.ZIP_DEFLATED) as z:
        for name, body in frozen.items():
            z.writestr(name, body)
    try:
        from tests import test_software_interlock as cases
        actual = unittest.defaultTestLoader.getTestCaseNames(cases.SoftwareInterlockTests)
        if actual != protocol['cases']:
            raise ValueError('Test membership differs from the declared protocol')
    except Exception:
        (output / 'preflight-error.log').write_text(traceback.format_exc())
        report = {'outcome': 'BLOCKED_BEFORE_CASES', 'total': 0, 'passed': 0,
                  'tested_input_freeze_sha256': sha((output / 'freeze.json').read_bytes())}
        (output / 'results.json').write_text(json.dumps(report, indent=2) + '\n')
        print(json.dumps(report, indent=2))
        return report
    stream = io.StringIO()
    cases.EVIDENCE_ROOT = observed
    try:
        runner = unittest.TextTestRunner(stream=stream, verbosity=2, resultclass=Results)
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(cases.SoftwareInterlockTests)
        Results.rows = []
        result = runner.run(suite)
    finally:
        cases.EVIDENCE_ROOT = None
        (output / 'unittest.log').write_text(stream.getvalue())
    drift = [name for name, body in frozen.items() if (ROOT / name).read_bytes() != body]
    report = {'schema': 'software-interlock-observation-v1', 'scope': protocol['scope'],
        'finished_at': datetime.now(timezone.utc).isoformat(), 'python': platform.python_version(),
        'platform': platform.platform(), 'base_revision': protocol['baseline_revision'],
        'tested_input_freeze_sha256': sha((output / 'freeze.json').read_bytes()),
        'cases': result.rows, 'passed': sum(row['outcome'] == 'PASS' for row in result.rows),
        'total': result.testsRun, 'errors': len(result.errors), 'failures': len(result.failures),
        'input_drift': drift, 'outcome': 'PASS' if result.wasSuccessful() and not drift
            and result.testsRun == len(protocol['cases'])
            and all(row['outcome'] == 'PASS' for row in result.rows) else 'FAIL',
        'host_permissions_isolation_hardware': 'NOT_TESTED', 'live_ai_calls': 0,
        'interpretation': 'Finite developer-authored native component observations; not universal mediation, tamper resistance, external truth, rollback or independent user validation.'}
    (output / 'results.json').write_text(json.dumps(report, indent=2) + '\n')
    manifest = {str(p.relative_to(output)): sha(p.read_bytes()) for p in sorted(output.rglob('*')) if p.is_file()}
    (output / 'SHA256.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps(report, indent=2))
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    raise SystemExit(0 if run(parser.parse_args().output)['outcome'] == 'PASS' else 1)
