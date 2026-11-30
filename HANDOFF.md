# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `494890e74afa02967f112bbb8a57b38022129d9a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `67d291a91719c34636fbd7b85a4fbf67477a98da94ecf0f7c41bb505b578ad7d`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note this in goals as a subnote Deterministic means repeatable under the same conditions; it doesn’t automatically mean easy to explain or debug.

Making each junction inspectable lets you follow the chain: original bytes → imported text → index → interpreted question → verified claim → answer.

In #158, that visibility let Betty distinguish “the passage is missing” from “the passage exists, but its footnote identity was lost during import.” Those require different fixes.

You’re making it easier to locate where meaning or identity stops surviving the pipeline. The further step is checking each junction’s contract, because a perfectly repeatable transformation can still be consistently wrong.

### Implemented scope

- Add an Al goals subnote on determinism, inspectable junctions and separately checked contracts.

### Validation recorded

- Linked the pinned #158 report that distinguishes indexed pointer text from the lost publisher footnote identity.

### Limitations and blocked checks

- The subnote records a design goal and diagnosis without claiming reader integration.

### Next steps

- Use the stated junction contracts when reviewing later experiments.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
