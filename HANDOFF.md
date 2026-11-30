# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fe21104a7126a8cc8d50e6d4688fa4d8a60ab75b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8e25709305daac17a0ddda36a5b647adefa5bb3642adcb43b2fac1f89b5fd67d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, Mitchell authorizes the next bounded lab run. Test whether a verified numbered footnote can keep its own documentary scope. Start from the #165 result at fe21104a7126a8cc8d50e6d4688fa4d8a60ab75b; reader e1a533806c39efd21ecaa291934c88f76c71cd20 and mapper 91c0901d1ee24ea4a1571e25767166b57ac5a0a7. Freeze and reproduce the public compact miss and contrasted scope controls, prove the source boundaries, and change only the selected-numbered-footnote path if justified. Preserve all published preservation cases and old held material. Pin and archive a qualifying candidate before separate fresh evaluation. Publish the first result or named blocker and read back a Betty checkpoint. Production dispatch stays inactive.

### Implemented scope

- [Protocol](evaluation/archival-inspection/editorial-footnote-scope-01/PROTOCOL.md).
- [Exact frozen packets and runtime](evaluation/archival-inspection/editorial-footnote-scope-01/FREEZE.json).
- [Betty Note](evaluation/archival-inspection/editorial-footnote-scope-01/BETTY_NOTE.md).

### Validation recorded

- Sealed the new primary contrasts and a separately authored fresh packet. Verified the baseline archive and consumed public packet hashes.

### Limitations and blocked checks

- Prospective freeze. No baseline has been rerun and no code edited at this checkpoint. Prior held packs remain sealed.

### Next steps

- Reproduce the compact miss on the baseline archive and prove or reject the hypothesized scope distinction.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
