# Check what shipped and what still needs attention

Last reviewed: 2026-12-13.

Literal function: **Audit and reconcile the record**. Optional mnemonic: **Themis**.
Use these read-only Python tools to classify recorded work, compare bounded PR
inventories and keep each disposition connected to a reason and resolving pin.
[Catalog card and clay tablet](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/themis/)

## What shipped

[PR295](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/295)
merged at `6bc22645e5f51a187b450b55aa0e98dbe3e21c2c` after Al review, Mitchell's
shipping authorization and all 16 exact-head checks. The delivery is typed
disposition/coverage rules plus a bounded public GitHub collection procedure.
It does not change the ledger reader's question grammar.

## Try a saved example

Use Python 3.8 or newer and a pinned source checkout, or the verified source
subset inside the [correction evidence ZIP](https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/bdde4d9737ea281f85f9d2a85dd3611a559235b6/docs/clio/audits/themis-inventory-coverage-01/themis-inventory-coverage-01-evidence.zip).
Its SHA-256 is `336c9267d5f11a9d92a09ecb8277b9d400e60c0367a40285e04d8371711b1779`.
Verify it, then extract its `final-source.zip` into a new directory. From that
source root, use a new output path:

```sh
python -m tools.themis_acceptance accept docs/clio/audits/themis-inventory-coverage-01 /tmp/themis-coverage-new.json
python -m unittest tests.test_themis_acceptance -v
```

The saved coverage qualification is 13/13 with seven regression methods. This
example works offline without an LLM, GPU, ledger collection or full research
archive. It checks the supplied software contracts; it does not audit your work.

## Collect and compare your own records

Fresh collection needs Git, authenticated `gh api` access, network and actual
permission for the repository. The current collector captures PR1 through the
highest observed PR and verifies standalone-issue gaps. It retains body hashes,
not private conversation content. Use different new output paths:

```sh
python -m tools.themis_capture OWNER/REPOSITORY /tmp/themis-before.json
python -m tools.themis_capture OWNER/REPOSITORY /tmp/themis-after.json
```

Freeze the first returned inventory declaration. Follow the
[reproduction guide](clio/audits/themis-inventory-coverage-01/REPRODUCE.md) and
[snapshot contract](clio/audits/themis-inventory-coverage-01/PROTOCOL.md) to bind
that declaration and both observations into an evaluation input, including
verified evidence locators. Then run:

```sh
python -m tools.themis_acceptance evaluate INPUT.json /tmp/themis-verdicts-new.json
```

A current snapshot needs complete, disjoint coverage of the declared interval
as PRs or explicitly verified standalone issues. Missing coverage stays unknown
and exits 1. A complete stable snapshot exits 0; a changed complete observation
stops for drift. Other typed dispositions have their own evidence requirements.
An exit code for evaluating records is not a general audit or shipping certificate.

## Follow the retained repair

The earlier evaluator accepted equal incomplete inventories. Al retained both
omission failures. The separate fix denies the same inputs, including
coverage-bound copies, while a complete inventory stays stable.
[Correction and evidence](clio/audits/themis-inventory-coverage-01/REPORT.md) ·
[Al review](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/26173cc8fc1ddf41d0fac28962aa959846a27e1f/handoff/al/themis-coverage-review-2026-12-13/REPORT.md).

The original 33/33 qualification remains reproducible on its original runtime.
Revised code matches30/33 historical expectations: three older snapshots lack
coverage declarations and now return unknown. The new13-case qualification and
Al's eight fresh controls have separate scopes. No earlier grade was rewritten.

## Boundaries

The operator interprets evidence, checks source authority, chooses priorities
and authorizes changes. Typed HTTPS locators do not prove their contents. Two
views of one source are not independent reviewers. Saved observations are dated
records, not a continuous monitor. Independent certification and autonomous
operation remain unestablished. An audit never grants merge or execution
authority. All existing holds and private custody rules remain.

[Audit history](clio/audits/README.md) · [Clio history](clio/README.md) ·
[Public component record](../.well-known/themis.json).
