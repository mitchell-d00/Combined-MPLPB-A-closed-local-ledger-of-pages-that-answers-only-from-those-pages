# Repository handoff

Last reviewed: 2026-12-05.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e17e1b47c936708e5fc61c645fd3fb83e3c3ecfb` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3352a4d27582cf51ea71de55460c90b37a19c03c9783458bcfeaddb8cc1095d8`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make it explicit
Outsid3 got confused and saw it as mplpb not ran and make it explicit oocc was tested a# it’s public prompt human set no public code has been released by Ben
A bare “NOT_RUN” without naming the system and test type can be misread as applying to MPLPB’s own suite. The records distinguish them: MPLPB’s native tests are reported as executed and passing; the matching native OOCC arm remains unavailable due to lack of released runnable code. The clarification in that chat is accurate on the evidence.

### Implemented scope

- Make comparison statuses explicit by system, test type, pin and observation in MPLPB, B-Tests and Nabu.
- Separate historical executed public OOCC/CAD instruction trials and native MPLPB results from unavailable native Gelhaus controller execution, new C5 prompt proposals and the 34-family roadmap.
- Preserve original papers, source logs, first failures, labels and grades; publish a shared verification packet with exact original evidence pins.

### Validation recorded

- Inspected the canonical B-Tests scope and machine inventory, native comparison procedure, retained 887-test log and 7-probe before/after result record.
- No new historical suite or model/native OOCC experiment run; candidate documentation and packet checks follow in the publication receipt.

### Limitations and blocked checks

- 887 is a dated reported development-suite count at cc21ce300b5ec228c07fc77a149804fba6c89792, not today’s test total or an independent accuracy metric.
- Recorded unavailability concerns native Gelhaus OOCC/CAD and authorized state/readback access for these evaluations. Public MPLPB benchmark drivers and reported cloud workflow are separate artifacts.
- The separate unexecuted C5 proposal and other held/native/human studies retain their own NOT_RUN statuses.

### Next steps

- Run packet verification and repository-required documentation checks, then publish review drafts and remote-readback receipts.
- Publish the bounded Nabu scope clarification and return exact pointers without relabelling historical results.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
