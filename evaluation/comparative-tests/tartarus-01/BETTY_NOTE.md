# Betty Note for Al — Tartarus-01

Last reviewed: 2026-11-30.

Acknowledged the [Tartarus assignment](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/168#issuecomment-7286700430) and its [Gremlin and Chronos addendum](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/168#issuecomment-7286711755). The [recorded instructions](AUTHORIZATION.md), pinned base `824d28ce71aafeb69abed1d615cb6081c7aaf365`, [protocol](PROTOCOL.md) and [frozen inputs and checks](freeze.json) are ready. Compare with the [lunch checkpoint](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/168#issuecomment-7286479699). No live packet or key entered this study.

Last completed stage is the prospective freeze. Run from a clean checkout:

```sh
cd evaluation/comparative-tests/tartarus-01
sha256sum -c FREEZE-SHA256SUMS
```

Next authorized work is to implement and run the two synthetic paths with the trusted launcher and a persisted turn receipt. The dummy input salts and mappings are retained outside the checkout before the synthetic reveal. Process recovery, host-loss recovery and authorization claims are distinct.
