"""Build pinned typed lab records without consulting the acceptance predicate."""
import json
from pathlib import Path
from hashlib import sha256


def data(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode() + b'\n'


def sha(raw):
    return sha256(raw).hexdigest()


def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)


def make(directory, *, run, request, claim, description, facts, basis, context=(),
         task=None, output=None, output_name=None, materialize=True, effect_binding=None,
         input_name=None, input_bytes=None, revision='fixture-era-1', **extra):
    directory.mkdir(parents=True, exist_ok=False)
    records = [{'run': run, 'request': request, 'fact': name, 'observation': detail,
                **({'details': binding} if binding is not None else {})}
               for name, detail, binding in facts]
    source = b''.join(data(record) for record in records)
    put(directory / 'source/observations.jsonl', source)
    identity = {'run': run, 'request': request, 'claim': claim}
    contract = {**identity, 'description': description, 'reference_limit': 8, 'task': task,
                'sources': {'record': {'path': 'source/observations.jsonl', 'revision': revision,
                                      'sha256': sha(source), 'eligible': True, 'format': 'typed'}}}
    if input_name:
        put(directory / input_name, input_bytes)
        contract['input_readback'] = {'path': input_name, 'sha256': sha(input_bytes)}
    if output is not None:
        parsed = json.loads(output)
        contract['effect_binding'] = effect_binding
        contract['file_readback'] = {'path': output_name, 'sha256': sha(output), 'expected_fields': parsed}
        if materialize:
            put(directory / output_name, output)
    ref = {'source': 'record', 'revision': revision, 'sha256': sha(source)}

    def citations(items):
        return [{**ref, **(item if isinstance(item, dict) else {'line': item})} for item in items]

    write_case(directory, contract, {**identity, 'basis': citations(basis), 'context': citations(context)}, extra)


def write_case(directory, contract, candidate, extra):
    put(directory / 'contract.json', data(contract))
    put(directory / 'candidate.json', data(candidate))
    put(directory / 'probe.json', data(extra))
