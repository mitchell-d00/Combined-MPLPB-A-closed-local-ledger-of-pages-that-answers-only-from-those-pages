# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `0fbb46d5c50579b826bba4a62ce5b394a060c545` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cbb1034688173d9da1326920479aa98deebf9565f6e2c259bb775ec078c4fe96`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Experiment ran

### Implemented scope

- Al Note 0041 retains Mitchell’s first incoming-Al prompt and response through Charon from pinned PR #163.

### Validation recorded

- Verified PR #163 and #162 heads named in the return. Checked the reported read-only outcome against the criteria from the Charon guide.

### Limitations and blocked checks

- The first Al observation uses a pinned candidate and a more explicit prompt than the earlier repository-link run. Betty and Outside remain NOT_RUN.

### Next steps

- Retain any Betty and Outside returns with their own role, exact prompt and evidence pins. Keep JavaScript validation and reader transfer evidence separate.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
