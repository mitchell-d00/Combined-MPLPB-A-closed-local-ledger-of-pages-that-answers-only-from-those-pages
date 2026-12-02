# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1dd8446daaa4ff2ffbbf54884f0dfeb310285de6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `efabc8a7bf20d7e77d9b603d57ef8abe621d6792a8c7193fbc77f9f1f0386339`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Explicit to reader let’s let nadu do it and a note in method note on read me
MPLPB freezes tests, verifies citations and effects, and preserves failures alongside repairs. The catalog
So it’s explicit a guide that sorts it name it a new god that matches its aspect
It can help and co too

### Implemented scope

- Add a reader-facing Method note near the README entry routes. Link the original McPhetridge Method case study, the external B-Tests catalog, and the [Nisaba guide on Nabu](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/explore-the-method/).
- Nisaba organizes the method, papers, frozen tests, first results, repairs, and replays. Charon orients incoming sessions, Gremlin maps related work, and Chronos places decisions in order. Al, Betty, and Outside can follow the records appropriate to their work.
- The public guide links the two McPhetridge archive additions and seven matching editions through B-Tests PR #9, and links the Gelhaus papers, supplied synthetic retest packet, and MPLPB responses at their verified B-Tests revision.

### Validation recorded

- Nabu source be80466d87719c46adece4d9ab36f7b0f15d95fa produced a byte-identical rebuild. Local HTML links, JSON and JavaScript parity, and searches for Nisaba’s retest and effect-readback topics passed.
- Sites published public Nabu version 8. The home page, Nisaba guide, AI index, project JSON, and JavaScript catalog matched built bytes on public HTTPS readback.
- The Combined MPLPB documentation audit and 19 focused documentation, handoff, and Gremlin tests passed locally.

### Limitations and blocked checks

- The guide and README update describe retained evidence. They record no new reader capability or benchmark run and confer no implementation or release authority.
- The paper catalog update is reviewed in B-Tests PR #9. The Nabu guide links the exact catalog revision.

### Next steps

- Review the README candidate and its exact-head archive and regression checks before merging.
- New sessions can use Nisaba to recover the test protocol, exact reported revision, first return, and replay evidence before acting within their authorized step.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
