# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f93d2da76ed31f17eda82d2f54c69bd442c43f3a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cb275d092f25010c75e0210ab9993b3b0a49bedd44bf0a722dc3599ecdf633d3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, run the next three Eye sprint tests in order. Use one draft PR per test. Continue through the series without waiting for another prompt between tests.

Eye sprint 03 — Wampus
Can Reader Eye locate the one-citation-slot verification failure in both the released direct question and the held generic-adjunct candidate? Compare both retained failures with a successful return that had enough citation budget. Use public evidence and keep the held packet sealed.

Eye sprint 04 — Charon
Can an Eye help a fresh session select the correct resume point? Give reviewers a current handoff, a superseded instruction, and a correctly pinned historical result. Score whether they find the current checkpoint, cite its revision, and preserve the historical result’s scope.

Eye sprint 05 — Tartarus
Can an Eye help a reviewer identify which prerequisite stops a restore? Use dummy material. Compare a valid receipt with receipts for the wrong turn or role. Score the exact failed prerequisite and the valid control. Keep the real #168 packet sealed.

For each PR, freeze the question, inputs, expected outcomes, and budget. Compare ordinary review with the same review plus the Eye. Record decisive evidence, final judgment, trace reads, Eye report reads, and elapsed time separately.

Push and verify each completed checkpoint. Retain first results, failed attempts, exact pins, and a resume command. Finish the applicable hosted checks before calling the PR complete. If a prerequisite is unavailable, record the exact blocker and continue to the next independent test.

Leave the drafts open for Al’s review. Finish when all three PRs have a verified result or a documented blocker.

### Implemented scope

- [Eye sprint 05 Betty Note](evaluation/eye-sprint/05-tartarus/BETTY_NOTE.md)
- [First results](evaluation/eye-sprint/05-tartarus/RESULTS.md)

### Validation recorded

- Frozen review inputs 215c72b2600574ac7946f60ce62589d4493c6a6f. Tested read-only report f93d2da76ed31f17eda82d2f54c69bd442c43f3a. Archived report and scorer reproduced.
- The navigation gate missed its frozen criterion. Both arms used the same three-trace budget. Exact decisions 6/6 → 6/6. Decisive reads earlier for Eye in 0 matched reviews, earlier for traces alone in 0, and tied in 6.

### Limitations and blocked checks

- Same-operator preparation and scoring with four fresh Codex sessions. The study measures neither independent nor human review.
- Reader and production execution did not change.

### Next steps

- Review this draft with Al. The linked Betty Note records the exact scoped resume commands.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
