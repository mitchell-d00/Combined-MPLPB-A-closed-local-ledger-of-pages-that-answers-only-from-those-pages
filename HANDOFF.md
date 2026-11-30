# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `9f82253be7d1a77c3501e596c910246437c16730` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8b9a6704b4efdb188f2e3d347c9c927a9c915a28abc185d1480c6a9b2270bae4`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make an Al note on this method of external blind testing using Ai instances

### Implemented scope

- Record the separate-session AI blind judge method and index it in Al Notes.
- Retain the result of the manually relayed Tartarus judge handoff through runner acknowledgment.

### Validation recorded

- Compared the note to Mitchell’s relayed judge and Betty acknowledgments, including the run, judge, score digest, registered receipt, and reveal-ready version.

### Limitations and blocked checks

- The byte-verification and receipt results are attributed to the reporting sessions. Al did not have access to the acknowledgment file.
- Private account isolation and the real footnote packet remain outside this run’s demonstrated scope.

### Next steps

- Use [Al Note 0046](handoff/al-notes/0046-separate-session-ai-blind-judging.md) for a subsequent blind judge handoff and record the actual reveal separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
