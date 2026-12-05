# Papers with runnable public evidence

Last reviewed: 2026-12-05.

This dated file set puts Mitchell D. McPhetridge's supplied papers beside their
retained public evidence, source code, original reproduction packages and offline
checks. The same set is published in **B-Tests** and **Combined MPLPB**.

## Start here

Use Python 3.10 or later. No installation, network, model weights, API key or paid
model request is needed for these commands. Extract the complete outer ZIP first.

```sh
python -B verify.py
python -B verify.py --replay
python -B verify.py --software
# Or run all three stages:
python -B verify.py --all
```

The first command checks every delivered file, every source-archive member hash
and ZIP integrity. `--replay` checks the retained B-Tests session outputs, native
execution records, PPC traces and Mnemosyne structural-transfer scores; it also
runs the existing Rejection Without Erasure public-artifact audit. `--software`
runs the pinned sorter regression tests and a new 8,001-byte synthetic code
demonstration. The runner uses temporary extracted copies and prints its report.
It leaves the delivered evidence unchanged and sends **zero model requests**.
Replaying retained scores does not establish independent original execution.

## Read the papers and trace the evidence

- [Supplied paper editions](papers/editions.json) records the four uploaded files
  byte for byte. The working DOCX remains an author-revision draft.
- [Claim-to-evidence guide](EVIDENCE-GUIDE.md) identifies source archives, paths,
  replay coverage and unavailable or private inputs.
- [Exact source inventory](source-manifest.json) binds public repository names,
  full commits, selected paths, ZIP hashes and member hashes.
- [Separate execution archives](external-execution-archives.json) records hashes
  and immutable paths for the large original paraphrase execution/delivery
  archives. Their loose case records and scores are included here. Those full
  archives remain at their existing public repository locations.
- [Public PR records](references/public-pr-records.json) retain the source-linked
  reports for the Shamash change and continuation sequence.

The two additional OOCC review/comparison PDFs are retained public B-Tests papers.
Their acquisition pins and hashes are in [paper editions](papers/editions.json).
Older editions remain in the source snapshot; none is overwritten.

## Provenance and scope

This is a **new assembly dated December 5**, not a recovered original archive.
The supplied *Prompt, Program, and Proof* PDF names
`MPLPB-OOCC-public-reproduction.zip`; that exact historical ZIP was not located.
Mitchell clarified that the 8,001-byte example was a **code change**, with no
separate ZIP. Its code and regression tests are supplied here at PR #189's pin.
The new ASCII demonstration is labelled as new and is not substituted for the
paper's original 7,773-pair input or its private 64-record measurement.

All original failures, labels, scores and provenance retain their original
scope. No historical model attempt, blind packet, judge or held study is rerun.
Private Phrase Eye scores/traces, held Tartarus originals and private source
corpora are excluded. Native OOCC/M6 and the 34-family acceptance roadmap remain
unrun where their retained records say `NOT_RUN`. This package makes available
evidence inspectable; it does not certify every claim in each paper.

Source code and papers retain the terms and attribution of their originating
repositories and original packages. Copying into this file set grants no new
license over third-party papers. Preserve included notices and source pins.
The [shared handoff contract](HANDOFF-CONTRACT.md) applies when relaying work
results; it does not grant additional authority.
