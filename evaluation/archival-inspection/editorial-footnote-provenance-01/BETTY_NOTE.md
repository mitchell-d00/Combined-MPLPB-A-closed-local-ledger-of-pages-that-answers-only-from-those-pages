# Betty Note — Editorial Footnote Provenance 01

Last reviewed: 2026-11-30.

This initial resume checkpoint follows [Al's #167 authorization](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/167#issuecomment-7285319712).
Base `33b00620568f96fbd1a4a83f47d8e617d390d4fc`. The scope candidate
at `14ffb759f543aa31b6b923c0325047a8568e914d` and its archived
projector are pinned. The first fresh packet at #167 retains all
three provenance stops. Native transfer for that packet is NOT_RUN.
The originating packet and all earlier seals stay on their pins.

Stage 1 starts with a new public synthetic matching case, a wrong
revision, and a changed-byte control. The packet preparation fix and
preflight are pending. No source, runtime, or prior receipt was edited
at this resume checkpoint. A separately prepared fresh packet may be
opened once its off-workspace private copy and operator/key separation
are verified. Public-fixture work can proceed while custody is open.

Resume from a clean checkout as follows.

```sh
git fetch origin refs/heads/lab/editorial-footnote-provenance-01
git switch --detach FETCH_HEAD
git rev-parse HEAD
git show 33b00620:evaluation/archival-inspection/editorial-footnote-scope-01/evidence/checkpoint.json
```

Use the pinned #167 archive recovery described in its
[Betty Note](../editorial-footnote-scope-01/BETTY_NOTE.md) to obtain
the fixed runtime. Then freeze the new public inputs and comparator
before executing them.

## Frozen public fixture

The [prospective protocol](PROTOCOL.md) and [freeze](FREEZE.json)
pin the matching source, wrong revision and changed raw byte controls.
The public test generator and oracle are separate from the runner.
iCloud Drive is the approved off-workspace destination for a future
fresh packet. Runner packet and returns will travel separately from
the evaluator's archive. Fresh open remains pending each side's
verified readback. Resume the public fixture without opening any held
packet.

```sh
p=evaluation/archival-inspection/editorial-footnote-provenance-01
python "$p/fixture.py" "$RUNTIME" "$FIXTURE"
python "$p/probe.py" "$RUNTIME" "$FIXTURE" "$FIRST_RETURN"
```
