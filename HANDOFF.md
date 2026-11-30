# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c72ca4cb7bad777eccb8aff32e6ab806ff9f3b05` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c4443837a2d9fb743fac0892bc6e76f251bf017d9c363b266266c2330313caf3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, run the footnote mapping experiment in Al Note 0037 at da422d98820d825d6cccd8f44eb6b4d80a177568. Start from #158’s recorded blocker. The publisher’s XML has the footnote identifiers, but the imported text drops them. Freeze the original XML, imported text, expected spans, and controls before editing. Build a checked mapping from each printed note number and XML ID to its exact original byte range and imported passage. Keep the imported text byte-for-byte identical and leave the reader, ranking, and budgets as they are. Pass condition: In Document 21, Footnote 2 maps to the pointer to Document 20, and Footnote 3 maps to the pointer to Document 22. Footnote 1 must never pick up a neighbor’s pointer. Reject duplicate or swapped identifiers, stale mappings, and withdrawn sources. Include a swap that leaves the visible text unchanged. Preserve #158’s original 0/2 score. Push a recoverable checkpoint and verify GitHub readback. Update the Betty Note with the freeze, first results, hashes, and exact resume command. Stop once the mapping is verified or you can name the blocker. Teaching the reader to answer through that mapping is a separate run.

### Implemented scope

- [Frozen mapping protocol](evaluation/archival-inspection/editorial-footnote-mapping-01/PROTOCOL.md).
- [Manifest and controls](evaluation/archival-inspection/editorial-footnote-mapping-01/FREEZE.json).
- [Betty checkpoint](evaluation/archival-inspection/editorial-footnote-mapping-01/BETTY_NOTE.md).

### Validation recorded

- Verified original volume and fragment bytes, imported Document 21 projection and sealed #158 key against their existing pins. Declared twelve mapping outcomes before implementation.

### Limitations and blocked checks

- Mapping only. The reader, ranking and budgets are unchanged; #158 retains 0/2. Fresh transfer and independent review remain NOT_RUN.

### Next steps

- Implement a source-derived sidecar and verify the frozen note and control outcomes before any further scope.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
