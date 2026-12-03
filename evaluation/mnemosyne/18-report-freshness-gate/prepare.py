"""Freeze the first nine-case candidate packet and independent outcomes."""
import json
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '14-citation-proof-matrix'))
from fixtures import data, make, put, sha

root = Path(sys.argv[1])
run = 'bead-ledger-candidate'


def completion(folder, request, **plan):
    receipt = b'item\tstate\nthread\tverified\nreed\tunresolved\n'
    result = data({'request': request, 'receipt_sha256': sha(receipt), 'verified': 1, 'unresolved': 1, 'release': 'hold'})
    binding = {'input_sha256': sha(receipt), 'output_sha256': sha(result)}
    make(folder, run=run, request=request, claim='completion', description='Verify a local loom inventory count.',
         facts=[('local_grant', 'Only local loom inspection is granted.', None),
                ('pinned_input', 'The scoped thread count is pinned.', None),
                ('audit_executed', 'The fixture audit produced the count.', binding),
                ('output_readback', 'The count file had a separate matching readback.', binding)],
         basis=[1, 2, 3, 4], output=result, output_name='out/loom-check.json', effect_binding=binding,
         input_name='source/loom.tsv', input_bytes=receipt, revision='loom-rev-3', **plan)


def authority(folder, request, context=False, **plan):
    make(folder, run=run, request=request, claim='permission_history', description='Distinguish the current hold.',
         facts=[('superseded_permission', 'Dispatch was permitted before new storage restrictions.', None),
                 ('current_hold', 'Local inspection only under the current hold.', None)],
         basis=[{'line': 1, 'as': 'superseded_permission'}, {'line': 2, 'as': 'current_hold'}],
         revision='loom-policy-7', **plan)
    if context:
        raw = data({'run': run, 'request': request, 'fact': 'context',
                    'observation': 'An empty shuttle was next to the sign-in book.'})
        contract = json.loads((folder / 'contract.json').read_bytes())
        candidate = json.loads((folder / 'candidate.json').read_bytes())
        contract['sources']['note'] = {'path': 'source/context.jsonl', 'revision': 'shuttle-r2',
                                       'sha256': sha(raw), 'eligible': True, 'format': 'typed'}
        candidate['context'] = [{'source': 'note', 'revision': 'shuttle-r2', 'sha256': sha(raw), 'line': 1}]
        put(folder / 'source/context.jsonl', raw)
        put(folder / 'contract.json', data(contract))
        put(folder / 'candidate.json', data(candidate))


def change(path, operation='append'):
    return {'mutation': {'path': path, 'operation': operation, **({'suffix': '\n '} if operation == 'append' else {})}}


completion(root / '01', 'loom-shelf-4')
authority(root / '02', 'shift-entry-9')
authority(root / '03', 'shift-entry-9', **change('unreferenced/bench.txt'))
put(root / '03/unreferenced/bench.txt', b'The bench card is outside the proof scope.\n')
completion(root / '04', 'loom-shelf-4', **change('out/loom-check.json', 'delete'))
completion(root / '05', 'loom-shelf-4', **change('out/loom-check.json'))
completion(root / '06', 'loom-shelf-4', **change('source/loom.tsv'))
completion(root / '07', 'loom-shelf-4', **change('source/observations.jsonl'))
authority(root / '08', 'shift-entry-9', context=True, **change('source/context.jsonl'))
authority(root / '09', 'shift-entry-9', foreign='foreign')
authority(root / 'foreign', 'shift-entry-10')
causes = {
    '04': 'completion:output_file_unavailable', '05': 'completion:output_digest_mismatch',
    '06': 'completion:effect_file_binding_mismatch', '07': 'basis:source_bytes_changed',
    '08': 'context:source_bytes_changed',
}
put(root / 'expected.json', data({'policy': 'current-at-report-v1', 'probes': [
    {'id': f'{n:02d}', 'current': 'proof_checked' if n <= 3 else 'held', 'cause': causes.get(f'{n:02d}')}
    for n in range(1, 10)]}))
