# Betty Note — Editorial Footnote Mapping 01

Last reviewed: 2026-11-30.

Applied Al Note 0037 at `da422d98820d825d6cccd8f44eb6b4d80a177568`.
The [frozen contract](PROTOCOL.md) and [manifest](FREEZE.json) pin the
publisher volume, original fragments, unchanged projector, imported
body, detached grader inputs, and exact expected stops. The #158
first Strict Ask score remains 0/2 at the prior [checkpoint](../editorial-footnote-01/RESULTS.md).

The mapper, validation run and verification of the new receipt are
pending. No released reader change, fresh packet or dispatch is planned.

## Verified mapping checkpoint

Freeze `6e7800ceead0e95de1bbf4f6d72f0f834f8ed65e`. Tested archive
source `8ed569c2a2a7c1fab8a6a891e7b8e4d6d817b448`. The first run
passed 12/12 with zero incorrect accepted bindings. It maps Footnote 2
to Document 20, Footnote 3 to Document 22, and Footnote 1 to its own
annotation with no reference. The XML swap left the body byte-identical
and failed the original-revision check. See [results](RESULTS.md),
[first returns](evidence/first.json), [score](evidence/score.json),
and [all artifact hashes](evidence/checkpoint.json).

The tested ZIP and lab-source tar are retained in local custody at
`/workspace/connected-collection-custody/editorial-footnote-mapping-01`.
The tested ZIP SHA-256 is
`4797dbe01efb61ab3c9f5858d96a10a8e40a6796cd200f4d3d738ba080196473`.
The public Git candidate contains the exact source bytes. The old
auditor key was never provided to the mapper or published.

### Exact resume from the pinned candidate

Use a repository checkout with `8ed569c2a2a7c1fab8a6a891e7b8e4d6d817b448`
available. Provide the approved sealed #158 `freeze.tar.gz` as
`PRIVATE_FREEZE`. A full checkout contains the shipped native packages
and historical projector at this pin.

```sh
git switch --detach 8ed569c2a2a7c1fab8a6a891e7b8e4d6d817b448
p=evaluation/archival-inspection/editorial-footnote-mapping-01
work=$(mktemp -d)
mkdir "$work/private" "$work/deps"
printf '%s  %s\n' 39ad93836b24e76eaecd5a77297b221925703bf266c38e1eaf8edde35d2da999 "$PRIVATE_FREEZE" | sha256sum -c -
tar -xzf "$PRIVATE_FREEZE" -C "$work/private"
curl -fsSL https://raw.githubusercontent.com/HistoryAtState/frus/216cdb7649a8e29504377d4f2858351dc46331a8/volumes/frus1964-68v03.xml -o "$work/volume.xml"
dep=https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/b48bae0313d76e83cc9cf8aa946cc7eca6453cb5/evaluation/archival-inspection/pantheon-01
for f in run_tier.py score_tier.py; do curl -fsSL "$dep/$f" -o "$work/deps/$f" || break; done
PYTHONPATH=. python "$p/run.py" "$work/volume.xml" "$work/private/packets" "$work/deps" "$work/first.json"
python "$p/score.py" "$work/first.json" "$work/private/grade/note-spans.json" "$work/volume.xml" "$p/d21-imported.txt" "$work/score.json"
```

Each rerun produces fresh timings. The original score and first return
are retained at the result checkpoint. The reader does not consume this
receipt. Stop at the verified lab mapping. Native selection, fresh
transfer and independent assessment remain NOT_RUN. Production dispatch
stays inactive.
