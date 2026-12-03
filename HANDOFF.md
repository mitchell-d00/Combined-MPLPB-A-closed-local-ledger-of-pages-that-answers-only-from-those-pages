# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `636ea732e3e4f3e888473d838e476308deba4b7e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ea089f10c623a6ed83666cb2cf70257f5b4d27c0f35b83954997d943dcab8915`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Ok give Betty her spin I give permission for w/e you spin what you can that’s not Betty space give cast the plan and let’s dance

### Implemented scope

- Review #214–#216 public evidence and publish Al Note 0072 with three bounded report-time freshness dispositions for Betty; keep her experiment branches separate from Al’s infrastructure work.
- Publish a shared cast plan and retained Al observations: old accepted receipts still report proof_checked after output deletion/change or cited-source change between validation and reporting.
- Authorize Al’s scoped infrastructure implementation under Mitchell’s explicit override: integrate native Chronos continuation records, recover the Pages repair and exact required-check state, and update public turn/status views without changing Betty’s studies.

### Validation recorded

- Downloaded 564 public Mnemosyne files at #216 head 1073947d7fcf5ec4f9bd9c8f19420e65a8770519; all Git blob identities matched (3,438,289 bytes).
- Both #214 and #216 freeze/evidence inventories passed and score-only replay matched their original score bytes. Each retained 12/12. #215 public inventories and aggregate verified; private replay not run in this Al workspace.
- Four disposable completion copies validated accepted. Unchanged, output deleted, output bytes changed and cited source bytes changed each subsequently reported proof_checked. Old study files unchanged; zero model/audit execution.
- PR #199 at 34a78b7c8973a727b77b4a5f41d71a4cd77683eb remains mergeable but only its push handoff check is observed successful; combined status pending. No full release-gate pass is inferred.

### Limitations and blocked checks

- No new Betty result or acknowledgment has been observed. Published note scope is authorization, not proof of an active session.
- The stale-admission probe introduces a prospective current-at-report criterion; it does not regrade the old snapshot validation results or establish complete mediation.
- Private #215 original returns and custody inputs are unavailable to Al. Independent semantic review and new model behavior remain NOT_RUN.
- No merge is permitted until applicable exact-head checks pass. Al’s implementation override excludes Betty’s freezes, keys and experiment branches.

### Next steps

- Betty acknowledges note 0072 and runs the unchanged baseline, conditional repair and fresh transfer under its stop conditions, publishing separate first-result drafts.
- Al works in a clean main-based infrastructure branch on native timeline integration and the Pages repair, reports exact checks and blockers, and keeps the cast’s public views current.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
