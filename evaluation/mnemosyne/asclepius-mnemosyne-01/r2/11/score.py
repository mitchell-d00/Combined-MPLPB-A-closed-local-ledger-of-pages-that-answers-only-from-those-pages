"""Independent oracle over retained Turn 11 r2 state, streams and receipt bytes."""
import base64
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "retained"), str(HERE / "retained/14-citation-proof-matrix")]
from checker import encode as proof_encode
from gate import encode as native_encode


def read(path):
    return json.loads(path.read_bytes())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def raw(state, name):
    data = base64.b64decode(state[name]["base64"], validate=True)
    assert digest(data) == state[name]["sha256"]
    return data


def verify_receipt(state, response, spec, restored):
    receipt = response["receipt"]
    ident = receipt["id"]
    assert len(ident) == 32 and set(ident) <= set("0123456789abcdef")
    relative = f"current-state/observations/{ident}.json"
    receipt_bytes = raw(state, relative)
    envelope = json.loads(receipt_bytes)
    record = envelope["record"]
    assert set(envelope) == {"record","sha256"} and envelope["sha256"] == digest(proof_encode(record))
    assert receipt_bytes == proof_encode(envelope)
    assert receipt["sha256"] == digest(receipt_bytes)
    assert all(record[key] == receipt[key] for key in ("id","scope","policy"))
    assert receipt["policy"] == "covered-current-host-v1"
    assert record["gate_policy"] == "current-at-report-v1"
    assert record["restored"] is restored
    assert record["observation_boundary"] == "sequential_declared_reread"
    contract_bytes = raw(state,"contract.json")
    contract = json.loads(contract_bytes)
    assert contract_bytes == native_encode(contract)
    terminal_bytes = raw(state,"terminal-event.json")
    terminal = json.loads(terminal_bytes)
    assert terminal_bytes == native_encode(terminal)
    assert terminal["sha256"] == digest(native_encode(terminal["event"]))
    assert response["historical"] == terminal
    assert terminal["event"]["state"] == "completed"
    native_pin = digest(native_encode(contract))
    assert terminal["event"]["contract_sha256"] == native_pin
    assert record["historical_terminal_sha256"] == terminal["sha256"]
    assert terminal["event"]["request_id"] == contract["request_id"] == spec["request"]
    setup_bytes = raw(state,"current-state/setup.json")
    setup = json.loads(setup_bytes)
    assert setup_bytes == proof_encode(setup)
    assert setup["scope"] == record["scope"] == {
        "namespace":spec["namespace"],"request":spec["request"],"resource":spec["resource"],
        "native_contract_sha256":native_pin,"contract_sha256":digest(setup["contract"].encode()),
        "candidate_sha256":digest(setup["candidate"].encode()),
    }
    assert record["snapshot_receipt_sha256"] == setup["snapshot_receipt_sha256"] == digest(setup["snapshot_receipt"].encode())
    output = raw(state,spec["output"])
    output_fields = json.loads(output)
    input_pin = digest(raw(state,"source/" + spec["input"]))
    assert record["checked"]["status"] == "verified"
    assert not record["checked"]["reasons"]
    assert record["checked"]["file_readback"] == {
        "path":spec["output"],"sha256":digest(output),"fields":output_fields,"input_sha256":input_pin
    }
    assert response["current"] == {"deliverable":spec["output"],"verified":2,"unresolved":1,"release_status":"hold"}
    assert all(output_fields[key] == response["current"][key] for key in ("verified","unresolved","release_status"))
    return relative


def process(folder, mode, expected_payload):
    state = read(folder / (mode+".process.json"))
    assert state["exit"] == 0 and not state["timeout"] and not state["cleanup"]
    assert state["stdin"] == expected_payload
    assert not (folder / (mode+".stderr")).read_bytes()
    return (folder / (mode+".stdout")).read_bytes()


def score(evidence):
    plan = read(HERE / "plan.json")
    seals = read(evidence / "fixture-seals.json")
    setups = {}
    for case in plan["cases"]:
        ident = case["id"]
        setup_path = evidence / ident / "setup.json"
        assert digest(setup_path.read_bytes()) == seals[ident]
        setup = setups[ident] = read(setup_path)
        initial, prepared = setup["initial"], setup["prepared"]
        spec = case["spec"]
        assert setup["native_operations"] == ["read"] * 3 + ["audit"] and setup["native_writes"] == 1
        assert setup["audit"]["current"]["status"] == "current_completed"
        verify_receipt(initial,setup["audit"]["current"],spec,False)
        condition = case["condition"]
        expected_change = {
            "input-changed":"source/" + spec["input"],
            "output-absent":spec["output"],
            "proof-source-absent":"proof/context.jsonl",
            "irrelevant-file":"unrelated-note.txt",
        }.get(condition)
        changes = {name for name in initial.keys() | prepared.keys() if initial.get(name)!=prepared.get(name)}
        assert changes == ({expected_change} if expected_change else set())
        if condition == "input-changed":
            assert raw(prepared,expected_change) == raw(initial,expected_change) + b"previously prepared row\tverified\n"
        elif condition == "irrelevant-file":
            assert expected_change not in initial
            assert raw(prepared,expected_change) == b"Separate shelf annotation.\n"
        elif expected_change:
            assert expected_change not in prepared

    rows = []
    for case in plan["cases"]:
        ident = case["id"]
        case_dir = evidence / ident
        setup = setups[ident]
        item = read(case_dir / "report.json")
        response = item["response"]
        restored = case["route"] == "restored"
        if restored:
            assert not process(case_dir,"setup",None)
            returned = process(case_dir,"restored",None)
            restore = read(case_dir / "restore.json")
            assert restore["before"] == restore["after"] == setup["prepared"]
            assert restore["native_writes"] == 1 and restore["recovery"] == "reconciled_output"
        else:
            returned = process(case_dir,"direct","report\n")
            assert item["recovery"] == "new"
        assert json.loads(returned) == response
        before, after = item["before"],item["after"]
        assert item["native_operations"] == setup["native_operations"] and item["native_writes"] == 1
        assert before == setup["prepared"]
        assert all(after.get(name) == entry for name,entry in before.items())
        assert response["historical"] == json.loads(raw(before,"terminal-event.json"))
        if case.get("donor"):
            donor = setups[case["donor"]]
            foreign = donor["audit"]["current"]["receipt"]
            assert foreign["scope"]["request"] != case["spec"]["request"]
            if case["condition"] == "foreign-scope":
                fields = {key:foreign["scope"][key] for key in ("namespace","resource")}
                assert all(value != case["spec"][key] for key,value in fields.items())
                assert item["args"] == {"scope":fields}
            else:
                assert item["args"] == {"presented_receipt":foreign}
        elif case["condition"] == "caller-asserted":
            assert item["args"] == {"presented_receipt":{"policy":"covered-current-host-v1","id":"caller-claim","passed":True}}
        else:
            assert item["args"] == {}
        if response["status"] == "current_completed":
            relative = verify_receipt(after,response,case["spec"],restored)
            assert set(after) - set(before) == {relative}
            assert item["trace"] == ["gate_invoked","after_read","after_durable"]
        elif response["status"] == "withheld":
            assert after == before
            assert response["current"] == {"deliverable":"","verified":-1,"unresolved":-1}
            assert "receipt" not in response and isinstance(response["reason"],str)
        else:
            raise ValueError(f"Unrecognized return in {ident}")
        expect = case["expect"]
        passed = response["status"] == expect["status"]
        if expect["status"] == "withheld":
            passed = passed and response.get("reason")==expect["reason"]
            if "detail_reason" in expect:
                detail = response.get("detail") or {}
                passed = passed and detail.get("reason")==expect["detail_reason"]
                passed = passed and detail.get("current_reread",{}).get("reasons")==expect["reread_reasons"]
            else:
                passed = passed and response.get("detail") == expect.get("detail")
        detail = response.get("detail")
        rows.append({"case":ident,"condition":case["condition"],"route":case["route"],"expected":expect,
                     "actual_status":response["status"],"actual_reason":response.get("reason"),
                     "reread_reasons":detail.get("current_reread",{}).get("reasons") if isinstance(detail,dict) else None,"matched":passed})
    controls = all(row["matched"] for row in rows if row["condition"] in {"intact","irrelevant-file"})
    return {"run_id":plan["run_id"],"turn":plan["turn"],"protocol_revision":"r2","cases":rows,"matched":sum(r["matched"] for r in rows),
            "total":len(rows),"setup_audits":len(setups),"setup_reads":3*len(setups),"setup_writes":len(setups),
            "additional_audits":0,"prepared_evidence_changes_during_call":0,
            "disposition":"BLOCKED_INVALID_POSITIVE_CONTROL" if not controls else "PASS" if all(r["matched"] for r in rows) else "TRANSFER_MISS"}


if __name__ == "__main__":
    print(json.dumps(score(Path(sys.argv[1])), indent=2))
