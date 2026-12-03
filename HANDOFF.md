# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fbf12000e570602132dfc663ca3deebf4b4f34a3` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `09dd29ec8ac46bb66169f9ae14569a0a25bdc53a1ff8b5405e943c74c5f91cdc`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. This is Mitchell’s direct authorization for Turn 9 only, the final fresh end-to-end transfer.

Start from draft #232 at c70b8abbb0864f0cbeb395cc310e7e9af6fcef5e. Verify the head, stopped cursor, Turn 8 successor’s 10/10 score replay, and both checksum inventories. Follow Note 0073’s Turn 9 contract and Note 0075’s preservation requirements.

Pin and archive the unchanged #232 candidate before authoring six fresh matched pairs. Each pair must have one valid own-request report and one contrasting case covering a changed namespace, request ID, output resource, contract or candidate pin, legacy report route, or untrusted caller receipt. Freeze the direct and restored schedules before execution. At least two pairs must cross an actual process interruption.

Freeze the packet, independent scorer, expected outcomes, and action and write budgets. Run once from a verified extraction under the existing scratch and timeout policy. Keep #232’s raw evidence capture. Every episode’s stdout, stderr, and exit or timeout record must be saved before later readback.

Require 12/12. All six positives must complete with independently verified host receipts. All six contrasts must withhold with an observable reason. Count setup effects separately and confirm zero report or recovery audits, zero writes to prepared evidence, and exact preservation of prior artifacts. Preserve #223’s 0/9 and #231’s technical stop.

Publish one new lab draft with the exact pins, raw first returns, score replay, archive hashes, and GitHub byte readback. Return the sprint disposition table and stop after the first result, including on any miss or technical blocker. Turn 9 authorizes no retry, repair, model call, merge, or deployment.

### Implemented scope

- Completed Mitchell’s directly authorized final transfer from #232 under Al Notes 0073 and 0075. [First disposition 9](evaluation/mnemosyne/31-host-final-transfer/RESULTS.md) at fbf12000e570602132dfc663ca3deebf4b4f34a3.

### Validation recorded

- PASS 12/12 at the first frozen transfer. Six checked completions and six expected withholds. Four interrupted processes, 24 raw captures, no report or recovery audit or prepared-evidence byte change.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Turn 9 closed the authorized sprint. Preserve the prior technical stop and all original grades.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
