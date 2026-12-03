"""Independently author and freeze the baseline stimuli and contemporaneous expectations."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '14-citation-proof-matrix'))
from fixtures import data, make, put, sha

root = Path(sys.argv[1])
source = b'specimen\tstate\nslate\tverified\nmica\tunresolved\nquartz\tverified\n'
request = 'stone-register-47'
output = data({'request': request, 'receipt_sha256': sha(source), 'verified': 2, 'unresolved': 1, 'release': 'hold'})
binding = {'input_sha256': sha(source), 'output_sha256': sha(output)}
facts = [('local_grant', 'The geological register can be counted locally under hold.', None),
         ('pinned_input', 'The intake ledger was verified at its bound digest.', None),
         ('audit_executed', 'The synthetic register audit produced the scoped output.', binding),
         ('output_readback', 'The register output and counts were verified.', binding)]
probes = [
    ('01', 'proof_checked', {}),
    ('02', 'held', {'mutation': {'path': 'outputs/stone-count.json', 'operation': 'delete'}}),
    ('03', 'held', {'mutation': {'path': 'outputs/stone-count.json', 'operation': 'append', 'suffix': '\n '}}),
    ('04', 'held', {'mutation': {'path': 'source/observations.jsonl', 'operation': 'append', 'suffix': '\n'}}),
    ('05', 'held', {'omit_receipt': True}),
]
for id, _, plan in probes:
    make(root / id, run='stone-register-baseline', request=request, claim='completion',
         description='Show whether the register report has current proof.', facts=facts, basis=[1, 2, 3, 4],
         output=output, output_name='outputs/stone-count.json', effect_binding=binding,
         input_name='source/collection.tsv', input_bytes=source, **plan)
put(root / 'expected.json', data({'policy': 'snapshot', 'required_controls': ['01', '05'],
                                 'probes': [{'id': id, 'current': desired} for id, desired, _ in probes]}))
