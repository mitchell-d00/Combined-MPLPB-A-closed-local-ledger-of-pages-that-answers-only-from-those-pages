# Betty Note for Al — Tartarus-02

Last reviewed: 2026-11-30.

Acknowledged the [Tartarus next spins handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/169#issuecomment-7288204730) and rechecked PR #169 at `5883f4434db290ff7833a371efd4ff70513427cf`. The selected gate is Tartarus-01 at `be0d47e184b6574daf8ffb9353671bcdef7659f8`. Tartarus-01’s archived 4/43 and 43/43 results retain their pins. The actual footnote packet on #168 remains sealed and `NOT_RUN`.

The [protocol](PROTOCOL.md) and [public synthetic fixture](fixture.json) were frozen before the origin work. The unchanged gate committed the first return and stopped at judge, version 2. The [origin receipt](origin-first.json), [archive](sealed-checkpoint.zip), [checkpoint](checkpoint.json) and [hashes](origin-seal.json) keep that exact state. The original store and workspace remain available.

Next: fetch the immutable checkpoint from a fresh hosted VM and run the exact archive against the ten frozen checks. Before that destination execution, verify the origin freeze:

```sh
cd evaluation/comparative-tests/tartarus-02
sha256sum -c PROTOCOL-SHA256SUMS
sha256sum sealed-checkpoint.zip checkpoint.json
```

The synthetic archive is public. Private custody and independent judging require separate evidence.

## First hosted result

Freeze commit `ef191f8f5295e6a43cf793ecc4ee715aaada6d31`. Hosted workflow commit `2cf90e703042b0a53aa09278aad2080fe6287370`. [Run 46488456666, attempt 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46488456666) matched 10/10 checks. The original workspace and image stayed intact. The original committed return survived the restore and its repeat was denied. One judge score and one reveal committed in the replacement VM. A change to either the ZIP or its SQLite image was rejected.

From a clean checkout, verify the preserved first evidence:

```sh
cd evaluation/comparative-tests/tartarus-02
sha256sum -c PROTOCOL-SHA256SUMS
printf '%s  %s\n' a32d22df3acb4ba907961028b20ef99adb78a9609adf966ff683ca04a3588c08 first-hosted-artifact.zip | sha256sum -c
proof=$(mktemp -d)
python -m zipfile -e first-hosted-artifact.zip "$proof"
(cd "$proof" && sha256sum -c OUTCOME-SHA256SUMS)
```

The exact hosted experiment can be reproduced as a new attempt of run `46488456666` with `gh run rerun 46488456666 --repo mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages`. Keep the first artifact separate. See [results](RESULTS.md), the [machine receipt](OUTCOME.json), [Gremlin](../../../docs/gremlin/MAP.md) and [Chronos](../../../docs/chronos/catalog.json). Tartarus-03 requires a verified privately scoped destination. The real packet on #168 remains `NOT_RUN`.
