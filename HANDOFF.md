# Repository handoff

Last reviewed: 2026-12-23.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6764c65fa5111d1598a703c28c09ff6da964470a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `18cf6c6595d9673938c7b9e713a9bee5d6ae2bba33ebc6f3d64ab99b8330611f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I agree

### Implemented scope

- Approved audience/destination: public technical; existing draft PR311; research/software-interlock-20261223; handoff/reviews/software-interlock-20261223/. Structured authorization detail is retained in APPROVED_SCOPE.json; later approval authorizes this recording only.
- Preserve the fresh Al original return and continuing Al reconciliation as separate unchanged ZIPs on draft PR311, with distinct reviewer/coordinator/recorder attribution and temporal custody.
- Clarify only current claims.json observation_scope: original18, repaired19 including posthoc19, same-case replays and host/hardware limits. Add separately attributed START_HERE citation-routing addendum without editing original review/source packet.
- Maintain necessary current indexes/classification/status and generated Gremlin/HANDOFF; publish one recording packet with contract/member manifests and verify remote bytes. Prepare an Imp receipt here; keep publication on this draft branch.

### Validation recorded

- Three supplied input ZIP outer SHA-256, CRC and all encountered member manifests/nested ZIPs verified before copying; continuing packet embeds original fresh return unchanged.
- All108 packaged native Python files match native baseline38231020084305c9c4b66344fe8a159150b2b739. No experimental cases executed by this recorder.
- Original source packet and retained first setup/12-of-18/README-cap failures remain unchanged. Further local documentation/integrity checks and exact-head automatic CI are recorded in the timestamped PR turn after they occur.
- Targeted changed-document classification/marker/link, status-snapshot, protected-path and exact input-inventory checks passed; only claims observation_scope changes. README is unchanged178 lines.
- First pre-stage audit classification stop retained; subsequent staged full audit is blocked by omitted baseline Themis REPORT.md. First infrastructure check is blocked by omitted sparse baseline paths. Original logs remain in recording packet; no local full-audit pass is claimed.
- First coordination generation rejected an unsupported approved_scope metadata key. Preserve its exact error and first local recording candidate; move the detailed object to separate APPROVED_SCOPE.json and retain approved scope in the existing scope array. No generator/checker change.
- Continuing Al static verification identified noncanonical prepared Imp receipt fields. Retain original checker error and second pre-publication packet; corrected Betty/UTC/immutable-pin receipt passes existing event checker and remains prepared only, with detailed scoped identity in recorder entry.

### Limitations and blocked checks

- Open component evidence review only: fresh Al is reviewer, continuing Al reconciles evidence he helped produce, Betty records/amends documentation. No second independent review or claim about other Betty chats.
- Replays repeat the same authored cases. Host permissions/isolation, complete host mediation, verifier/reference protection and arbitrary adapter confinement remain NOT_TESTED; hardware NOT_IMPLEMENTED/NOT_TESTED.
- Local checkout is sparse; unchanged omitted baseline hashes may be reused only for coordination generation. Full-checkout CI remains authoritative. No new experiments, native/test changes, release, merge or deployment.

### Next steps

- Generate/check current Gremlin/HANDOFF coordination, publish the recording ZIP on draft311, then read back immutable outer/member hashes and report exact-head automatic CI.
- Verify immutable remote outer/member hashes, post timestamped own-turn report and give continuing Al the literal PR/ZIP/full-commit/path/SHA-256 prompt with shared contract. Continuing Al performs bounded read-only verification/recommendation to Mitchell.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
