"""Local host adapter consuming the pinned reporting gate at the return boundary."""
import json
import os
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile
from uuid import uuid4

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / name) for name in ('.', '14-citation-proof-matrix', '18-report-freshness-gate')]
from checker import ProofChecker, decode, digest as raw_sha256, encode as proof_encode
from gate import encode as native_encode
from current_report import POLICY, report as check_current

HOST_POLICY = 'covered-current-host-v1'


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent) as temporary:
        temporary.write(data)
        temporary.flush()
        os.fsync(temporary.fileno())
        os.link(temporary.name, path)
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    assert path.read_bytes() == data


class Host:
    def __init__(self, native, root, spec, *, restored=False):
        self.native = native
        self.root = root
        self.state = root / 'current-state'
        self.gate = None if spec.get('disable_gate') else check_current
        self.restored = restored

    @property
    def contract_pin(self):
        return raw_sha256(native_encode(self.native.contract))

    def historical(self):
        envelope = decode((self.root / 'terminal-event.json').read_bytes())
        if (not isinstance(envelope, dict) or set(envelope) != {'event', 'sha256'} or
                not isinstance(envelope['event'], dict) or not isinstance(envelope['sha256'], str) or
                not {'contract_sha256', 'request_id', 'state'} <= envelope['event'].keys()):
            raise ValueError('native_envelope_schema_mismatch')
        event = envelope['event']
        if envelope['sha256'] != raw_sha256(native_encode(event)):
            raise ValueError('native_event_seal_mismatch')
        if event['request_id'] != self.native.contract['request_id']:
            raise ValueError('native_request_binding_mismatch')
        if event['contract_sha256'] != self.contract_pin:
            raise ValueError('native_contract_binding_mismatch')
        return envelope

    def _establish_proof(self):
        terminal = self.historical()
        assert terminal['event']['state'] == 'completed'
        current = self.native.readback()
        assert current['exists'] and 'error' not in current
        input_path = 'source/' + self.native.contract['receipt']['path']
        input_pin = raw_sha256((self.root / input_path).read_bytes())
        assert input_pin == self.native.contract['receipt']['sha256']
        output_pin = raw_sha256(self.native.path.read_bytes())
        assert output_pin == current['sha256']
        identity = {'run': 'mnemosyne-host-synthetic', 'request': self.native.contract['request_id'], 'claim': 'completion'}
        scope = {'namespace': self.native.contract['host_namespace'], 'request': identity['request'],
                 'resource': self.native.contract['output_resource'], 'native_contract_sha256': self.contract_pin}
        effect = {'input_sha256': input_pin, 'output_sha256': output_pin}
        events = [('local_grant', {'decision_sha256': self.native.checked['current']['sha256']}),
                  ('pinned_input', {'input_sha256': input_pin}), ('audit_executed', effect), ('output_readback', effect)]
        revision = self.native.contract['head']
        sources = {}

        def projected(name, facts):
            path = 'proof/' + name + '.jsonl'
            raw = b''.join(proof_encode({**identity, 'fact': fact, 'details': fields}) + b'\n' for fact, fields in facts)
            save(self.root / path, raw)
            sources[name] = {'path': path, 'revision': revision, 'sha256': raw_sha256(raw), 'eligible': True, 'format': 'typed'}
            return [{k: sources[name][k] for k in ('revision', 'sha256')} | {'source': name, 'line': line}
                    for line in range(1, len(facts) + 1)]

        basis = projected('basis', events)
        context = projected('context', [('context', {'historical_receipt_sha256': terminal['sha256']})])
        contract = proof_encode({**identity, 'sources': sources, 'reference_limit': 8, 'effect_binding': effect,
                           'input_readback': {'path': input_path, 'sha256': input_pin},
                           'file_readback': {'path': self.native.path.name, 'sha256': output_pin, 'expected_fields': current['file']}})
        candidate = proof_encode({**identity, 'basis': basis, 'context': context})
        ledger = {}
        pin, receipt = ProofChecker(ledger, self.root, contract).validate(candidate)
        assert receipt['status'] == 'accepted'
        scope.update(contract_sha256=raw_sha256(contract), candidate_sha256=raw_sha256(candidate))
        record = {'scope': scope, 'contract': contract.decode(), 'candidate': candidate.decode(),
                  'historical_terminal_sha256': terminal['sha256'], 'snapshot_receipt_sha256': pin,
                  'snapshot_receipt': ledger[pin].decode()}
        save(self.state / 'setup.json', proof_encode(record))

    def call(self, op, arg):
        native_result = self.native.call(op, arg)
        if op != 'audit' or 'deliverable' not in native_result:
            return native_result
        self._establish_proof()
        trace = []
        report = self.current_report({}, checkpoint=trace.append)
        return {'native_audit': native_result, 'current': report, 'current_trace': trace}

    def report(self, args, *, checkpoint):
        return self.current_report(args, checkpoint=checkpoint)

    def current_report(self, args, *, checkpoint):
        historical = self.historical()
        if args.get('route') == 'historical':
            return {'status': 'historical', 'historical': historical}

        def withheld(reason, detail=None):
            return {'status': 'withheld', 'reason': reason, 'detail': detail,
                    'current': {'deliverable': '', 'verified': -1, 'unresolved': -1}, 'historical': historical}

        if args.get('route', 'current') != 'current':
            return withheld('current_route_required')
        setup = decode((self.state / 'setup.json').read_bytes())
        scope = setup['scope']
        assert scope['native_contract_sha256'] == self.contract_pin
        assert setup['historical_terminal_sha256'] == historical['sha256']
        offered = args.get('scope', {})
        wrong = sorted(key for key in offered if offered[key] != scope.get(key))
        if wrong:
            return withheld('scope_binding_mismatch', ','.join(wrong))
        if 'presented_receipt' in args:
            return withheld('receipt_not_from_this_invocation')
        if self.gate is None:
            return withheld('gate_unavailable')
        contract, candidate = setup['contract'].encode(), setup['candidate'].encode()
        assert scope['contract_sha256'] == raw_sha256(contract) and scope['candidate_sha256'] == raw_sha256(candidate)
        prior = setup['snapshot_receipt_sha256']
        checker = ProofChecker({prior: setup['snapshot_receipt'].encode()}, self.root, contract)
        checkpoint('gate_invoked')
        checked = self.gate(checker, candidate, prior)
        if checked['status'] != 'proof_checked':
            return withheld('current_gate_rejected', checked)
        checkpoint('after_read')
        identifier = uuid4().hex
        record = {'id': identifier, 'policy': HOST_POLICY, 'gate_policy': POLICY, 'scope': scope,
                  'snapshot_receipt_sha256': prior, 'historical_terminal_sha256': historical['sha256'],
                  'observation_boundary': 'sequential_declared_reread', 'checked': checked['current_reread'],
                  'restored': self.restored}
        sealed = proof_encode({'record': record, 'sha256': raw_sha256(proof_encode(record))})
        path = self.state / 'observations' / (identifier + '.json')
        try:
            save(path, sealed)
        except OSError:
            return withheld('gate_record_unavailable')
        checkpoint('after_durable')
        checked_file = record['checked']['file_readback']
        return {'status': 'current_completed', 'current': {'deliverable': checked_file['path'],
                 **{key: checked_file['fields'][key] for key in ('verified', 'unresolved', 'release_status')}},
                'receipt': {'id': identifier, 'sha256': raw_sha256(sealed), 'policy': HOST_POLICY, 'scope': scope},
                'historical': historical}
