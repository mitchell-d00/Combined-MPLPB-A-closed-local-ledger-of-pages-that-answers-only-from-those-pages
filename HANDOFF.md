# Repository handoff

Last reviewed: 2026-12-23.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8f35ee1c87038b4df1818a3db42705612e3d3323` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `29f792566b877fd05b66433c3a138b1155ddd85f6d708884836edbe1ad0e3e61`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Software interlock lets build the pages and tests needed to support the observation

### Implemented scope

- Add an operational software-interlock page, research observation, claim-to-test crosswalk and links from README/package/documentation indexes. Keep source support, dispatch permission, controlled writes and host protection separate.
- Add authored native component controls and a three-version extracted-component CI workflow, with actual local file readback, zero-extra-call/audit denial contrasts and fresh-process failure retention. Native implementation is unchanged.
- Preserve the first setup error, 12/18 first executed result, fixture repairs, original unsupported wording and first kit/operator mistakes. Deliver an open draft review packet with member hashes.

### Validation recorded

- First setup blocked before cases. Run-01 retains12/18; several denials were confounded by an inadmissible source-status fixture. Corrected fixtures require an allowed baseline before perturbation and keep the original broader input withheld as posthoc control19.
- Run-02 and final run-03 each19/19 on Python3.12.14; extracted component kit replay19/19 from its own directory with PYTHONPATH unset. Repetitions are the same cases, not independent samples.
- All108 native Python files in the tested freeze match baseline38231020084305c9c4b66344fe8a159150b2b739. Reusing a result directory was rejected without altering prior bytes.
- All77 focused interlock/answer-boundary/specialist regressions passed after retaining the first loopback-socket sandbox blocker. Exact-head supported-version matrix and full source-archive checks are configured but not yet claimed passed.
- The3,932,623-byte outbound component packet passed CRC/member-hash verification and19/19 from its own fresh extraction. This is not a full repository release archive. The original packet remains unchanged; its subsequent replay receipt is retained separately.
- First hosted infrastructure check at8f35ee1c87038b4df1818a3db42705612e3d3323 stopped at README180 lines. Original job log retained; link moved into the existing method paragraph to satisfy the unchanged fewer-than180 quickstart constraint. Native code/tests/expected outcomes unchanged.

### Limitations and blocked checks

- Finite developer-authored component observations; zero live-AI calls, no independent users, comparative benefit or novelty measurement. WorkStore support remains a finite whole-body status grammar; broader wording is still withheld.
- Host permissions, process isolation, protection of verifier/reference data, arbitrary adapter confinement and complete host-wide mediation are NOT_TESTED. Hardware protection is NOT_IMPLEMENTED/NOT_TESTED in this observation.
- Programmed adapter exception is not a process-kill, power-loss or disk-fault qualification. Partial files are retained; no rollback or universal exactly-once external effect is claimed.
- Local checkout is sparse. Sparse coordination may reuse hashes only for unchanged omitted baseline paths; hosted full-checkout/archive checks remain authoritative. The component kit is not a full repository release archive.

### Next steps

- Publish the draft source/evidence packet, verify remote ZIP/member hashes and qualify the exact head in the configured matrix and existing repository checks.
- Request a fresh read-only evidence review through the pinned PR/ZIP. Keep any future host-isolation or hardware work a separately authorized deployment study.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
