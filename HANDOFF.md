# Repository handoff

Last reviewed: 2026-12-05.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e17e1b47c936708e5fc61c645fd3fb83e3c3ecfb` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `7b7b10c741520f08f648f0cc3b0c91735c03c10f0c68ffdbf8abcdf0db723ee4`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Lets do that, call it casting set it up for Betty
Once we test her on the single we can do sprints on each cast we can do 10 at a time one after the other

### Implemented scope

- Prepare Casting task casting-01 for Betty: one Charon role/working-state recovery pilot, using selected #163/#237 proposals on checked current main.
- Record advance scope for routine implementation, route checks, bounded repairs and one consolidated draft handoff without intermediate user relay.
- Retain ten-member sequential batches as a future plan after pilot review; no batch execution or implementation in this Al assignment.

### Validation recorded

- Checked live main, recent PRs, retained Note 0079 ledger, exact #163/#237 heads and three selected public source guides.
- Assignment packaging and repository-check results are recorded in the immutable PR receipt; no Charon baseline, candidate or independent Outside test executed by this preparation.

### Limitations and blocked checks

- Main has an existing comfort map linking the pinned Charon proposal; full proposal code diffs and current integration remain Betty preflight work.
- Betty acknowledgment and execution unobserved; publication does not spawn an agent.
- No merge/deploy/release, private disclosure, blind trial, historical regrade or other study-hold change.

### Next steps

- Verify and publish this exact assignment ZIP with literal commit/path/hash card and own Al receipt.
- Betty follows the published one-member assignment and returns a single consolidated diagnostic or completed draft.
- Review the single pilot before choosing and authorizing the first ten-member sequential batch.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
