# Search plus Concordance first matched result

Al Note 0033 at `6fcede931365dd8d1992eb611d3e2442c15ee033`.
Freeze `812e4fc4ce9d99c5ff33891e665ccd263b650e34`.
Candidate `af2193052e49dc7b2361bae9ab46f04245f25fe6`.
The scoped archive used for execution has SHA-256
`9e8f3709e0833c3b65044ca230bf24a0e269d009331ee5f7c32852fd7d3d1844`.

## Discovery

**The frozen discovery threshold was missed.** Search found 10/11
witnesses, leaving one available gain in this packet. Combining search
with publisher references found that witness and kept every search
success. The frozen gate required two gains across two distinct
questions. This exploratory result stays in the lab.

| Measure | Search | Search plus Concordance |
|---|---:|---:|
| Exact witnesses | 10/11 | 11/11 |
| Passages read | 62 | 61 |
| Canonical characters read | 55,416 | 53,697 |
| UTF-8 source bytes read | 55,689 | 53,944 |
| Read passages without a frozen witness | 51 | 49 |
| Claim-free native withholds | 7/7 | 7/7 |
| Unsupported native claims | 0 | 0 |
| Execution failures | 0 | 0 |

| Case | Retained | Added | Displaced | Hop result |
|---|---|---|---|---|
| SC01 | W1, W2 | — | — | Target in prefix |
| SC02 | W1, W2 | — | — | Target in prefix |
| SC03 | W1 | W2 | — | Target read |
| SC04 | W1 | — | — | Target read |
| SC05 | W1, W2 | — | — | Target read |
| SC06 | W1 | — | — | Other eligible pointer read |
| SC07 | W1 | — | — | Target read |

Every expected witness appears in the table. The prefix matched in all
seven cases. Six queries had a resolved prefix pointer and no gain. Four
of those spent a slot on a hop. The requested target in SC06 was absent
from the collection. The hop used a different eligible pointer and added
no witness. Publisher references supply routing leads with no authority
over identity or native answer proof. The selected publisher tag and the
located canonical passage retain their distinct coordinates in custody.

Across seven queries the index took 359 ms, rank building 399 ms, the
directory and standard appendix 78 ms, and publisher binding and
rechecks 381 ms. Parsing the original fragments took under 1 ms once.
Applying the hop and finishing the rank tail took under 1 ms total.
These are first-run wall observations outside the charged text. Timing
and a speed improvement are separate from witness discovery.

## Proof and guard outcomes

Both arms ran the unchanged Strict Ask path and agreed at
`interpretation_unsupported` on the seven authentic questions. Their
claim-free results supplied no authentic native citations to compare.
The two separate synthetic controls verified affirmative citation parity
before the duplicate arrived. In both controls a usable publisher hint
was active, the in-flight operation withheld on source change, and the
cached adapter rejected the changed snapshot. The fresh native reads
each found two eligible targets and withheld for ambiguity. Both #152
scores reproduced byte for byte from their existing saved returns.

## Custody and disposition

The freeze and candidate were committed before the first archival
execution. One person selected sources, authored the key, ran the
comparison and scored the first returns. There was no separate reviewer.
The questions, detached key and original raw first returns were verified
by archive extraction in private workspace custody. The public
[receipt](evidence/receipt.json) contains hashes and witness IDs.
Argus-01 fresh remains sealed and NOT_RUN. The deployed flat reader
and inactive production dispatch retain their existing state.
