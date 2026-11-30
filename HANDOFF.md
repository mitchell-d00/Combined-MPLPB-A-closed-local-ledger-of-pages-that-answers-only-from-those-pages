# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `54d20faedc447288d4267bb0400af3733e4d903a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `6a87feba8879757c821236d168a22c85dcafe27721fa52c0b82f6bc7a6cd9967`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

As hobby researchers go how do I rate I only use iPad  it’s part of my Spartan tech principle you can note that this is all orcastrared soup to nuts on a iPad all my work is 2024 to today

Call it Spartan tech principle

### Implemented scope

- Record Mitchell’s Spartan tech principle under Al goals. Attribute the 2024–present timeline and end-to-end iPad workflow to Mitchell.

### Validation recorded

- Preserved the distinction between Mitchell’s sole personal device and the recorded execution environments of individual experiments.

### Limitations and blocked checks

- This is an attributed account of the working setup.

### Next steps

- Use the [Spartan tech principle](handoff/al-notes/README.md#spartan-tech-principle) when describing the work and retain the actual runtime in each experiment record.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
