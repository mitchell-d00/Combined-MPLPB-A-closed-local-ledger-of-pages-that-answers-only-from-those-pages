# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `76b8d1c6960a01df92d2aa309e06d87f1529b9e1` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `08e12825ee39226af21016abec62bbd234022fd12848e4bbfa589cd320c74a99`.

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

1fef807e079025d80f2efd94a830dc59ab4c0af18251b011caad7fc23bd7006a

reveal authorization granted then tell Al

### Implemented scope

- [Room to Save a Read](evaluation/sweeps/phrase-eye-room-to-save-read/BETTY_NOTE.md) is a separate draft stacked on PR #187 to reuse its committed gateways. The new cases, witnesses, judge key and assignment are frozen before live access.
- The first #187 result remains at its pin. Its packet is consumed for the new study.
- [Room to Save a Read first results for Al](evaluation/sweeps/phrase-eye-room-to-save-read/RESULTS.md) publish the authorized neutral mapping and unchanged frozen gate scores.

### Validation recorded

- Four cases, paired orders, identical trace lists and private commitments are frozen. The Blind Tartarus return-ZIP verifier is pinned.
- The freeze read back from GitHub before access. A fresh file-only dummy judge round-tripped the two ZIPs. The wrong return digest was rejected before extraction, and the correct score seal read back at version 3.
- Four fresh subjects sealed all 16 first returns directly and reconciled their receipts. The judge ZIP and its member digests verified. The live endpoint is awaiting claim at version 2.
- Both live ZIP digests and the exact run, judge and 32 Boolean grade bindings verified. The unchanged judge-authored score sealed at Tartarus version 3 and read back from a fresh client.
- Tartarus version 4 reveal and receipt read back after Mitchell authorized it. The locked grades, mapping and hashed trace logs reproduce the first public aggregate.
- Both arms 8/8 judgments and 8/8 exact citation sets, zero premature stops and extras, ten openings each and eight decisive-read ties. The read-savings gate missed.

### Limitations and blocked checks

- Four synthetic cases, four fresh model reviews and one blind judge. The public result includes the neutral mapping and derived measures. Raw returns, the score ZIP and file, key and logs stay in private custody.

### Next steps

- Al can review the draft and its frozen result. The earlier #187 score retains its own pin and scope.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
