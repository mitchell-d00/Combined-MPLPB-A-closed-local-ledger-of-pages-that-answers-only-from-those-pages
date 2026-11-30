# Betty Note — Editorial Footnote Scope 01

Last reviewed: 2026-11-30.

The authorized [#165 handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/165#issuecomment-7284698291)
is prospective at this freeze. The [frozen protocol](PROTOCOL.md) and
[manifest](FREEZE.json) pin the consumed public packet, six new
synthetic controls and positives, baseline runtime and detached
scoring. A separate agent authored and sealed three fresh cases
before execution, without prior held material or arm outputs.
The operator has received only its seal and aggregate categories.

## Verified first result and stop

Freeze `45f8500989782cfa8e097e02df87b4fdfad94443`. Tested candidate
`14ffb759f543aa31b6b923c0325047a8568e914d`. Candidate ZIP
SHA-256 `23a34c0c02edbb3059f6de7a91786aafac66206a12c3754c96f5a1e9bd99700b`.
Baseline ZIP SHA-256
`85b7b310a2d71c06693f7f19117cefe180cc4b3674fa9731609cda236210c9a9`.

The [scope readback](evidence/diagnosis.json) records the exact earlier
canonical `example` and independently read XML sibling boundaries.
The [first results](RESULTS.md) retain the compact recovery and
all required development and preservation outcomes. Overall
acceptance remains held. Both first fresh arms encountered
`publisher_revision_mismatch` before any native run. The packet's
`original_ref` and the archived projector `PIN` differ, while the
volume hash matches. This run stopped there with both first grades
and the original held material intact.

The [checkpoint receipt](evidence/checkpoint.json) hashes the exact
first responses and grades. Approved local `CUSTODY` is
`/workspace/connected-collection-custody/editorial-footnote-scope-01`.
It retains the sealed fresh packet and raw first returns. The
operator and scoring directories were separate. Public score and
readback files expose no fresh selections or expected answers.

### Exact recovery and detached re-score

Use the result branch with the candidate and #165 runtime Git
objects present. Set `DEPS` to the four Pantheon helpers pinned at
`b48bae0313d76e83cc9cf8aa946cc7eca6453cb5`.

```sh
p=evaluation/archival-inspection/editorial-footnote-scope-01
prior=evaluation/archival-inspection/editorial-footnote-transfer-01
work=$(mktemp -d)
python "$prior/archive.py" "$DEPS" "$work/reference"
python "$p/archive.py" "$work/reference/repaired.zip" 14ffb759f543aa31b6b923c0325047a8568e914d "$work/candidate.zip"
printf '%s  %s\n' 23a34c0c02edbb3059f6de7a91786aafac66206a12c3754c96f5a1e9bd99700b "$work/candidate.zip" | sha256sum -c -
tar -xzf "$CUSTODY/first-returns.tar.gz" -C "$work"
mkdir "$work/fresh"
tar -xzf "$CUSTODY/fresh-packet.tar.gz" -C "$work/fresh" operator grade volume.xml
for arm in baseline candidate; do
  if [ "$arm" = baseline ]; then zip="$work/reference/repaired.zip"; else zip="$work/candidate.zip"; fi
  python -m zipfile -e "$zip" "$work/$arm"
  python "$work/$arm/transfer_score.py" "$work/fresh-$arm.json" "$work/fresh/grade/key.json" "$work/fresh/operator" "$work/fresh/volume.xml" "$work/fresh-$arm-rescore.json"
  cmp "$work/fresh-$arm-score.json" "$work/fresh-$arm-rescore.json"
done
```

The commands verify the first scores without re-running the native
reader. A new transfer needs a separately authorized freeze and
pre-run readback that the synthetic source revision agrees with its
projector. Production dispatch remains inactive.
