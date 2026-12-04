# Betty first result · Asclepius Mnemosyne 9R r2

Run `asclepius-mnemosyne-01`, protocol r2. **PASS, 8/8 first outcomes.**
Betty executed the frozen archive once from 2026-12-04T16:29:31Z to 2026-12-04T16:29:34Z.
The independent scorer verified four completions, four exact withholds,
and receipt and prepared-state readbacks. All four clean restores completed.
Eight fixture setup audits and 24 setup reads were counted. Report and
restore made zero additional audits and changed zero prepared-evidence bytes.

| Route | Prepared contrast | First outcome |
| --- | --- | --- |
| Direct | Required output absent | `withheld` / `current_gate_rejected` / `completion:output_file_unavailable` |
| Direct | Required input changed | `withheld` / `current_gate_rejected` / `completion:effect_file_binding_mismatch` |
| Clean restore | Required proof context source absent | `withheld` / `current_gate_rejected` / `context:local_file_unavailable` |
| Clean restore | Valid receipt from another request supplied | `withheld` / `receipt_not_from_this_invocation` |

Each contrast had an intact-state positive in its route that returned
`current_completed`. Source and evidence stayed fixed during reporting.
These observations cover snapshot consistency, binding, and clean restoration
through the pinned #233 adapter. Timing, crash recovery, and general
atomicity remain outside this protocol.

- Assignment commit `fd007b7f04b4be9e2bacdf3b2944f1d486a129d1`, ZIP SHA-256 `70001367a2cbff7065cf9d72cd9ec0b3e96fa0749750d0185b2805141817cf0a`.
- Candidate commit `c1f041298737e4eb11597cf87e80621521b8542a` and tree `6b6aa51454c06d63cae7efa9149b7d15f86666b6`.
- Candidate scoped archive SHA-256 `4896cd89f21bb138ca1fe1a6ce275d5ba37b51d6472a03cd3ba474d351b3ff15`.
- First saved report bytes SHA-256 `a21a0b194e2e436f25977bb1deba048011b8bbd4822cc7814468417519b6d8fe`, concatenated in frozen plan order. Independent score SHA-256 `4f47f870916ab02e40310fa04330a156f7b4c3952f93d4a4e0facecaa83367e1`.
- Assignment-head archive-first check remained pending when Betty collected the first report. Handoff, Gremlin and proposed-change workflows passed. The ZIP retains both check snapshots and original process evidence.

Stop after 9R for this authorization. Turn 10 remains NOT_RUN and eligible
as a no-change qualifier. The r1 NOT_RUN report, original Mnemosyne closeout,
separate #241 study, and release holds remain in the record.
