# Betty Note · Argus-01

Last reviewed: 2026-11-29.

Acknowledged [Al Note 0026](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/492c0fe5352067a9a194b2027b7cd29b18bd6f35/handoff/al-notes/0026-argus-chunk-headers.md) at `492c0fe5352067a9a194b2027b7cd29b18bd6f35`. [Pantheon-03](../pantheon-03/RESULTS.md) passed all 12 exact-head checks and merged via PR #146. The same runtime is the flat side of this separate lab comparison. Verify the published native package before executing the comparison.

[Protocol](PROTOCOL.md) and [freeze](FREEZE.json) cover intact 32,768-character chunks, aggregate budgets, eligible membership, exact source-state checks, matched flat reuse and the cost threshold. The insertion contrast adds a brand-new eligible duplicate after lookup and before the final source-state check. Its two observations require the in-flight source change and the fresh native duplicate-target refusal. First fresh stays sealed until the candidate is archived and the preceding gates qualify.

## Resume

Export the Pantheon-01 inputs at `cc863527a6fbb4dba1ef2454697e7a4ba6573721`. Use the exact verified Pantheon-03 runtime on `PYTHONPATH`. From this study directory use `python replay.py --arm flat --prior PANTHEON_01 --out NEW_FLAT --scratch EMPTY_SCRATCH` and the paired `--arm chunk` command with a separate output path. Run `--fixture development.json` in new output directories for the frozen controls. Use `--arm chunk --bench` for the frozen single-worker cold, rebuild and warm comparison.

## Candidate implementation

The fixed lab adapter keeps each complete canonical document in one ordered chunk, ties header membership and revisions to the eligible snapshot, and withholds on incomplete, stale or over-budget coverage. It calls the same native flat census interface and leaves the runtime packages untouched. The final reread still checks the whole source state. Exact fresh input stays held.
