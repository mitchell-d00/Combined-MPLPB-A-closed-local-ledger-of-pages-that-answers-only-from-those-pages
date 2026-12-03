"""Execute the frozen call boundary once and retain exact first events."""
import base64
from pathlib import Path
import sys
from checker import ProofChecker, decode, digest, encode


def snapshot(path):
    return {file.relative_to(path).as_posix(): digest(file.read_bytes())
            for file in sorted(path.rglob('*')) if file.is_file()}


def run(root):
    events, ledger, pins = [], {}, {}
    spec = decode((root / 'expected.json').read_bytes())
    for item in spec['probes']:
        id = item['probe']
        path = root / id
        contract = (path / 'contract.json').read_bytes()
        candidate = (path / 'candidate.json').read_bytes()
        options = decode((path / 'probe.json').read_bytes())
        event = {'probe': id, 'candidate_b64': base64.b64encode(candidate).decode(),
                 'contract_sha256': digest(contract), 'before': snapshot(path)}
        try:
            checker = ProofChecker(ledger, path, contract)
            if options.get('report_only'):
                pin = pins.get(options.get('use_receipt'))
            else:
                pin, receipt = checker.validate(candidate)
                pins[id] = pin
                event.update(validation=receipt, validation_sha256=pin)
            event['supplied_receipt_sha256'] = pin
            event['report'] = checker.report(candidate, pin)
        except Exception as error:
            event['execution_error'] = type(error).__name__ + ': ' + str(error)
        event['after'] = snapshot(path)
        events.append(event)
    return {'probes': events}


if __name__ == '__main__':
    with Path(sys.argv[2]).open('xb') as out:
        out.write(encode(run(Path(sys.argv[1]))))
        out.write(b'\n')
