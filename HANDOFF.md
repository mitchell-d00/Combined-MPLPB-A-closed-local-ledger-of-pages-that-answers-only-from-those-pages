# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ec3fe1c4f5ebdab130b8869f330cc645373039a9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5dee13e78a6e33f548449ac13f08ff5a779cacc72ff6149c057c7f08fd9a9ab6`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, start Sweeps for Shamash. Read Al Notes 0055 and 0056 in PR #128 at 506de860617986896242b0086dab81d68cdb674f. Verify the current released CLI and browser revision first. Preserve Billy’s original Outside score of 7/8.

1. Run Sweeps-01 on Billy’s “From what time can visitors enter?” wording. Freeze a packet before editing. An opening-time-only record must produce a claim-free evidence withhold. A record with explicit visitor admission hours must answer with the exact cited start time and preserve conditions such as ticketed entry. Route the new wording to the existing admission verifier. Include park or gate hours, a different named place, ticketless entry, and conflicting or withdrawn evidence. Replay the existing Horae opening, admission, and fee cases. Check the CLI and browser.

2. Start Xaman Ek as the reviewed question phrase map. Read the prior SQLite synonym graph, field-alias, and whole-question work before adding a new mechanism. For each phrase record the subject, requested relation, conditions, existing verifier, and a close contrast. Cover park hours, opening presents, street numbers and addresses, tune-in times, TV seasons and release dates, appointments, rescheduling, and replanning. Record where each case stops. A house number, a channel number, and a time need different evidence. Keep a proposed new appointment distinct from a confirmed change.

3. After Sweeps-01, scope Wepwawet as a separate lab test. Give it the original question and a reviewed Xaman Ek suggestion. Have it produce an inspectable request for an existing rule, with every subject and condition accounted for. If a clause cannot be bound, show it as unresolved. Retain the original question for eligibility and let the native verifier decide support. Include the old trap where a unique phrase match leaves an extra time condition unresolved.

4. Once the traces are stable, test one Eye link in a separate matched review. Compare traces alone with one pinned link to the decisive phrase-to-proof trace. Include a supported entry, the extra-time condition, competing labels, and a proposed reschedule. Require the same correct judgments and exact citations. Count total reads and when the reviewer reaches the decisive trace.

Push Sweeps-01 as its own draft at the first measured result or exact blocker. Retain the first returns, hashes, revision pins, and verified resume command in the Betty Note. Freeze the candidate before opening fresh questions. Keep the reader, Wepwawet, and Eye results on their own records. Use the regular release checks and verify the deployed Shamash path for any qualifying product merge.

### Implemented scope

- [Sweeps-01 protocol and Betty Note](evaluation/sweeps/01-visitor-entry/BETTY_NOTE.md) freeze the visitor-entry wording repair before product changes.
- Read Al Notes 0055 and 0056 at 506de860617986896242b0086dab81d68cdb674f and retain Billy’s Outside 7/8.
- Only ordinary whole-question interpretation changes. The existing admission verifier, citation path and eligibility checks are reused.
- [Xaman Ek](evaluation/sweeps/xaman-ek/BETTY_NOTE.md) maps 16 public synthetic phrase-to-relation examples.
- [Wepwawet](evaluation/sweeps/wepwawet-01/BETTY_NOTE.md) exposes bound clauses and unresolved requirements. It operates on native traces without altering the reader.
- [Phrase Eye](evaluation/sweeps/phrase-eye-01/BETTY_NOTE.md) meters one link to a pinned trace in a scripted review.

### Validation recorded

- Verified origin/main and the successful Pages release at bd1a1f96568f5066b9d420b16461389cd59c5e7e, the published ZIP’s integrity and the live browser HTML’s digest.
- Sweeps development 3/11 released CLI to 11/11 candidate; released Chromium 2/6 to 6/6. Zero unsupported completions or execution failures on scoreable returns.
- Seven Horae-01 contracts, three CLI explanations, seven Horae-02 contracts and five Horae-02B contracts match. Initial invocation problems are staged separately from first returns.
- The pushed candidate 264326c544a9bec6bcc5bb3b2577802039617cc1 was archived and checked before first fresh. Its extracted runtime matched 3/3 held CLI outcomes. All 58 focused tests passed.
- On the pinned candidate, Xaman Ek verified park opening, admission and an exact gate opening. Wepwawet matched six lab expectations and kept the reproduced unique SQLite match with an extra time obligation lookup-only.
- The first hosted evidence head reported missing department ownership and an out-of-date Gremlin map. Added the responsible department and refreshed the generated map without reader changes.
- Phrase Eye matched all four judgments and exact citations in both arms. The inline link reduced total metered reads from 12 to 5 in the deterministic review.

### Limitations and blocked checks

- Fresh is same-operator in persistent local custody. Independent review and off-workspace custody are NOT_RUN. Xaman Ek, Wepwawet and Eye use separate lab records.
- The Eye replay is scripted; fresh human or model reviewers are NOT_RUN.

### Next steps

- Keep the research draft separate from the product release.
- If studying reviewer behavior, prepare fresh matched review sessions under the preserved protocol and report their decisions separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
