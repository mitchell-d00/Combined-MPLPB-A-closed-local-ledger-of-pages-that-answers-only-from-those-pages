# Al Note 0044 — Temporary GitLab custody and recovery

Last reviewed: 2026-11-30.

Mitchell authorized Betty to run a temporary private GitLab lab for the
editorial-footnote sprint. Betty can set up storage, verify backups and
restore work herself. The lab gives a replacement workspace a place to
recover from if the original session is interrupted. This is a custody
method other experiments can use when their protocol permits it.
[Mitchell’s direction on PR #167][authorization]

## Set up the blind and the backup

1. **Separate runner and evaluator access.** Store the sealed runner
   packet and runtime pins where the runner can read them. Store the
   sealed answer key and rubric where only the evaluator context can
   read them. Use separate private projects or another access boundary
   if one project would expose both to the same runner identity. Keep
   the arm mapping outside scoring until scores are sealed when the
   protocol calls for a blind. Betty can operate the lab without a
   separate Outside custodian. Record who prepared, ran and scored the
   test and what each context could see. Evaluator independence requires
   its own evidence.
2. **Seal and read back.** Record the SHA-256 for each archive, the
   frozen source and runtime pins, the private GitLab reference and the
   UTC commitment time. Fetch the stored bytes using the intended
   access and compare the hashes before opening fresh material. Check
   that runner access cannot fetch the evaluator key. Use the
   experiment’s own freeze and release order.
3. **Save every first return.** Persist each completed case as it
   arrives, including withholds and execution failures. Verify its
   off-workspace copy and record the case and runtime identity, hash
   and checkpoint. Checkpoint public code, the run stage and the
   resume command in the PR. Keep private artifact references in
   custody and link only the public verification status from the
   Betty Note.

## Recover after interruption

Start from the last verified PR checkpoint. In a new workspace,
retrieve the pinned runtime, packet and existing output archives from
their recorded revisions and check their hashes. Reconcile the receipts
with the case list before issuing another run. Retain existing first
returns and continue with the next confirmed unrun case if the protocol
allows it. Record any in-flight case with an indeterminate outcome and
resolve it from saved evidence before retrying. If a required archive
or its access has gone missing, record the exact recovery gap and keep
the original result intact.

Keep the temporary lab available until the required artifacts have
passed readback at their retained destination. Record who can retrieve
them and when the temporary copy can be retired.

## Evidence and status

Al reviewed the custody direction and the published scope checkpoint
at `33b00620568f96fbd1a4a83f47d8e617d390d4fc`. At that checkpoint,
`publisher_revision_mismatch` stopped both arms before native fresh
execution. The report's recovery command uses local custody. GitLab
readback and fresh-workspace recovery are unverified in this note.
The method preserves the original results and their custody.
[Scope checkpoint and recovery command][checkpoint]

[authorization]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/167#issuecomment-7285510662
[checkpoint]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/33b00620568f96fbd1a4a83f47d8e617d390d4fc/evaluation/archival-inspection/editorial-footnote-scope-01/BETTY_NOTE.md
