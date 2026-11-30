# Betty Note — Editorial Footnote Layout 01

Last reviewed: 2026-11-30.

Acknowledged the #162 handoff at comment `7282735250`. The [protocol](PROTOCOL.md)
and [freeze](FREEZE.json) bind the original mapper and projector at
the #162 checkpoint to the new synthetic layout and exact expected
coordinates. The original study's first transfer and custody remain
separate. The next action is an unchanged mapper run on the frozen
layout and the original twelve Document 21 cases.

## Verified importer-only result

Freeze `f66b140596d751b82cc286c595a4ae42473c56f3`.
Tested mapper `91c0901d1ee24ea4a1571e25767166b57ac5a0a7`.
The first synthetic divergence was an extra space at UTF-8 byte 107.
The original mapper had inserted a non-whitespace trace marker
between two whitespace runs. Anchoring at visible XML text edges
restored exact projected bytes for both wrapped layouts. Exact
synthetic mapping improved 1/3 to 3/3 and all #161 outcomes remained
12/12. No incorrect binding or new execution error was observed.
See [first results](RESULTS.md) and [checkpoint hashes](evidence/checkpoint.json).

The first baseline and candidate synthetic returns are published in
`evidence/`. The original Document 21 before and after returns are
retained under
`/workspace/connected-collection-custody/editorial-footnote-layout-01/document21-returns.tar.gz`.
The approved prior #158 Document 21 fixture and detached auditor
coordinates are the only private inputs used. #162's held transfer
material and first outcomes were left alone.

### Exact resume

From the result branch, set `DEPS` to the pinned Pantheon helpers
at `b48bae0313d76e83cc9cf8aa946cc7eca6453cb5` and use a clean
detached candidate worktree. A full checkout supplies the native
packages as pinned in #162.

```sh
work=$(mktemp -d)
git worktree add --detach "$work/candidate" 91c0901d1ee24ea4a1571e25767166b57ac5a0a7
cd "$work/candidate"
p=evaluation/archival-inspection/editorial-footnote-layout-01
PYTHONPATH=. python "$p/run.py" "$DEPS" "$work/candidate.json"
python "$p/score.py" "$work/candidate.json" candidate
```

To replay Document 21, use the pinned original volume `VOLUME` and
extracted #158 `PACKET` and `KEY` as recorded in the
[unchanged mapping protocol](../editorial-footnote-mapping-01/BETTY_NOTE.md).

```sh
m=evaluation/archival-inspection/editorial-footnote-mapping-01
PYTHONPATH=. python "$m/run.py" "$VOLUME" "$PACKET" "$DEPS" "$work/document21.json"
python "$m/score.py" "$work/document21.json" "$KEY" "$VOLUME" "$m/d21-imported.txt" "$work/document21-score.json"
```

Stop at the verified importer repair. A later native transfer
requires separate authorization and a new freeze. Production
dispatch stays inactive.
