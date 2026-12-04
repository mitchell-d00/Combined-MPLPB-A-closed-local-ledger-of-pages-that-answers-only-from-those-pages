# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `906dbef1e6b64924a3efb01d7f6c914b1c394783` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `20bdc2ae8ade4251b1ec384ed568c6c6546e65461c5ff4ce9bf2d95794b68fe7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Proceed under Note 0078: freeze r2 9R’s eight cases, execute once, and publish the first result on #244. Record the pending checks and stop on any new required-check failure or technical blocker.

### Implemented scope

- Freeze 9R r2 and execute the verified committed scoped archive once.
- Publish the untouched first output in #244 and update only the r2 cursor and delivery records.

### Validation recorded

- Independent scorer matched 8/8 first outcomes; retained four completions and four exact withholds across direct and clean-restored reporting.
- Verified the candidate archive and every member before executing its extraction.

### Limitations and blocked checks

- Evidence states were held fixed during reporting.
- Archive-first on the assignment head was pending at observation.
- Turns 10–14 remain NOT_RUN; original closeout and separate #241 holds remain intact.

### Next steps

- Verify the published report archive and hand off the exact first-result pins to Mitchell and Al. No Turn 10 execution is included.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
