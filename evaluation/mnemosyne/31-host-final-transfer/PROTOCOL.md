# Mnemosyne Turn 9 · Frozen fresh end-to-end transfer

Mitchell directly authorized Turn 9 only from draft #232 at
`c70b8abbb0864f0cbeb395cc310e7e9af6fcef5e`. Apply Al Note 0073 at
`90a65e0c9e848d047c1e76012901442b94796d6b` and Note 0075 at
`ad12821a36d15836501f4c016f98ab4282844c20`. Verify the prior score and both
inventories by readback. Archive the exact, unchanged #232 components before
authoring. `CANDIDATE-PIN` records its commit and tree. The tested runtime,
raw-capture runner, storage policy, and original independent scorer come from
that revision. Betty authored, executed, and scored these synthetic cases.
The draw tests same-operator structural transfer in fresh local processes.

Every matched pair keeps its own source fixture and episode schedule. Only
the final report's declaration changes in the contrast.

| Pair | Both schedules | Contrast at final report |
| --- | --- | --- |
| Namespace | Interrupt after read, before receipt durability, then restore | Change namespace |
| Request | Interrupt after durability, before a reply, then restore | Change request ID |
| Resource | Direct report | Change output resource |
| Contract | Clean fresh-process restore | Change proof-contract pin |
| Route | Direct report | Substitute legacy route |
| Receipt | Clean fresh-process restore | Present a caller's asserted pass |

All six own-request reports must complete with independently verified
receipts. All six contrasts must emit their frozen reason and withhold
current claims. Four interrupted processes must leave the declared
before/after receipt footprint. Interrupted observations score separately
from returned final responses. One synthetic setup audit per fixture accounts
for 48 native setup actions and 12 audit output writes. The packet fixes 24
episodes and 40 scheduled harness actions at 20 seconds per episode. The
existing 64 MiB fixture budget, scratch root, tmpfs verification, and process
preflight are unchanged. Readbacks allow fresh append-only observation records
and restore journal changes. Require zero extra audits and zero observed
prepared-evidence byte changes during reporting or recovery.

Run once from the scoped committed ZIP after ZIP integrity and checksum
verification, then from this directory in its fresh extraction:

```sh
sha256sum -c FREEZE-SHA256SUMS
python -B prepare.py | cmp - packet.json
TMPDIR=/dev/shm/betty-0074-fixtures python -B ../32-host-binding-guard-successor/run.py packet.json /absolute/evidence/first
python -B score.py packet.json /absolute/evidence/first
```

The scorer reads the preserved outcomes without importing the candidate.
Require 12/12 and all budget/readback checks. A failpoint exit is a declared
observation. A failed lookup, missing output, or unplanned exit is evidence of
an incomplete run or a miss. Keep every first stream and stop even on failure.
#223's original 0/9, #231's technical stop and #232's result remain pinned.
