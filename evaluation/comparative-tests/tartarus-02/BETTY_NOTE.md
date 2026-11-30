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
