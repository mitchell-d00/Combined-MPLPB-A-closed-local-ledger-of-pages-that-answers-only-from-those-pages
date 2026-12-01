# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1c92b97d328ee2b0b720e59e086d3641930f81cd` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `7551b847ed28ed99e7e9bf51098310c790c093795fbe1b2ed3899cc197f43091`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, run Phrase Eye · Room to Save a Read as a new draft PR. Preserve
#187’s first result and mark that packet consumed.

One question: Can a pinned link save a trace read when several traces
look relevant and reviewers are free to choose where to start?

Freeze four new cases, exact witnesses, the scoring key, and the gate
before reviewer access. Include plausible extra traces and a case that
needs two witnesses. Vary where the decisive evidence sits. Give both
arms the same useful trace titles. The baseline can open any trace,
and the pinned link is the only difference.

Use four fresh subjects in two matched pairs with reversed case order
in the second pair. Keep the three-read budget and the stop-at-support
instructions. Require 8/8 correct judgments and exact citation sets in
each arm, zero premature stops, and fewer total reads with the link.
Report earlier, tied, and later decisive reads separately.

Use Blind Tartarus. Verify the two-ZIP relay with dummy material first.
Subjects submit directly. Once their first returns are sealed, give
Mitchell one blind ZIP for a fresh judge. The judge sends one score ZIP
back to Betty. Verify both ZIPs with their separately supplied SHA-256
values. Lock the score and wait for Mitchell’s reveal instruction.

Push the freeze and resume instructions before the live run. Preserve
the first result and stop at the scored outcome or a named blocker.

### Implemented scope

- [Room to Save a Read](evaluation/sweeps/phrase-eye-room-to-save-read/BETTY_NOTE.md) is a separate draft stacked on PR #187 to reuse its committed gateways. The new cases, witnesses, judge key and assignment are frozen before live access.
- The first #187 result remains at its pin. Its packet is consumed for the new study.

### Validation recorded

- Four cases, paired orders, identical trace lists and private commitments are frozen. The Blind Tartarus return-ZIP verifier is pinned.

### Limitations and blocked checks

- Dummy relay, live reviews, judge lock and reveal are pending at this freeze. The real packet and keys stay outside Git.

### Next steps

- Reconcile the dummy score ZIP and its Tartarus seal from a fresh client before first live claims.
- Seal the four direct first returns and hand Mitchell one hash-verified blind judge ZIP.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
