"""Trusted request attribution for the existing local terminal host."""
import json

from gate import digest, encode
from terminal_host import TerminalHost, bind_snapshot


def _require_identity(contract):
    for name in ("host_namespace", "request_id", "output_resource"):
        value = contract.get(name)
        if not isinstance(value, str) or not value or value != value.strip():
            raise ValueError("trusted_request_identity_required")


def bind_request(repository, contract, *, namespace, request_id, resource):
    scoped = bind_snapshot(repository, contract, request_id)
    scoped.update(host_namespace=namespace, output_resource=resource, permitted_effect="local_audit")
    _require_identity(scoped)
    return scoped


def _check_terminal(contract, raw):
    try:
        envelope = json.loads(raw)
        event = envelope["event"]
        valid_checksum = envelope["sha256"] == digest(encode(event))
        bound = (event["request_id"] == contract["request_id"] and
                 event["contract_sha256"] == digest(encode(contract)))
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError("terminal_event_invalid") from error
    if not valid_checksum or not bound:
        raise ValueError("terminal_event_binding_mismatch")


class BoundTerminalHost(TerminalHost):
    def __init__(self, repository, directory, contract, *, new=True):
        _require_identity(contract)
        super().__init__(repository,directory,contract,new=new)

    @classmethod
    def restore(cls, repository, directory, contract):
        _require_identity(contract)
        terminal = directory / "terminal-event.json"
        if terminal.is_file():
            # Validate attribution before the original restore reconciles journal state.
            _check_terminal(contract,terminal.read_bytes())
        return super().restore(repository,directory,contract)
