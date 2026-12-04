# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `34905bdadaa0c70685d14c29e698974821e738f9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `aa3b10f1f6baea1695665b61670d9f6034fcd77d4009152092e846813dde4ca8`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s spin her

### Implemented scope

- Al reviews the returned continuation under Note 0078: first Turn 10 and 11 results and Turn 12 pre-freeze prerequisite stop.
- Publish an additive closeout review JSON/ZIP on #247 without altering any experiment source, first artifact, score or cursor.
- Retain qualified scoped lab-host evidence through 11; keep 12–14 NOT_RUN and original/r1, #241 and release holds. No new implementation or native execution is performed.

### Validation recorded

- All three result/stop ZIPs matched at artifact and reporting commits; CRC and 97, 113 and 9 member digests verified.
- Offline score replays reproduced Turn 10 10/10 and Turn 11 12/12 byte-for-byte, including exact first-report and score hashes; no native rerun.
- Both candidate archives matched 17 Git files at their frozen commits; all 10 retained runtime files in each match 9R.
- Checked 33 saved process triplets, 11 clean-restores and 1,058 encoded state entries; confirmed fixed prepared evidence and zero additional reporting audits.
- Reviewed named consumer contracts at the pinned product head; product source paths are unchanged through the stopped reporting head.

### Limitations and blocked checks

- Source review supports no compatible consumer identified within the reviewed paths; it is not a universal absence claim.
- Results are structural fixed-state/clean-restore evidence, not independent semantics, race/crash coverage, arbitrary atomicity or full product readiness.
- Keep scores separate: the qualifier reuses baseline contrasts, and the fresh namespace/resource contrast changes both fields together.
- Hosted CI conclusions are recorded separately by exact head and observation time; pending checks are not passes.

### Next steps

- Validate and publish the additive review packet, verify remote bytes and current metadata gates.
- Return the retained blocked disposition to M. Select/implement a compatible consumer only under a new scoped decision, then freeze a separate prospective baseline; do not resume 12–14 implicitly.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
