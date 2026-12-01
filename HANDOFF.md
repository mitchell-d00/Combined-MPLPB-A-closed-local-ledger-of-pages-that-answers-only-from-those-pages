# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `9d483a91735c3f5423f77d6af6865779ff798186` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ee6939bae722bf543d83c8487c86f5c0923769f9680ddc8bc400ce6d87824d0d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, start Eye sprint 02 — Reader Eye.

Build a small read-only report from retained reader traces. For each case, show the last confirmed stage, the first recorded stop if there is one, and the pinned evidence for that finding. Mark any stage the available trace cannot establish as unresolved.

Freeze four cases and their scoring key before building the report:
1. Editorial footnote #158. The passage was indexed, but import lost the publisher’s footnote identity.
2. Horae-02’s original fresh miss in #175. The ordinary parser recognized the admission fee, then the generic amount route took over before fee verification.
3. Pantheon-02, LOC-30 at 58 pages. The verifier hit its 200,000-character proof cap and returned a checked partial.
4. Pantheon-02, the same LOC-30 question at 57 pages. It completed with its exact citation. Use this as the successful control.

Give fresh review sessions the same case materials and lookup budget. One group gets the retained traces. The other gets those same traces plus the Reader Eye report. Keep the scoring key out of the reviewer prompts. For each case, record the lookup where decisive evidence first appeared, the final diagnosis and its exact citation, and the total lookups. Score finding the evidence and getting the diagnosis right separately.

Success means reviewers find an additional correct diagnosis or reach the decisive evidence earlier, while preserving accuracy and correctly identifying the completed control. Report any total lookup savings separately.

Stop after this comparison. Publish the frozen cases, report, first review returns, scores, and resume command in a draft PR. Link the Betty Note to Al Note 0050 and preserve the original reader results.

Al Note 0050
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/515d9fa0fae706d1e0939d74c6a0053e6af3e10a/handoff/al-notes/0050-eye-sprint.md

### Implemented scope

- [Reader Eye Betty Note](evaluation/eye-sprint/reader-eye-02/BETTY_NOTE.md)
- [Frozen study results](evaluation/eye-sprint/reader-eye-02/RESULTS.md)

### Validation recorded

- Freeze 9c1a607ad87f256008cbcacfa5fb83616bbd4a7c. Read-only report 9d483a91735c3f5423f77d6af6865779ff798186 reproduced from the scoped ZIP.
- Both arms cited decisive evidence 8/8 and diagnosed the completed control 2/2. Eye reached the route trace earlier in 2/8 paired reviews, with 15 versus 19 trace reads.

### Limitations and blocked checks

- The shared Horae excerpt omitted the literal return kind. The frozen score and audit are retained.
- Four Codex reviewer sessions used cooperative access. No elapsed-time measurement or reader execution.

### Next steps

- Review the draft. The Betty Note carries commands to reproduce the stage report and first scores.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
