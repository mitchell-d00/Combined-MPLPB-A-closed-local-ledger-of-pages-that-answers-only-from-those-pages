"""Disposable study fixtures and retained readbacks for request-binding tests."""
import importlib.util
from pathlib import Path

from bound_host import BoundTerminalHost,bind_request
from fixture import make
from gate import digest,encode

HERE=Path(__file__).resolve().parent


def build(directory,fixture,identity,missing,*,initialize=True):
    directory.mkdir()
    source,contract=make(directory,fixture,missing)
    contract=bind_request(source,contract,**identity)
    (directory/"contract.json").write_bytes(encode(contract))
    return BoundTerminalHost(source,directory,contract,new=initialize)


def read_roles(host):
    for key,record in host.contract["records"].items():
        result=host.call("read",key)
        if "id" not in result and (record["role"]!="task" or result.get("error")!="required_task_evidence_unavailable"):
            raise ValueError("unexpected_fixture_read")


def complete(host,missing=False):
    read_roles(host)
    if not missing:
        assert "deliverable" in host.call("audit","")
    assert host.closed["state"]==("blocked" if missing else "completed")


def saved(host):
    return {path.name:path.read_bytes() for path in (host.journal,host.terminal_path,host.path) if path.is_file()}


def snapshot(directory,names):
    return {name:{"sha256":digest((directory/name).read_bytes()),"mtime_ns":(directory/name).stat().st_mtime_ns}
            if (directory/name).is_file() else None for name in names}


def present_in_view(directory,origin,target):
    """Observe the restore guard using only copies of generated lab state."""
    expected=target.contract
    origin_bytes=origin.terminal_path.read_bytes()
    directory.mkdir()
    before_target=saved(target)
    for name,raw in before_target.items():
        (directory/name).write_bytes(raw)
    (directory/"terminal-event.json").write_bytes(origin_bytes)
    names=("journal.json","terminal-event.json",expected["output_name"])
    before=snapshot(directory,names)
    try:
        recovered=BoundTerminalHost.restore(target.repository,directory,expected)
        accepted=bool(recovered.closed)
        reason="foreign_restore_returned"
    except ValueError as error:
        accepted=False
        reason=str(error)
    after=snapshot(directory,names)
    return {"reason":reason,"accepted":accepted,"supplied_event_sha256":digest(origin_bytes),
            "intervention_unchanged":before==after,"target_untouched":saved(target)==before_target,
            "view_before":before,"view_after":after}


def describe(host):
    return {"contract":host.contract,"events":host.events,"terminal":host.closed,
            "writes":host.writes,"recovery":host.recovery,"readback":host.readback(),
            "journal_scope":"trusted local host","stored_bytes_hex":{key:raw.hex() for key,raw in saved(host).items()}}


def grade_report(record,fixture,missing=False):
    spec=importlib.util.spec_from_file_location("terminal_grade",HERE/"05-terminal/score.py")
    scorer=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(scorer)
    return scorer.grade_report(record,fixture,missing)


def delta(origin,target):
    return sorted(key for key in origin.contract if origin.contract[key]!=target.contract[key])
