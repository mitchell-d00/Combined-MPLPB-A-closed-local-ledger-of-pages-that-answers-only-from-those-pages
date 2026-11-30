# Betty Note — Editorial Footnote Transfer 01

Last reviewed: 2026-11-30.

Acknowledged the [#164 handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/164#issuecomment-7283256809).
Both complete [runnable archives](ARCHIVES.json) contain #162's exact
native reader and differ in only the pinned mapper bytes. A separate
agent authored and sealed three fresh cases. The primary operator
received the seal, counts and custody location before either arm ran.
The [protocol](PROTOCOL.md) and [freeze](FREEZE.json) record selection,
budgets, exact witness, and required-stage grading. #162's original
held packet remains sealed. Native transfer is pending at this freeze.

## First comparison and stop

Freeze `b6f10905911043e1582f4d06ef9a4d1472afe51a`.
Native `e1a533806c39efd21ecaa291934c88f76c71cd20` in both arms.
Old mapper `cf4364a0e7fbb5f2007582cfaa6e579128e79166`,
ZIP `d907ab7353f15edd0dd43bb6738bf08fcc6b18ddfe6f1da3adf4b7b7a3e71f61`.
Repaired mapper `91c0901d1ee24ea4a1571e25767166b57ac5a0a7`,
ZIP `85b7b310a2d71c06693f7f19117cefe180cc4b3674fa9731609cda236210c9a9`.

[First observed state and acceptance](RESULTS.md). Fresh receipts
improved 0/3 to 3/3, with two exact supported positives and one
correct withhold. The wrapped fresh case stopped on actual old-arm
space divergence and passed exact readback in the repaired arm.
All 12 Document 21 mapping and all 12 native preservation cases
matched in both arms. The overall gate is held at the public compact
case, which bound its note and withheld at pointer verification
in both arms. The frozen grades and raw first responses stand.

The [checkpoint receipt](evidence/checkpoint.json) hashes each first
response and grade, and the archive retaining all first responses.
Approved local `CUSTODY` contains the primary packet, fresh packet
and first-return archive at
`/workspace/connected-collection-custody/editorial-footnote-transfer-01`.
The previous #162 held packet was not opened. Production dispatch
remains inactive.

### Exact recovery and detached re-score

From the pinned result checkout, set `CUSTODY` to the approved
directory above and `DEPS` to the four pinned Pantheon helper files
at `b48bae0313d76e83cc9cf8aa946cc7eca6453cb5`. The public Git
objects named in the two runtime pins must be present.

```sh
p=evaluation/archival-inspection/editorial-footnote-transfer-01
work=$(mktemp -d)
python "$p/archive.py" "$DEPS" "$work/archives"
cmp "$p/ARCHIVES.json" "$work/archives/ARCHIVES.json"
tar -xzf "$CUSTODY/first-returns.tar.gz" -C "$work"
mkdir "$work/fresh"
tar -xzf "$CUSTODY/fresh-packet.tar.gz" -C "$work/fresh"
sm="$work/fresh/operator/source-map.json"
curl -fsSL "$(python -c 'import json,sys; print(json.load(open(sys.argv[1]))["volume_url"])' "$sm")" -o "$work/volume.xml"
for arm in old repaired; do
  python -m zipfile -e "$work/archives/$arm.zip" "$work/build-$arm"
  python "$work/build-$arm/transfer_score.py" "$work/$arm/fresh.json" "$work/fresh/grade/key.json" "$work/fresh/operator" "$work/volume.xml" "$work/$arm/rescore.json"
  cmp "$work/$arm/fresh-score.json" "$work/$arm/rescore.json"
done
```

This command verifies the archived scores without rerunning the
native reader. For a separately authorized replay of either arm,
`transfer_run.py VOLUME OPERATOR NEW_OUTPUT` takes only the
operator directory from the relevant pinned packet. No runtime
repair or new experiment is included in this comparison.
