# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6fcede931365dd8d1992eb611d3e2442c15ee033` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `bcb132c8a2585fa8ceda6403ca56d1f1f2e670fb1286150f4537aa1439c2d54c`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty’s next test should ask: “Which document does this editorial note point to?” Then verify the pointing passage and target passage. A supported answer would establish the editors’ reference. The original writer’s intention would remain unresolved. Yes let’s set that to path

### Implemented scope

- Al Note 0034 sets a narrow native editorial-reference query and proof experiment with separate interpretation and verification traces.

### Validation recorded

- Verified main 895b2f4c, the #153 first stopping stages, the Document 113 publisher pointer from #151 and #152, and the shipped memorandum-response contract.

### Limitations and blocked checks

- The experiment is proposed and unrun. #153’s scores and failed discovery gate stay pinned.

### Next steps

- Betty freezes the original case, contrasting controls and held variants and traces the released reader before extending one rule.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
