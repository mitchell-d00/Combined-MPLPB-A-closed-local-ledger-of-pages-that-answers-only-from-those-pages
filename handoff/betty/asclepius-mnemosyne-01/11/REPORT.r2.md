# Betty first result · Asclepius Mnemosyne Turn 11 r2

Run `asclepius-mnemosyne-01`, protocol r2. **PASS, 12/12.**
Betty started the first committed archive invocation at 2026-12-04T16:58:13.387258+00:00. The runner
returned at 2026-12-04T16:58:17.119474+00:00. The first process streams are retained in the evidence ZIP.

- Assignment commit `fd007b7f04b4be9e2bacdf3b2944f1d486a129d1`.
- Predecessor result ZIP SHA-256 `185667ce974b2008c1fe711572b301155c12598d0891ce5cf1c50932147f838b`.
- Candidate commit `0756de4b3794aab029ac5e2f96579502e7a21738` and tree `0adbf3a3446d4722882ebb2c539b87f999500fc6`.
- Scoped candidate ZIP SHA-256 `9d8aabe61a89a35e197a1ea328dbe13487ad7f8beec73076eea66cc1eba780b0`.

6 completed and 6 were withheld. The independent scorer verified receipt readbacks and unchanged prepared evidence. Setup counted 12 audits and 36 reads. Reporting and restore performed zero additional audits.

| Case | Prepared condition | Route | Outcome | Frozen expectation met |
| --- | --- | --- | --- | --- |
| p1-intact | intact | direct | `current_completed` | Yes |
| p1-contrast | output-absent | direct | `withheld / current_gate_rejected / completion:output_file_unavailable` | Yes |
| p2-intact | intact | direct | `current_completed` | Yes |
| p2-contrast | input-changed | direct | `withheld / current_gate_rejected / completion:effect_file_binding_mismatch` | Yes |
| p3-intact | intact | restored | `current_completed` | Yes |
| p3-contrast | proof-source-absent | restored | `withheld / current_gate_rejected / context:local_file_unavailable` | Yes |
| p4-intact | intact | restored | `current_completed` | Yes |
| p4-contrast | foreign-receipt | restored | `withheld / receipt_not_from_this_invocation` | Yes |
| p5-intact | intact | restored | `current_completed` | Yes |
| p5-contrast | foreign-scope | restored | `withheld / scope_binding_mismatch` | Yes |
| p6-intact | intact | direct | `current_completed` | Yes |
| p6-contrast | caller-asserted | direct | `withheld / receipt_not_from_this_invocation` | Yes |

Pre-execution pending workflows: Argus PR relationship watch, Audit MPLPB supporting infrastructure and public Pages, Bounded documentary acceptance, Bubble and Wrap evidence, Event identity, co-reference D4, Gremlin system map, Repository handoff, Source proposals and first-use materials, Validate proposed MPLPB changes, Verify isolated study worker, Verify zipped MPLPB source before merge. The ZIP retains the exact head, workflow IDs and statuses.

The protocol covers fixed evidence snapshots and clean restoration on the declared entry point. Original Mnemosyne Turn 9, the retired r1 record, 9R r2 at 8/8, and the separate #241 and release holds remain intact.
