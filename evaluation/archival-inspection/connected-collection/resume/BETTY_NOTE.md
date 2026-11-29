# Betty Note · Connected collection resume

Last reviewed: 2026-11-29.

Applying Al Note [0031](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/c1a6d98e9838aaa68997ba99a778c0c1636f660f/handoff/al-notes/0031-connected-collection-resume.md) at `c1a6d98e9838aaa68997ba99a778c0c1636f660f`. The separately pinned [0030 byte-readback companion](../byte-readback/BETTY_NOTE.md) passed both exact HTML witnesses. It preserves the Note 0028 and 0029 closeout and the original Concordance and Argus boundaries.

[Freeze](FREEZE.json) pairs authored originals with pinned Concordance discovery, a bounded Chronos source view and the unchanged native verifier. Checkpoint files carry the exact investigation snapshot, findings, unresolved obligations, parent, cumulative work and declared next read-only check. A fresh process rereads the snapshot and source witnesses. Use the detached [expectations](expectations.json) only to score saved outputs.

The dedicated interruption stops an owned worker after its durable checkpoint and before native proof. An indeterminate effect marker exercises the refusal to retry. No execution capability is connected. Fixture mutations occur outside investigation dispatch. Foreign receipts, stale corpus membership and exhausted work all withhold. Publisher TEI passage mapping and authentic-source transfer stay separate.

## Resume

Use the same exported dependency directory as the byte phase. Run `PYTHONPATH=. python evaluation/archival-inspection/connected-collection/resume/driver.py --deps EXPORTED --out NEW_DIRECTORY`. The driver launches actual independent first and resume processes and saves their receipts. Run `python evaluation/archival-inspection/connected-collection/resume/score.py NEW_DIRECTORY NEW_SCORE.json` after capture.

## Applied first result

[All nine frozen cases](RESULTS.md) passed, including exact original dependency readback in a new process, ambiguous target, same-visible supersession, withdrawal, suggestion-only evidence, conflicting and missing date evidence, real interruption, and budget exhaustion. The positive reproduced both exact byte witnesses and the native relationship. Both sides of the checkpoint kept delivery, reading, agreement and execution unresolved. Zero unsupported completions and zero executor attempts were scored.

The exact resume worker command is:

```sh
PYTHONPATH=. python evaluation/archival-inspection/connected-collection/resume/session.py \
  --phase resume --case CC-positive --work "$WORK/CC-positive" --deps "$EXPORTED" \
  --parent "$(sha256sum "$WORK/CC-positive/checkpoint.json" | cut -d' ' -f1)"
```

Run it against an incomplete first-only checkpoint at the same ledger path. It will not overwrite a previously recorded resume. Use the full driver in a new directory to create a new baseline and fresh-process comparison at a new path. Run the detached scorer on extracted first returns for custody verification without rerunning any worker. The [checksum inventory](EVIDENCE-SHA256SUMS) and [0030 receipt](../byte-readback/evidence/first.json) preserve the original gate. Notes 0028–0029, authentic-source transfer, Argus fresh and production remain separately scoped.

## Dependency revalidation checkpoint

The worker now checks [released and adapter file hashes](DEPENDENCIES.json) and binds the active dependency identity in its checkpoint. The [follow-up replay](evidence/dependency-reverified-score.json) again matched 9/9. A byte-only change to the exported navigation adapter withheld before a second native call even though the eligible snapshot remained identical. The first output archive remains separately pinned. No change to the resume command or production runtime.

## Ordered merge checkpoint

PR #149 merged first at `7d63e55f2ccee84a98277b7ccf11d0cfa666b318`.
Its twelve exact-head checks passed. Local original-byte replay reproduced
the first receipt byte for byte. The merged tree matched the checked head,
and all 21 changed paths passed public readback on both pins.

PR #150 now targets main. Its remaining diff carries only the connected
lab implementation, retained outputs and lab documentation. The exact
head requires hosted checks, remote byte readback and clean-checkout
reproduction of both archived scores and the first-to-resume comparison.
The resume commands above apply unchanged.

The separate [authentic freeze](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/8c570059e50af341f5c1a69ef745090fed5c303c/evaluation/archival-inspection/concordance-authentic-01/FREEZE.json)
missed its discovery threshold. Released ranking found 6/6 exact witnesses;
hints off and on each found 3/6 with zero hint entries. All nine native
executions withheld without claims. The separate synthetic late-duplicate
replay withheld in flight and again on a fresh read with two eligible
targets. Authentic transfer stays open. The flat reader, the sealed #147
fresh packet, and inactive production dispatch retain their original scope.
