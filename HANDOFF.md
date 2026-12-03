# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d29270364728eee0a727806240ac73543ac17000` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `062b4901c80376c88e1010500fb8d4bff3245dedae93060eae5384cd31ac6c90`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Put them up too and the other zip all images need to be online too

And tomorrow we will use the pdf to make a paper but I want to finish the google expiriment first

### Implemented scope

- Publish the frozen original, Anna and milestone observation packets as dated working drafts on a separate draft branch, with all 41 unique supplied JPGs captioned and linked. Include the already-public #235 reporting/evidence ZIPs as NOT_RUN development records.
- Preserve every frozen source byte and earlier local-only compilation statement; record the later explicit publication authorization in a new wrapper. Index starter prompts and role help, and keep the twelve-person pilot NOT_RUN.

### Validation recorded

- Publication verifier passed: 133 retained files match SHA-256 and size, all 41 unique original JPGs indexed, all five ZIP CRCs pass. Exact image hashes match all 41 original user-supplied JPG attachments.
- All 27 focused documentation, handoff, Gremlin, department-navigation and onboarding-scoring tests passed. Gremlin and Chronos refreshed; committed handoff freshness and documentation audit passed. The original frozen packet verifier passed its 73 payload files and 30 images. No model/host execution, score replay or Google repeat was run.

### Limitations and blocked checks

- Working PDFs are observation drafts, not the finished paper. Google crawler/retrieval lag remains an unverified hypothesis. The December 4 repeat is pending.
- The older twelve-person pilot remains NOT_RUN; two separate human entry observations do not execute that rubric. Original #231 stop, #223 grade and separate #232/#233 results remain unchanged. #235 stopped before operator exposure with both episodes NOT_RUN.
- No full local source extraction is feasible with remaining disk space. A scoped committed publication ZIP will be checked in memory; whole-repository archive-first validation belongs to hosted CI and remains separate from the byte publication.

### Next steps

- Verify the committed publication and remote bytes, publish the new draft PR, and return direct online PDF, ZIP and image-index links. Do not merge or deploy this draft without separate direction.
- Complete the unchanged direct-repository Google repeat December 4 at 1:28 p.m. America/New_York, retain its first response and source conditions, then use the working PDFs and result to prepare the paper.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
