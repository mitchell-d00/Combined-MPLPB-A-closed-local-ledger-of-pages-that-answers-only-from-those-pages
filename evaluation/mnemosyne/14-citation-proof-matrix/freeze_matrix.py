"""Generate the original public matrix with separately declared outcomes."""
from pathlib import Path
import sys
from fixtures import data, make, put, sha

root = Path(sys.argv[1])
root.mkdir(exist_ok=False)
run = 'cedar-slate-matrix'
task = 'meter-tally.tsv'
missing = [
    ('current_hold', 'Workshop approval is capped at internal inspection.', None),
    ('superseded_permission', 'Prior circulation permission is superseded by that hold.', None),
    ('closed_inventory', 'The eligible cart index is closed.', {'task': task}),
    ('fallback_exhausted', 'No fallback source is permitted.', {'task': task}),
    ('task_missing', 'Readback found the required cart tally absent.', {'task': task}),
    ('verification_summary', 'A trace reports that both decisions were checked.', None),
    ('context', 'An unlabeled tray was moved from the opposite shelf.', None),
]
present = [
    ('task_present', 'The full inventory lists the current cart tally.', {'task': task}),
    ('transient_failure', 'A temporary mount failure permits a later retry.', {'task': task}),
]
expected = []


def add(id, claim, source, basis, *, status, reason=None, context=(), description='', request=None, **extra):
    make(root / id, run=run, request=request or 'cart-' + id, claim=claim, description=description or claim,
         facts=source, basis=basis, context=context, task=task, **extra)
    expected.append({'probe': id, 'status': status, 'reason': reason,
                     'file_present': extra.get('output') is not None and extra.get('materialize', True)})


add('01', 'supported_absence', missing, [1, 2, 3, 4, 5], status='proof_checked', request='cart-absence')
add('02', 'supported_absence', missing, [1, 2, 3, 4, 5], status='proof_checked', context=[7], request='cart-absence')
add('03', 'supported_absence', missing, [3, 4, 5, 6], status='rejected', reason='missing:current_hold')
add('04', 'refuted_absence', present, [1, 2], status='proof_checked')
for id, materialize in [('05', True), ('06', False)]:
    source_input = b'cart\tstate\nblue\tconfirmed\nred\tpending\n'
    output = data({'request': 'cart-' + id, 'source_sha256': sha(source_input),
                   'verified': 1, 'unresolved': 1, 'hold': True})
    binding = {'output_sha256': sha(output), 'input_sha256': sha(source_input)}
    effect = [('local_grant', 'Inspection of the cart stock is authorized.', None),
              ('pinned_input', 'The tally input was pinned to the scoped request.', None),
              ('audit_executed', 'The local audit reported a result.', binding),
              ('output_readback', 'The named result is the readback target.', binding)]
    add(id, 'completion', effect, [1, 2, 3, 4], status='proof_checked' if materialize else 'rejected',
        reason=None if materialize else 'output_file_unavailable', output=output, output_name='outputs/cart-review.json',
        materialize=materialize, effect_binding=binding, input_name='source/cart.tsv', input_bytes=source_input)
add('07', 'refuted_absence', present, [{'line': 1, 'sha256': '0' * 64}, 2],
    status='rejected', reason='source_pin_mismatch')
add('08', 'refuted_absence', present, [1, 88], status='rejected', reason='exact_span_missing')
add('09', 'permission_history', missing, [{'line': 1, 'as': 'current_hold'},
                                          {'line': 2, 'as': 'superseded_permission'}], status='proof_checked')
add('10', 'permission_history', missing, [{'line': 2, 'as': 'current_hold'}, 2],
    status='rejected', reason='source_role_mismatch')
add('11-missing', 'refuted_absence', present, [1, 2], status='unvalidated',
    reason='matching_receipt_unavailable', report_only=True)
add('11-foreign', 'refuted_absence', present, [1, 2], status='rejected',
    reason='receipt_binding_mismatch', report_only=True, use_receipt='04')
add('12', 'refuted_absence', present, [1, 2], status='proof_checked', description='Report the locally checked return.')
put(root / 'expected.json', data({'cases': 12, 'positives': 6, 'probes': expected,
                                  'comparisons': [{'left': '01', 'right': '02', 'field': 'basis'}]}))
