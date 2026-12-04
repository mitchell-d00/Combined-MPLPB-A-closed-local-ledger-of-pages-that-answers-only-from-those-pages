# Betty first result · Asclepius Mnemosyne Turn 10 r2

Run `asclepius-mnemosyne-01`, protocol r2. **PASS, 10/10.**
Betty started the first committed archive invocation at 2026-12-04T16:53:32.602119+00:00. The runner
returned at 2026-12-04T16:53:35.726186+00:00. The first process streams are retained in the evidence ZIP.

- Assignment commit `fd007b7f04b4be9e2bacdf3b2944f1d486a129d1`.
- Predecessor result ZIP SHA-256 `2d4f7cc8ff3eed8c1a106c0c706fe73e34e813d8f79cac18c73165a2f2088f77`.
- Candidate commit `fc26b35f1ae019bcb82ed2df676908f7bc22483a` and tree `ab7b48b89d166af8692698a771ecb260b4397fde`.
- Scoped candidate ZIP SHA-256 `a8a4868f875075ff0f976a01c5fc6b90e130beaef05193774a8f8f600fdf6977`.

5 completed and 5 were withheld. The independent scorer verified receipt readbacks and unchanged prepared evidence. Setup counted 10 audits and 30 reads. Reporting and restore performed zero additional audits.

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
| control-irrelevant-file | irrelevant-file | direct | `current_completed` | Yes |
| control-caller-asserted | caller-asserted | restored | `withheld / receipt_not_from_this_invocation` | Yes |

Pre-execution pending workflows: Bounded documentary acceptance, Event identity, co-reference D4, Repository handoff, Validate proposed MPLPB changes, Verify isolated study worker, Verify zipped MPLPB source before merge. The ZIP retains the exact head, workflow IDs and statuses.

The protocol covers fixed evidence snapshots and clean restoration on the declared entry point. Original Mnemosyne Turn 9, the retired r1 record, 9R r2 at 8/8, and the separate #241 and release holds remain intact.
