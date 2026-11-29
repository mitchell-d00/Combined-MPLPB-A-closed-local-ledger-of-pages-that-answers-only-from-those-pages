# Betty Note · Wampus Cat generic source adjunct

Last reviewed: 2026-11-29.

Acknowledged [Al Note 0019](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f580f0351c4730725a2a6e424d30f196b7fd1289/handoff/al-notes/0019-wampus-generic-source-adjunct.md).
Created this separate sprint from verified released main `fc3c6550c3accc7ba1391295c180a33d5182abe4`. The [baseline deployment receipt](baseline-release.json) records the verified public wheel and Pages build.

## Freeze and resume

[FREEZE.json](FREEZE.json) pins the existing #139 cases and original receipts, new development questions and citation coordinates, the held packet and evaluator hashes, execution tools, and consumed Wampus, Thoth and FRUS preservation. The hold is scoped to the opener on an existing two-field form. The held packet and key stay in local private custody. Authoring and scoring share one operator. Do not reopen the FRUS held draw or the separate F05 attribution repair.

Run `python evaluation/cryptid/wampus-generic-adjunct/preflight.py` from the checkout. Then run the frozen development packet against the released reader with the study's `runner.py` and score with `score.py` and the development key outside the worker. Compare the prospective candidate against that first baseline. Preserve the original #139 grades. Archive and pin the candidate before first fresh. Production dispatch remains inactive.

## Published baseline and fixture correction

Freeze `04548e525` was read back from GitHub before parser work. The [first score](evidence/baseline-first-score.json) reproduces X01's complete answer and both X02/X03 interpretation abstentions. The withdrawal control `DEV-WITHDRAWN` failed at setup with a duplicate ledger ID. Its original operator, score and raw output remain pinned. The prospective executable draw replaces only that invalid arm with `DEV-WITHDRAWN-VALID`, assigning the unrelated second record a distinct ID. Source text, withdrawal timing and scoring expectations are identical. Run `python evaluation/cryptid/wampus-generic-adjunct/assemble_development.py OPERATOR.json KEY.json` to create the replacement draw, then run the native baseline. The private held draw stays sealed.

## Held candidate and reproducible stop

The parser-only candidate scored 27/28 executable development arms, recovering X02/X03 and preserving X01 and the direct split-source conflict. All 46 Wampus/Thoth contracts and all 89 #140 scores, including both relationship-withdrawal controls, matched. The focused J/Opass, documentary, compound and eligibility checks passed 59/59 from a disposable checkout after the initial fixture extraction hit local storage limits.

The existing named-field proof crashes with one citation slot when its temporary contract omits the verification mapping. The candidate exposes that failure on the generic form, while the published wheel already exhibits it on the direct companion. Preserve the [first result](evidence/candidate-first-score.json) and the [exact trace](evidence/one-slot-diagnostic.log). This candidate remains held. Fresh is NOT_RUN. Production dispatch stays inactive.

Resume from this PR head with `python evaluation/cryptid/wampus-generic-adjunct/preflight.py` and `(cd evaluation/cryptid/wampus-generic-adjunct && sha256sum -c EVIDENCE-SHA256SUMS)`. Generate the executable development files with `assemble_development.py`; compare the direct and generic one-slot cases using `one-slot-diagnostic.py RUNNER OPERATOR direct` or `generic` under each pinned runtime. Investigate a separately scoped budget-contract repair before reopening the release gates.

Pinned candidate: `27321887ff403f857828757a6c80b53fcd535d45`. Native archive SHA-256: `f62aefa483725569d3d7d7b68febe0d166f5f25c1a948be99395e2346c43a99d`. The held outcome is ready for Al; execute Note 0020 separately without the Wampus runtime.
