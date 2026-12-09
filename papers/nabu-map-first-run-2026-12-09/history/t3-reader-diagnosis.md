# T3 follow-up · Diagnose a reader miss and propose a fix

The first report recovered the historical failure and traced the shipped repair. This follow-up uses the documented native reader workflow to reproduce the known coverage and diagnose a remaining miss. The original cold-run report and log remain in this bundle.

## Observed behavior

I installed the public release wheel in a disposable environment and ran the unchanged public benchmark driver. It supported 150/150 canonical inputs and 750/750 known paraphrases. The raw receipt records the four negative-control families and their counts. The wheel’s normalization source matched the previously verified public main file by SHA-256. That comparison covers the normalization file. This run exercised the public wheel.

On a fresh synthetic ledger with only `Current Status: Pending review.` in `DOC-0001`, the native CLI returned that exact citation for the canonical question and the supported “Tell me” rewording. “Where do things stand with record DOC-0001?” stopped at `exact_field_missing`, with zero claims. The same stop occurred for a stage question, an as-of-yesterday variation, and a missing-field control. The direct comparison shows that the status exists and can be cited. The failing wording reaches exact-record handling without a recognized field.

## Proposed change

Freeze the observed miss as a failing regression. In the existing whole-question normalization layer, recognize the bounded “Where do things stand with record <ID>?” form, with an explicit record ID and a uniquely eligible declared Current Status field. Give the existing proof checker the field candidate, preserve the original wording for policy, and require the same source-backed citation as the canonical question. Keep “stage” outside this first proposal because it can name a different field.

Retest the original miss and compare source ID, revision hash, and exact quote with the canonical control. Verify that the temporal variant, a missing or ambiguous field, a wrong record ID, and a disallowed source still withhold or ask for clarification as applicable. Replay the published packet as preservation evidence. The proposed change has no implementation, acceptance test result, or release in this follow-up.

## Public resources fetched for this follow-up

No additional search queries were run. The review guide and quickstart were read from the public pages retained in the original search log. The three additional public requests returned HTTP 200.

- [Published native ZIP](https://mitchell-d00.github.io/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/downloads/mplpb-native.zip), SHA-256 `e5c088547c3ac15cd010228aefd5838af73b0a408fa3e377f807d06c5c0a315c`. The enclosed wheel SHA-256 was `85abb03b4403551d1d42e7568410f3cbf2f6f1fe7fac061f410d338c9e062f06`.
- [Pinned public reproduction ZIP](https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c/evaluation/field-question-normalization/2026-11-20/public-reproduction.zip), SHA-256 `f4d1c8263dbb8dcf9f7ddbc9fc85be5d005864db4c74fce1a93cda1bb4865718`.
- [Pinned publication workflow](https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c/.github/workflows/pages.yml).

