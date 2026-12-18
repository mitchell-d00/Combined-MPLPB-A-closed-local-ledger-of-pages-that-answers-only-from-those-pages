# Repository handoff

Last reviewed: 2026-12-18.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `734919a5dc4e03be20a76203f7081c83b7df5885` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5119e1e24a004432757b869599d9f506b0136d4140e87737ba88e083144c3f13`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Check b tests merge all open pr and note how I ran the not ran comparative on mplpb solo and note the tests in b tests it’s probaly the open pr check mplpb too. Let’s clean it all up we can consolidate it. Use cast to organize it all. Bens oocc is secret if it exists at all so I can’t run it, but I tested the 34 vs mplpb and it passes all 34 correct “The unavailable external native comparator”.

### Implemented scope

- Account for all93 initial Combined PRs and3 B-Tests PRs, preserving exact source heads, first results, private custody and original grades.
- Selectively integrate the comparison guide/packet, current native34/solo clarification, standalone tools discovery, pressure paper, CED paper and public M/Al notes while preserving current runtime/delivery.
- Archive stale historical proposals through pinned index and close them only after reviewed consolidation passes and merges; preserve original branches.
- Use Al for coordination/integration, Betty for B-Tests implementation/checks, Clio for pinned evidence recovery and Themis for full inventory/old-proposal audit.

### Validation recorded

- Clio verified147 retained historical hash entries without rerunning old studies.
- Themis compared all93 exact PR heads against main734919a5dc4e03be20a76203f7081c83b7df5885; tree coverage is not semantic or whole-product certification.
- Betty ran156 B-Tests unit checks and regenerated/checked full tracked discovery indices; preserved15 source blobs and4 archived packet inventories/hashes.
- Existing Combined focused documentation/handoff/map/department/agent tests passed21/21; initial infrastructure synchronization passed. First documentation preparation stopped at HANDOFF.md review-marker mismatch after regeneration; its classification date is corrected, with map/handoff/audits to be rechecked. Exact-head hosted archive/browser gates and actual merge/closures remain separate.

### Limitations and blocked checks

- No new historical comparative experiment, private external-controller execution, independent study, held-key release or regrade.
- The34/34 result covers published native contracts on recorded Python3.8/3.10/3.12; original human/judge/device protocols retain their own requirements.
- Historical source branches are selectively consolidated or archived, not blindly merged over newer runtime and shipping gates.

### Next steps

- Stage intended sources, regenerate map/handoff, audit documentation/departments and run affected existing tests.
- Publish one Combined consolidation PR and require exact-head archive/regression/other normal gates; review B-Tests23 current-head gates.
- Merge qualified integrations, close accounted originals with immutable links, verify final states and publish cast return/closeout receipts.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
