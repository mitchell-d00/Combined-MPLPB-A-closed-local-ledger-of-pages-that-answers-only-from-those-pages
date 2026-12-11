# Al review: citation-budget integration

Last reviewed: 2026-12-11.

## Finding

The implementation and published evidence pass this review. Recommend accepting the nine precisely pinned diagnostic-only transitions for this integration head, followed by a separate merge decision. The original strict result remains FAILED87/96. No existing authorization has been extended and no comparator or workflow changed.

- Reporting head: `30c387897c47fb20f9043cac1796e18a1bd89b45`.
- Tested runtime: `e1fd57bfe39a14ad990371322e8ce9090d9d4b12`.
- Tested tree: `95a4a64399d9b4aa7d23a8dffdf45707949ce54b`.
- Current-main baseline: `8a0e23b4987dfdd66c5084198c0e76f073a12c0a`.
- Incoming evidence SHA-256: `6aca2afa7b794a6182b3075a53b52a662ffa7bf80deb02daa7f4e23a5d18ce35`.

## What Al checked

The downloaded Betty ZIP matched its declared hash, passed CRC, and had exactly231entries with all230payload hashes verified. Candidate tree and both direct parents match the report. All108 Python runtime files in the hosted artifact match the tested source; tested and reporting runtime/tool/test/workflow/evaluation bytes match. The original PR280 evidence files remain byte-identical to their first reporting head. The runtime delta against main is confined to four citation-budget/CLI files. The native34 harness, frozen matrix, historical normalizer/comparator and old seals were not changed.

A clean pinned source subset on Python3.8.20 passed59focused tests and all9CLI checks. Al independently reproduced current main's one-slot KeyError and the candidate's bounded abstention with zero claims/sources. At two and twelve slots, the complete contracts match main after independently verifying code hashes. The source subset hashes were unchanged after execution. Al's initial extraction/setup errors and an omitted-fixture59-test run are retained separately; after adding the pinned public fixture directories, the59-test replay passed. No tested code or test expectations were edited.

The exact reporting head has13completed workflows /17jobs:16pass and one retained strict failure. Archive-first, regression, browser, native34 on3.8/3.10/3.12, full minimum-Python regression and the other checks pass. The public-preservation log reports832/832 strict matches, zero failed executions and zero changed contracts. Betty's full local2073-test rerun with3skips is reported separately; Al did not rerun that full suite.

## Independent strict-artifact readback

The hosted artifact SHA-256 is `2d0ce779fdd84944a9fd5d9c2a915bc72d6db4bb942af63d38f50dc444c4cb91`. All96 cases executed successfully. Al checked exact case membership, processes, original public reference archive hashes, seven registry identities, complete normalized fingerprints and embedded runtime identity.

All96complete normalized outputs equal the original candidate's saved fingerprints. Of these,87equal the original strict references;9differ only in their diagnostic object, preserving abstention, unsupported state, empty claims and every nondiagnostic field. Al repeated74negative mutations against the full-record pins; all were rejected. This is independent readback of already executed public records, not a new engine execution, fresh batch or blind study. The source normalizer is preserved byte-for-byte; only its normal() AST definition is loaded by the packaged replay to avoid invoking unrelated orchestration.

## Concrete decision remaining

The [previous authorization](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/280#issuecomment-7552843003) explicitly says “One frozen retained96-case replay and its nine exact pinned diagnostic-only transitions” and binds the original reporting/runtime pair. The [completed follow-up](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/280#issuecomment-7553311682) does not authorize a new pair or merge.

The inactive [integration proposal](PROPOSED-INTEGRATION-DECISION.json) binds this reporting/runtime pair and all96complete fingerprints. Its SHA-256 is `ce5988b72bbd3d4a664d3a92b29ec01634c0871ce8756b6a5b5c6bbb57390679`. This note recommends approval of that precise proposal, not any permanent exception or broader policy change. An approval, if supplied, is recorded before a separate post-approval verification; merge remains a separate decision. No additional runtime repair is indicated by this review.

All study holds remain unchanged. PR280 remains unmerged. This Al review does not change scores, release subjects or claim independent human certification.

## Repeat

The review ZIP includes verify_readback.py, original immutable policy/normalizer/comparator bytes, the new raw hosted artifact, original public reference archives, runtime hashes, raw local replays and the shared handoff contract. Extract it and run `python verify_readback.py PATH_TO_EXTRACTED_REVIEW`. This rechecks records and74mutations without executing the reader. Native behavior can be rerun from the exact tested Git pin using the retained Betty reproduce/CLI scripts and the seven unittest modules named in focused-38-complete-fixture-retest.log.
