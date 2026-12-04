# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `53abc849c3a2ed768087048b392d6ad3f4350e60` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9757cd08700acd8d2b931bea50d0a1596a569b2095bc06383d3d599aebb94cb3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Do it

### Implemented scope

- M approved Al’s proposed maintenance-only correction of draft #244: refresh Gremlin/Chronos, regenerate the handoff and verify new checks.
- Preserve first preflight head 0cf0ce7932222ab8e5cffe64aedf63d895b20bed and first report head 53abc849c3a2ed768087048b392d6ad3f4350e60, their original files and failed-check history.
- Classify the unchanged first Betty report as historical; add a separate Al maintenance record and outbound ZIP carrying the shared handoff contract.
- Leave 9R NOT_RUN and all original sprint and separate #241 holds intact; do not run native cases, merge or deploy.

### Validation recorded

- Fetched exact #244 head and independently checked the original report and preflight ZIP CRCs and all five/four manifest entries.
- Compared all three original #244 artifacts byte-for-byte with Git objects at the retained first-report head.
- Read the two failed public workflow logs: handoff freshness and reviewed-map enforcement failed with exit 1; no native test runner was involved.

### Limitations and blocked checks

- Maintenance checks and ZIP readback do not establish a 9R result or product readiness.
- The separate ChatGPT cybersecurity warning’s trigger and account implications are unknown; this repository repair makes no claim about them.

### Next steps

- Run local freshness/documentation checks, push the additive maintenance commit to the existing #244 branch and verify its published bytes and exact-head hosted checks.
- Return the retained NOT_RUN status and corrected maintenance pins to Mitchell and Betty. Any later native execution remains subject to Note 0077 and the current direction.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
