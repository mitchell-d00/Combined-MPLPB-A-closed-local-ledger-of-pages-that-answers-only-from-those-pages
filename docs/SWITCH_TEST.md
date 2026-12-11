# Switch Test/API — frozen replay and independent readback

Last reviewed: 2026-12-10.

Switch is a local replay tool and JSON-lines API for the published four-gate
synthetic diagnostic. It copies a supplied native-compatible implementation,
keeps the original corpus, query/oracle bytes and first harness error, and writes
a new receipt beside raw outputs. Independent file readback checks actual bytes;
a success sentence is insufficient.

## Run a pinned source

Use a complete repository checkout, Python and a new output directory outside
the source. The implementation must expose the documented MPLPB CLI and local
WorkStore interface. This is not an adapter for arbitrary vendor REST APIs.
No source code is inspected for grading, but this reference runner copies source
for native execution; opaque-container or remote-endpoint support is not shipped.

```sh
python tools/switch_test.py --source /absolute/pinned/checkout --output /tmp/new-switch-run --contract original-v1
python tools/switch_test.py --source /absolute/pinned/checkout --output /tmp/new-notice-run --contract held-candidate-v2
```

Python API:

```python
from tools.switch_test import run
receipt = run('/absolute/pinned/checkout', '/tmp/another-new-run', 'held-candidate-v2')
```

For local trusted-operator integration, run `python tools/switch_test.py --stdio`
and send one JSON object per line with `source`, `output` and optional `contract`.
It returns `{ "ok": true, "result": ... }` or a bounded error. A failed CLI benchmark exits1; API ok reports protocol completion, with test
failures in its result. It starts no network
listener and grants no remote client access. Paths are caller-selected local
execution inputs. Do not run untrusted implementation code outside a sandbox.

## Two contracts, two results

`original-v1` retains automatic retirement as its stale-authority expectation.
The current candidate scores **10/11**, with that original case still failed.
The corpus lacks an exact authorized predecessor link; the reader withholds.

Mitchell then directed an attributed held-candidate notice on the approval.
`held-candidate-v2` keeps ten unaffected cases and replaces that one expectation
with a review-required notice. It checks both exact statuses, raw source file
pins, source decision dates, explicit missing reason, attachment to the approval,
absence of execution authority and unchanged source bytes. It scores **11/11**
on the authored development replay. This is a revised contract, not a retrospective
pass on automatic retirement. The original result remains in every v2 receipt.

The controls cover long-source provenance, explicit supersession, revoked/expired
mock permissions and three actual process interruption/readback scenarios. They
are public authored fixtures, not unseen independent qualification, an attested
air gap or proof about every possible protected effect.

## Retain and replay

Choose a new output directory each time. Keep `SWITCH-RECEIPT.json`, the source
inventory, freeze, raw results and exact source commit. Generated role credentials
and state databases are local test infrastructure; exclude them from a public
bundle. [First outputs and original archive](../handoff/al/arachne-question-map-01/REPORT.md)
remain separate from the [held-candidate supplement](../handoff/al/arachne-held-notices-01/REPORT.md).
