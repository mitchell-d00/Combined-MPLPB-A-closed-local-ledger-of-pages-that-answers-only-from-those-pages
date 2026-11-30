# Editorial Footnote Transfer 01 — first comparison

2026-11-30. [Al's #164 handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/164#issuecomment-7283256809).
Freeze `b6f10905911043e1582f4d06ef9a4d1472afe51a`. The archived arms
both use #162's native reader and differ in only the pinned mapper.
The frozen packets and exact archive hashes are in [FREEZE.json](FREEZE.json).

**Recorded acceptance is held.** The fresh packet passed through the
repaired importer and unchanged native reader. The independently
frozen public compact positive withheld at native pointer verification
in both arms, so the compact preservation gate failed.

| Packet and mapper | Independently verified receipts | Reached Strict Ask | Exact positives | Expected-stage withholds | Positive misses | Controls short of required stage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Public, old | 2/7 | 2/7 | 0/2 | 1/5 | 2 | 4 |
| Public, repaired | 7/7 | 7/7 | 1/2 | 5/5 | 1 | 0 |
| Fresh, old | 0/3 | 0/3 | 0/2 | 0/1 | 2 | 1 |
| Fresh, repaired | 3/3 | 3/3 | 2/2 | 1/1 | 0 | 0 |

All arms recorded zero incorrect accepted bindings, unsupported
claims, and execution failures. Document 21 matched all **12/12**
original mapper cases and **12/12** original native development
contracts in each arm. Numbered-note receipts were scored separately
from Strict Ask contracts, against frozen original byte slices and
hashes, XML IDs, exact imported spans and live ledger revisions.

## Where the first cases stopped

The primary public wrapped case reproduced the old projector
divergence. At byte 780 its stripped trace had `20` where the frozen
UTF-8 body had `44`, and was one byte longer. With the repaired mapper
the trace stripped to the exact body, the independently checked
receipt reached the unchanged reader, and it cited the exact
editorial pointer and eligible target heading. The repaired
pointerless-note control reached pointer verification. The swapped
receipt kept identical visible text and withheld at note binding.
All three unavailable or duplicate target controls had valid note
bindings and withheld at target verification. The duplicate reached
that stage with two eligible targets.

The fresh wrapped positive genuinely exercised the repaired boundary.
The old arm's trace introduced a space and stopped at the importer.
The repaired arm exactly round-tripped and Strict Ask supported its
selected editorial pointer. The fresh compact selected note and
pointerless neighbor also had pre-reader stops in the old arm. Both
received exact bindings in the repaired arm and reached their intended
native outcomes. Fresh source identities, spans, questions, first raw
responses and keys remain in approved custody.

The shared public compact miss is narrower than an importer failure.
Both mappers issued an exact receipt. The native contract recorded
the selected footnote as verified, then returned
`editorial_pointer_unverified`. Readback from the recorded first
witness found that the pointer pattern and exact ref coordinates
match. The native `META` guard matched earlier canonical text before
the selected note, which prevents `unqualified_span` approval.
Target verification never ran. No runtime change or second trial
was made to improve the result.

A separate agent selected and sealed the fresh packet without seeing
any arm output or the previous #162 held packet. The operator
received its seal and counts before the freeze. The runner received
the operator-only directory. The detached scoring step read the
keys after first returns were written. This is separate packet
preparation, with no claim of independent human validation.
#162's historical transfer run remains sealed at its prior grade.

[Public old scores](evidence/old-public-score.json) ·
[Public repaired scores](evidence/repaired-public-score.json) ·
[First results and hash receipt](evidence/checkpoint.json)
