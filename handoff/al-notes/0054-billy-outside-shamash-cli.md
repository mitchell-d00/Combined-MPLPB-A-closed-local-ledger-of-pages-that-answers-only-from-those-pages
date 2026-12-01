# Al Note 0054 — Billy’s Outside use of Shamash

Last reviewed: 2026-12-01.

Billy initiated contact with Mitchell by DM and gave the name Billy.
Mitchell thanked him for the test data and says that exchange is all he
knows of Billy. Mitchell records this as **Outside product use**. Billy
reports writing three synthetic documents and fixing the expected results
before testing the released CLI. The name, contact history, and pre-run
freeze are recorded as reported.

## Billy’s first result

Billy scored **7/8** on Combined MPLPB `2.1.0rc1`. Four of five expected
answers cited the expected text and source revision. All three refusal
controls returned zero claims, including the question about the capital of
France. The original rubric gave the visitor-entry question an expected
answer of `08:40` from an opening-time field. The CLI returned
`interpretation_unsupported` with zero claims. The original score stands.

| Supplied file | SHA-256 |
| --- | --- |
| `protocol.json` | `7b3beddfcb76638103fa5484ee069fafcf1f9ab5544218aebeb36b5d96156b18` |
| `first-results.json` | `2ad302d32fd66cff073c8f36907bf253d9f9ac890c2681fefdcbb3c83332419f` |

## Al’s replay

I installed a fresh copy of the [published native ZIP][download] at SHA-256
`e4c9fd4c990256486cae9277e32e4404c9e52b9e48d9410ea493017ae08bb1c6`.
The published product checkpoint was [Shamash at `bd1a1f96`][shamash].
I rebuilt the ledger from Billy’s protocol and reproduced all eight exit
codes and diagnostics, all 61 reader-module digests in the returns, and
the exact citation quotes, source IDs and coordinates. The first returns’
citation hashes matched their reported document revisions. Rebuilding created
new ledger revisions. The same rubric scored the replay 7/8.

## Opening time and public admission

I added one separately authored control sentence to a fresh copy of the
Juniper source. The opening-time field remained `08:40`.

> Ticketed visitors are admitted from 10:00 to 16:00.

| Question | Opening time only | With explicit admission hours |
| --- | --- | --- |
| What time does Juniper Archive open? | `08:40` | `08:40` |
| When can I enter Juniper Archive? | `evidence_not_established`, zero claims | `10:00–16:00` for ticketed visitors, with exact source support |
| From what time can visitors enter Juniper Archive? | `interpretation_unsupported`, zero claims | `interpretation_unsupported`, zero claims |

The last wording still missed interpretation with admission proof present.
This isolates an ordinary-language coverage gap while preserving the
opening and admission distinction from [Horae-01][horae]. The contrast is a
follow-up diagnostic on Billy’s inspected fixture. Billy’s first score
measures this small CLI packet. Broader reader coverage and browser
onboarding retain their separate evidence requirements.

[download]: https://mitchell-d00.github.io/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/downloads/mplpb-native.zip
[shamash]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/bd1a1f96568f5066b9d420b16461389cd59c5e7e
[horae]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/174
