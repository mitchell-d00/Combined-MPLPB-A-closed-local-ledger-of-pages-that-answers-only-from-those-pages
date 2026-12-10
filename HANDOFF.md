# Repository handoff

Last reviewed: 2026-12-10.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fe9b232c1b38b772d69bcdf3e083c2ef42898a06` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `1f40df76f8a4d6071d111ac26d01967d3f65e0419a8de3a80b8ffd841cb1008e`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Pass the test and ship I meant to say. Once Arachne passes as a shipped product and mplpb passes the test I built offer it as a test for others to run on their stuff if they want or to test mplpb with pins to see how it passes each bench. Give Arachne, Switch Test/API and Calendar Calculator a space in nabu once they ship. Mitchell then directed: approved vs held should be checked vs held and why then noted on approved as a held candidate. Test it see if we get11/11 note errors note fixes once done push merge put all3on Nabu with clay tablets.

### Implemented scope

- Implement bounded byte-preserving Arachne mapping through CLI, Python and local MCP; reuse native source and authority checks.
- Repair finite inline fields and complete date sentence punctuation without source reformatting or budget increases.
- Retain prospective freezes, initial errors, wrong partial-name outputs, corrections and original benchmark oracle.
- Reserve three separate Nabu entries after actual individual ship receipts; no premature release listing.
- Add native-verified Approved/Held review-candidate annotations with both pins, stated/missing reason and explicit chronology.
- Expose Switch native-compatible replay through CLI, Python and local JSON-lines API; retain original10/11 beside revised11/11.
- Add standalone Calendar Calculator guide/discovery, and prepare three Nabu cards/tablets for post-merge publication.
- Preserve initial hosted status-snapshot failure; explicitly record the reviewed current snapshot.

### Validation recorded

- Original-v1 remains10/11; separately versioned owner-directed held-candidate-v2 passes11/11 with independent raw-file readback.
- Notice9/9 controls; final61focused tests and48official SDK checks passed.
- Local2044-test suite passed with2skips before subsequent CLI exit-code correction; final exact-head full CI remains separate.
- Switch first CLI failure exited0 despite a FAIL. Corrected CLI exits1 on any failed case; all4replay/API tests pass.
- Nabu14tests and78/78artwork/profile checks pass locally; release pins and publication follow repository qualification.

### Limitations and blocked checks

- Original automatic-retirement requirement remains failed; a held candidate is not a retirement or execution grant.
- Switch reference requires a native-compatible CLI/WorkStore source; no arbitrary vendor REST/container adapter, independent blinding or air-gap qualification.
- Exact final hosted CI, merge and site publication have separate receipts. All previous holds remain.

### Next steps

- Verify supplemental archive and corrected exact-head required CI.
- Merge only after qualifying checks; deploy and verify live receipt separately.
- Publish the three separate Nabu cards/tablets with merged source pins, both benchmark scores, entry points and limits.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
