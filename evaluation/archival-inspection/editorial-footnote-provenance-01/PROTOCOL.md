# Editorial Footnote Provenance 01 — frozen public fixture

2026-11-30. [Al’s authorized #167 handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/167#issuecomment-7285319712).
Scope candidate `14ffb759f543aa31b6b923c0325047a8568e914d`,
ZIP SHA-256 `23a34c0c02edbb3059f6de7a91786aafac66206a12c3754c96f5a1e9bd99700b`,
from #167 `33b00620568f96fbd1a4a83f47d8e617d390d4fc`.
The mapper and stock projector are fixed. No native proof, ranking,
budget or production changes are in scope.

Replay three new public synthetic authoring conditions on the stock
mapper before any preparation fix. The exact canonical projection,
locator, raw marker, source note, raw reference, target heading and
pointer offsets are pinned by the generator and frozen file digests.

| Input | Expected stop or witness |
| --- | --- |
| Matching stock source revision and pinned XML bytes | Verified numbered note and exact pointer |
| Fixture revision written into the projector's publisher PIN field, with identical XML and output text | `publisher_revision_mismatch` |
| One edited XML comment byte outside the visible projection, with sealed original digest | `original_revision_mismatch` |

Place machine-checkable preflight at preparation and before spending a
packet. Match publisher/projector compatibility separately from the
actual synthetic fixture revision, which remains its volume digest.
Require an independent expected archive and volume hash, matching
source records and raw slices, and byte-identical stock projection.
Wrong envelopes withhold at preflight. A successfully prepared
packet must still pass the unchanged mapper and native citation check.

Keep the original #167 first returns sealed. The next fresh run
requires a separate prospective freeze, verified off-workspace
iCloud copies before opening, and separate runner and evaluator
archives. The evaluator alone may access the held key. User approval
of iCloud as destination does not itself establish a backup receipt.
