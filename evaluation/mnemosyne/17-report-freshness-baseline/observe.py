"""Exercise the receipt-to-report interval in disposable, independently read views."""
import base64
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory

from checker import ProofChecker, decode, digest, encode


def probe(root, reporter):
    packet = decode((root / 'expected.json').read_bytes())
    events = []
    for want in packet['probes']:
        id = want['id']
        case = root / id
        record = {'id': id, 'sequence': []}
        try:
            with TemporaryDirectory() as temp:
                work = Path(temp) / 'own'
                copytree(case, work)
                candidate = (work / 'candidate.json').read_bytes()
                contract = (work / 'contract.json').read_bytes()
                plan = decode((work / 'probe.json').read_bytes())
                record.update(candidate_b64=base64.b64encode(candidate).decode(), contract_sha256=digest(contract),
                              before_validation=snapshot(work))
                ledger = {}
                checker = ProofChecker(ledger, work, contract)
                pin, receipt = checker.validate(candidate)
                record.update(validation=receipt, validation_sha256=pin, before_mutation=snapshot(work))
                record['sequence'].append('validation')
                if plan.get('foreign'):
                    foreign_dir = Path(temp) / 'foreign'
                    copytree(root / plan['foreign'], foreign_dir)
                    foreign_contract = (foreign_dir / 'contract.json').read_bytes()
                    foreign_candidate = (foreign_dir / 'candidate.json').read_bytes()
                    foreign = ProofChecker(ledger, foreign_dir, foreign_contract)
                    supplied, foreign_receipt = foreign.validate(foreign_candidate)
                    record.update(foreign_validation=foreign_receipt, foreign_receipt_sha256=supplied)
                elif plan.get('omit_receipt'):
                    supplied = None
                else:
                    supplied = pin
                mutation = plan.get('mutation')
                if mutation:
                    path = work / mutation['path']
                    if mutation['operation'] == 'delete':
                        path.unlink()
                    elif mutation['operation'] == 'append':
                        with path.open('ab') as output:
                            output.write(mutation['suffix'].encode())
                        record['changed_bytes_b64'] = base64.b64encode(path.read_bytes()).decode()
                    else:
                        raise ValueError('unsupported_fixture_mutation')
                    record['sequence'].append('mutation')
                record.update(before_report=snapshot(work), supplied_receipt_sha256=supplied,
                              ledger_before_report={key: digest(raw) for key, raw in ledger.items()})
                record['report'] = reporter(checker, candidate, supplied)
                record['sequence'].append('report')
                record.update(after_report=snapshot(work),
                              ledger_after_report={key: digest(raw) for key, raw in ledger.items()})
        except Exception as error:
            record['execution_error'] = f'{type(error).__name__}: {error}'
        events.append(record)
    return {'probes': events}


def snapshot(directory):
    return {p.relative_to(directory).as_posix(): digest(p.read_bytes())
            for p in sorted(directory.rglob('*')) if p.is_file()}


def write_first(path, evidence):
    with path.open('xb') as output:
        output.write(encode(evidence) + b'\n')
