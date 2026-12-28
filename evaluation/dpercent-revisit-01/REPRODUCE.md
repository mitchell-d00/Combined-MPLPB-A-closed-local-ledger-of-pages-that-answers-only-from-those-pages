# Reproducing the revisit

Last reviewed: 2026-12-28.

Use native/source pin 805b7067cc84ccc9ff5a363234857756e9fcfeb9, Python 3.12/Linux and bubblewrap. The case limits remain the original 45-second wall/30-second CPU and12-passage/8,000-character proof budgets. Retain failures and use new output directories.

The original public package is at:
https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/805b7067cc84ccc9ff5a363234857756e9fcfeb9/evaluation/dpercent-known-weaknesses/2026-11-20/synthetic-packets.zip

Expected SHA-256:b20c9119efad4f5aa2435487d753addca76916064c7049e0f6c5124d768be04b. Verify CRC and MANIFEST_SHA256.json. Extract `public/` to a source-only directory and `expected/` to a disjoint evaluator directory outside the checkout/worker. This key was explicitly published with the original synthetic study; this is not a blind evaluation. Never mount the evaluator directory into a worker.

```sh
python -m tools.dpercent_weakness_batch --packets /path/to/public --custodian /path/to/expected --implementation /path/to/805b-checkout --output /path/to/new-run --workers 4
python -m tools.dpercent_weakness_audit --packets /path/to/public --custodian /path/to/expected --output /path/to/new-run
```

For the expanded study, extract its unchanged `public-packets.tar.gz` and run `python -m tools.dpercent run --packets /path/to/packets --implementation /path/to/805b-checkout --out /path/to/new-expanded-run`. The full original private key remains unavailable. The retained v1/v2 scripts can inspect saved outputs through their existing `score` and `score_targets` functions; do not rerun their `main` functions merely to grade existing outputs, because those launch another native attempt.

The packet's original preparation/analysis scripts record the exact paths and commands of this run; adjust transport paths explicitly in a new working directory. Report native/source/tool pins and any changed environment. Freeze new work separately rather than overwriting an old run. Compare source-supported counts, exact matches, refusals, unscored support and compatibility failures separately.
