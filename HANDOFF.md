# Repository handoff

Last reviewed: 2026-12-31.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bd60fc7d460ae9324ef30c137ef037b45264f98f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `a9f3195888cc12a9070de473608a310411459edfb3d86eef89cd14329345fdd5`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note both in m notes and team-building if you think they should be

Report on lab stage 3 as well

### Implemented scope

- M-directed documentation/infrastructure recording: add artifact-carried continuity and provisional recursive decomposition to M notes and TeamBuilding, with links from the existing entry.
- Preserve the older M statement and #196 missed-audit grade; distinguish current-probe survival, exhausted resolution and scoped empty results from absolute truth. Outside interpretation is attributed, not independent validation.
- Record the separately verified Ghidra Phase 2 release and unmerged Phase 3 PR5 status at exact source pins; this is not a new lab run, fresh-agent test or release authorization.
- Prepare one focused notes packet and current map/handoff on a new draft branch. No native/runtime/held-source edits, new experiment, main merge or deployment.

### Validation recorded

- Current source instructions, open coordination board, existing M notes and TeamBuilding read; latest Ghidra PR5 head and both successful exact-head CI runs checked through GitHub.
- Source pins, scoped outcomes and physical-device/continuity NOT_RUN limits are retained in the dated report. Documentation classification and local changed-link checks are separate from full-source checks.
- First local preparation results retained: sparse git add omitted the new report, causing a classification stop; after explicit staging, native full documentation/handoff/map checks remain separate from cached-baseline coordination generation. No full local pass is inferred.
- Focused notes packet CRC and all13 member hashes verified; contains scoped method documents and retained local preparation blockers, not a full-source release.
- After explicit staging, local documentation audit stops on omitted baseline Themis REPORT.md; native handoff build/check stop on omitted .gitattributes; Gremlin refresh stops on omitted baseline JAVASCRIPT-API.md. Those are setup blockers, not passes. Unmodified native full-checkout CI must validate the generated coordination files.
- Focused guide review passed for six affected current guides: explicit review markers,315 tracked relative links and unchanged original M continuity statement/result prefix. Cached coordination generation measured442 paths and reused79712 unchanged base digests; no independent full-source local pass is claimed.

### Limitations and blocked checks

- This is an informed continuing session. Neither outside agreement, file hashing nor CI is counted as fresh public-search-only reconstruction.
- The documentation checkout is sparse to avoid duplicating the very large retained archive. Local native full-inventory checks can be blocked by omitted baseline resources; cached unchanged baseline digests support coordination generation only, with full-checkout CI authoritative.
- Ghidra Phase 3 remains unmerged/unreleased at the observed pin; fresh physical iPad/Pencil behavior remains NOT_RUN. Combined runtime rules, historical grades and all holds are unchanged.

### Next steps

- Run the required documentation/map/handoff checks, retaining any sparse-setup blockers; publish and verify the focused notes ZIP and draft PR.
- Review the exact draft head and its automatic CI before any later merge. Use the pinned report for the Ghidra status; check PR5 itself for later changes.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
