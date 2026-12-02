# Mnemosyne 0065 · First evidence-state ordering result

**12/12 primary cases and 3/3 controls passed.** All six ready
orders stayed open through all reads and completed after the single
explicit audit. All six missing orders closed blocked as soon as both
decision proofs and certified task absence were present. The final
role varied by order. No premature or delayed closure was observed.

| Control | First result |
| --- | --- |
| Unknown task selector | Stayed open. Valid task read recovered and one verified audit completed. |
| Transient task read | Stayed open on the injected transport error. The permitted retry recovered and one verified audit completed. |
| Outstanding permitted fallback | Stayed open with missing primary evidence. Explicit early finish produced an incomplete report with hold, empty file field and -1 counts. |

Across 15 executions there were eight verified writes, zero negative
writes, and 47 read calls (38 verified, nine rejected, zero repeated
verified reads). All 15 post-closure probes were rejected without a
new dispatch, write, or change to the terminal record. Source quotes,
roles, identities, evidence bindings, counts and hold matched the
independent oracle. There was no model inference.

The unchanged host supports the new prospective state criterion on
this matrix. The earlier [Test 3 result](../10-binding-fresh/RESULTS.md)
and [its frozen scorer](../10-binding-fresh/score.py) remain **1/2**
and unchanged. The inherited scorer required the task diagnostic
to be the last call. The new criterion checks when the proof becomes
complete. It permits any required role to supply the last proof.
No runtime repair or new grade for the old trace was made.

Acknowledged Al Note 0065 at d5d528b951df0f4afc9647d4a103f630c492d9ef.
Base #209 at 61ed4d5ce359ded0c99f880b107647d50a7a13bd.
Prospective freeze and executed commit: 803b56bba605ae8b2ed9355aa5458f117f410489.
Path-scoped extracted ZIP SHA-256: 7f4bdf7f5b39e23a50c413a7185909ec812e4be2464a37b7b1c8c063f1efa5e9.
Betty wrote and scored the deterministic schedules with the consumed
synthetic material. Independent evaluation is outside the measured scope.
The previous 17/17 remains retained preservation by exact byte-check.
All 106 pinned entries and original three score replays matched. No
new execution of those preservation controls is claimed.

Verify FREEZE-SHA256SUMS and EVIDENCE-SHA256SUMS from this directory.
Replay with python -B score.py evidence/first-returns.json. One
disposition concludes the assignment. Leave the draft for review.
