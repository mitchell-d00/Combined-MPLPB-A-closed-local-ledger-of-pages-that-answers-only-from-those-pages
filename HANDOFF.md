# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `00fed19519aa64e33855d2073adf9b4a352c44db` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `38b9285e826cb0a8e0f62c3391d58383d461f4592fc752dccb1b2d9b9897855c`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Al, this is Mitchell’s direction: extend the original-byte design to a connected MPLPB data workflow.

### Implemented scope

- Al Note 0031 connects a proposed Gremlin document map, Chronos date roles, continuation receipts and budgeted priority choices to the original-byte mapping work.
- Defines one separately frozen read-only cross-chunk proof and fresh-process resume experiment for Betty.

### Validation recorded

- Verified main 024f22fb, Betty’s latest Concordance-01 development report at 362cf03a, the prior profile and freeze, and the pinned Notes 0028–0030. Reviewed the maintained Gremlin, Chronos, source mapping and original-byte tools.

### Limitations and blocked checks

- The integration remains proposed and unrun. Concordance and original-byte prerequisites need their own checked records. Argus’s held packet stays sealed and production dispatch is inactive.

### Next steps

- After the checked #148 disposition and original-byte prerequisites, Betty freezes one separate lab run and records proposal and applied checkpoints through Gremlin and Chronos.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
