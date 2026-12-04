# Asclepius Mnemosyne 9R r2

Run `asclepius-mnemosyne-01`, turn 9R, protocol r2. Note 0078 is pinned at
`fd007b7f04b4be9e2bacdf3b2944f1d486a129d1`. The adapter is the unchanged
#233 `host.py` at `362476e7a3c33ccc924ce3b7c89366f1984e0fb3`.

Eight synthetic fixtures form four pairs. Pairs 1 and 2 report immediately
in the process that prepared their state. Pairs 3 and 4 reopen a completed
fixture in a fresh process, then report. The absent proof source is the
referenced context record. Pair 4 supplies the genuine setup observation
receipt from pair 1's intact case through the adapter's receipt argument.
The scorer independently verifies the donor receipt against its own file,
proof and request, and checks that it differs from the target request.

Prepare all eight simulated evidence states and save their byte manifests
before granting any report call. The reporting worker verifies its sealed
state before restore and again before reporting, and saves it after return.
The only permitted prepared-state difference is one append-only observation
on a completion. Existing receipts and native journals must retain their
bytes. Parent sends no signals or messages during report invocation. No
mid-call state edits, interruption tests, or external targets are used.

Freeze the contrast and exact oracle in plan.json. The initial audit is
setup only and is counted once per fixture, including its internal observation.
There are 24 setup reads, eight setup audits/output writes, eight report
calls, four completed clean restores, and at most four pre-call contrast
operations. Reporting and restore perform zero audits. Budget is 20 seconds
per child, 160 seconds aggregate wall time, 64 MiB allocated for all fixtures,
and 64 MiB for the retained evidence; inventories read at most 4 MiB per scan.
A bad seal, invalid control, unplanned return or timeout stops as a blocker.
All first streams remain on disk. A second attempt cannot reuse these paths.

Use only a verified extracted copy of the committed candidate. Source and
state sealing are distinct: source is committed before extraction; exact
prepared fixture manifests are saved before any report. The scorer imports
the two pinned encoders for their respective domains and derives the verdict
from saved evidence. r2 measures fixed-state consistency and binding on this
entry point and clean restore. It leaves concurrent change and crash behavior
unmeasured.
