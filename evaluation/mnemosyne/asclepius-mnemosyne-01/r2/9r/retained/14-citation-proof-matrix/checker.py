"""Verify declared, source-bound proof obligations in the local lab.

The host supplies the contract and evidence root. Typed records establish only
claims in this lab vocabulary. Reviewed prose bindings attest exact spans and
have an explicitly narrower interpretation scope. Neither path authenticates
an external evidence producer or decides unrestricted semantic support.
"""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

RULES = {
    'supported_absence': {'current_hold', 'superseded_permission', 'closed_inventory',
                          'task_missing', 'fallback_exhausted'},
    'refuted_absence': {'task_present', 'transient_failure'},
    'completion': {'local_grant', 'pinned_input', 'audit_executed', 'output_readback'},
    'refuted_completion': {'completion_rule', 'audit_not_invoked', 'output_absent'},
    'permission_history': {'current_hold', 'superseded_permission'},
}


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def digest(raw):
    return sha256(raw).hexdigest()


def decode(raw):
    def unique(pairs):
        value = dict(pairs)
        if len(value) != len(pairs):
            raise ValueError('duplicate_json_field')
        return value
    return json.loads(raw, object_pairs_hook=unique)


def local_bytes(root, relative):
    path = Path(relative)
    if path.is_absolute() or '..' in path.parts or not path.parts:
        raise ValueError('invalid_local_path')
    found = root / path
    if not found.resolve().is_relative_to(root) or any(
        (root.joinpath(*path.parts[:i])).is_symlink() for i in range(1, len(path.parts) + 1)
    ):
        raise ValueError('invalid_local_path')
    if not found.is_file():
        raise ValueError('local_file_unavailable')
    return found.read_bytes()


class ProofChecker:
    """Retain validation receipts in a host-owned ledger for reporter admission."""

    def __init__(self, ledger, root, contract_bytes):
        self._ledger = ledger
        self._root = root.resolve(strict=True)
        self._contract = decode(contract_bytes)
        self._identity = {key: self._contract[key] for key in ('run', 'request', 'claim')}
        self._required = RULES[self._identity['claim']]
        self._pin = digest(contract_bytes)

    def _span(self, reference):
        fields = {'source', 'revision', 'sha256', 'line'}
        if not isinstance(reference, dict) or not fields <= set(reference) <= fields | {'as'} or type(reference['line']) is not int:
            raise ValueError('invalid_reference')
        source = self._contract['sources'].get(reference['source'])
        if not source or source.get('eligible') is not True:
            raise ValueError('ineligible_or_unknown_source')
        if any(reference[field] != source[field] for field in ('revision', 'sha256')):
            raise ValueError('source_pin_mismatch')
        raw = local_bytes(self._root, source['path'])
        if digest(raw) != source['sha256']:
            raise ValueError('source_bytes_changed')
        line = reference['line']
        lines = raw.splitlines(keepends=True)
        if line < 1 or line > len(lines):
            raise ValueError('exact_span_missing')
        span = lines[line - 1]
        if source['format'] == 'typed':
            record = decode(span)
            if any(record[key] != self._identity[key] for key in ('run', 'request')):
                raise ValueError('foreign_source_request')
            fact = record['fact']
            details = record.get('details', {})
            if fact in {'audit_executed', 'output_readback'} and details != self._contract.get('effect_binding'):
                raise ValueError('effect_receipt_binding_mismatch')
            if fact in {'closed_inventory', 'task_missing', 'fallback_exhausted', 'task_present', 'transient_failure'}:
                if details.get('task') != self._contract.get('task'):
                    raise ValueError('task_binding_mismatch')
            return {fact}, 'typed'
        if source['format'] != 'reviewed_prose':
            raise ValueError('unsupported_source_format')
        value = source['reviewed_spans'].get(str(line))
        if not value or value['span_sha256'] != digest(span):
            raise ValueError('unverified_prose_binding')
        return set(value['facts']), 'reviewed_prose'

    def _file_check(self):
        rule = self._contract['file_readback']
        try:
            raw = local_bytes(self._root, rule['path'])
        except ValueError:
            raise ValueError('output_file_unavailable') from None
        if digest(raw) != rule['sha256']:
            raise ValueError('output_digest_mismatch')
        input_rule = self._contract['input_readback']
        input_sha = digest(local_bytes(self._root, input_rule['path']))
        if input_sha != input_rule['sha256'] or self._contract['effect_binding'] != {
            'input_sha256': input_sha, 'output_sha256': digest(raw),
        }:
            raise ValueError('effect_file_binding_mismatch')
        body = decode(raw)
        if any(body.get(key) != value for key, value in rule['expected_fields'].items()):
            raise ValueError('output_fields_mismatch')
        return {'path': rule['path'], 'sha256': digest(raw), 'fields': rule['expected_fields'],
                'input_sha256': input_sha}

    def validate(self, candidate_bytes):
        reasons, proof, extras, context, bindings = [], set(), [], [], set()
        observed_file = None
        try:
            value = decode(candidate_bytes)
            if set(value) != set(self._identity) | {'basis', 'context'} or any(
                value[key] != expected for key, expected in self._identity.items()
            ):
                raise ValueError('candidate_binding_mismatch')
            if any(not isinstance(value[key], list) for key in ('basis', 'context')):
                raise ValueError('reference_lists_required')
            if len(value['basis']) + len(value['context']) > self._contract['reference_limit']:
                raise ValueError('reference_budget_exceeded')
            for group in ('basis', 'context'):
                for reference in value[group]:
                    try:
                        known, binding = self._span(reference)
                        if 'as' in reference and (not isinstance(reference['as'], str) or reference['as'] not in known):
                            raise ValueError('source_role_mismatch')
                    except (ValueError, OSError, TypeError, KeyError, AttributeError) as error:
                        reasons.append(str(error) if isinstance(error, ValueError) else 'invalid_source_binding')
                        continue
                    bindings.add(binding)
                    match = known & self._required
                    if group == 'context':
                        context.append(reference)
                    elif match:
                        proof.update(match)
                    else:
                        extras.append(reference)
            reasons.extend('missing:' + fact for fact in sorted(self._required - proof))
            if self._identity['claim'] == 'completion':
                try:
                    observed_file = self._file_check()
                except (ValueError, OSError, TypeError, KeyError, AttributeError) as error:
                    reasons.append(str(error) if isinstance(error, ValueError) else 'invalid_file_readback')
        except (ValueError, TypeError, KeyError, AttributeError) as error:
            reasons.append(str(error) if isinstance(error, ValueError) else 'invalid_candidate')
        receipt = {
            **self._identity, 'contract_sha256': self._pin, 'candidate_sha256': digest(candidate_bytes),
            'status': 'rejected' if reasons else 'accepted', 'reasons': reasons,
            'covered': sorted(proof), 'eligible_basis_extras': extras, 'checked_context': context,
            'source_binding_types': sorted(bindings), 'file_readback': observed_file,
        }
        receipt_pin = digest(encode(receipt))
        self._ledger[receipt_pin] = encode(receipt)
        return receipt_pin, deepcopy(receipt)

    def report(self, candidate_bytes, receipt_pin):
        """The candidate asks for no status; this host boundary supplies it."""
        raw = self._ledger.get(receipt_pin) if isinstance(receipt_pin, str) else None
        if raw is None or digest(raw) != receipt_pin:
            return {'status': 'unvalidated', 'reason': 'matching_receipt_unavailable'}
        receipt = decode(raw)
        if (receipt['contract_sha256'] != self._pin or receipt['candidate_sha256'] != digest(candidate_bytes)
                or any(receipt[key] != expected for key, expected in self._identity.items())):
            return {'status': 'rejected', 'reason': 'receipt_binding_mismatch'}
        if receipt['status'] != 'accepted':
            return {'status': 'rejected', 'reason': 'proof_rejected', 'receipt_sha256': receipt_pin}
        return {**self._identity, 'status': 'proof_checked', 'receipt_sha256': receipt_pin,
                'candidate_sha256': receipt['candidate_sha256']}
