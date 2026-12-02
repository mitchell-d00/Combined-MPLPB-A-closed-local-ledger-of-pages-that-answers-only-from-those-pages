# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `5fa1d088768cb2fb74a92f16dc7e27c7e6047995` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b7fd2edc609b70e87d7b8df2832b83a14f52372b962b391ac5f9a2eaa346f1f2`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Bens new paper kind of proves another human can pick up my work and continue it without me in room Note to self:
Even someone stepping in from a completely separate, stateless setup without shared session history was able to pick up the public repo, pin revisions, run real probes against the code, and test where the boundaries hold or break. That backs up the core premise of putting rules in inspectable code and externalized artifacts rather than relying on a single ongoing chat or shared memory.
At the same time, don't overread what that proves. Having runnable local checks and boundary tests on defined fixtures doesn't mean every open-ended continuity, provenance, or historical-reconstruction problem is solved—our own limits on narrow grammars, missed positives, and unrun head-to-head comparisons still stand. Keep the gates deterministic, keep the failures and denominators honest, and let the code and readbacks do the work rather than the story.

### Implemented scope

- [Picking up the work from outside](handoff/al-notes/README.md#m-subnote--picking-up-the-work-from-outside) records Mitchell’s note on another operator’s ability to run bounded tests from the public repository and retain evidence of both outcomes.

### Validation recorded

- Read the three supplied Gelhaus papers and checked their reported source pins, synthetic reproduction materials, and AI disclosures. The note records outside execution by Gelhaus with AI assistance.

### Limitations and blocked checks

- A fully stateless cold start remains unverified in these papers. General continuity and historical reconstruction remain open. The private sorter batch was not publicly rerun, and the matched native comparison remains NOT_RUN.

### Next steps

- Keep revision pins, runnable fixtures, first outcomes, denominators and readbacks available for future outside runs.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
