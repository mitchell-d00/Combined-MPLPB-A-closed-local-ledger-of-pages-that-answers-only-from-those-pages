# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ea47b6230483e637fc20522357e5e3a05c4538eb` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `395aafd23f2a14c3f1a35d5e20a213870098b9df90f45702a6c01fe947063510`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Re tool expiriment

Same sprint though we will pin old unrun as blocked by platform

Iv ran those in past

No before that

### Implemented scope

- Publish Al Note 0078 and r2 packet on the existing #244 draft within the same Asclepius Mnemosyne sprint, turns 9R–14.
- Pin r1 as platform-blocked per Mitchell / NOT_RUN; retain the independent documented CI stop, maintenance correction and all original artifacts.
- Substantively replace mid-call interleavings with prebuilt evidence states held fixed during checks; declare that race/atomicity/crash behavior remains unmeasured.
- Pin earlier dispatch enforcement and Ariadne examples, preserving historical results and limits without rerun.
- Add a separate r2 cursor/history and preserve all release and #241 holds; no new native cases executed by Al.

### Validation recorded

- Read retained #244 first report and failure logs, reviewed maintenance correction and prior published artifact hashes.
- Verified both earlier precedent source hashes at their historical Git commits; read the actual dispatch hook and reported Ariadne D16 result.
- Compared all five existing #244 report/maintenance artifacts byte-for-byte with the reviewed maintenance head before creating any revision files.

### Limitations and blocked checks

- All r2 turns are NOT_RUN; no claim that the revised protocol will be accepted by a platform.
- Platform block is explicitly Mitchell-reported; classifier cause/triggering operation remain unknown. The original report’s CI stop remains its own observation.
- r2 measures fixed-state consistency/binding and clean restoration only; earlier race tests retain their original scopes.

### Next steps

- Validate and publish the additive r2 note/packet, regenerate maps/handoff and verify remote bytes and exact-head maintenance checks.
- Give Mitchell the full literal Betty starter; Betty acknowledges the new pin, recovers the r2 cursor and begins only r2 preparation under the frozen prerequisites.
- Publish each later first native result before conditional advancement; no seventh native turn, silent retry, merge or deployment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
