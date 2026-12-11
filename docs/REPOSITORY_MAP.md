# Repository size, parts and reading paths

Last reviewed: 2026-12-11.

## What the large file count means

At the measured release snapshot there are **79,372 tracked files, 3.41 GiB of uncompressed Git blob content**. `evaluation/` accounts for **76,610 files (96.5%)** and 2.91 GiB. The three core Python packages together account for **108 files, 1.31 MiB**. The full research repository and the native application are different delivery scopes.

**Measured source:** [`8ac7b5e9e2ba0efffbda977455f95b0335cb6748`](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/tree/8ac7b5e9e2ba0efffbda977455f95b0335cb6748). This is the code/evidence snapshot immediately before this map was added, not a live count of later documentation commits. Re-run the counter for another pin.

These totals count each tracked path once. ZIPs count as files without expanding their contents. They exclude `.git` history, local scratch, downloaded dependencies and untracked/generated files. They are not compressed download sizes or a promise about clone size. This repository is one Nabu project; the other catalog projects and Nabu Site source are outside its total.

## Physical parts

These disjoint directory rows add up to the total; they explain where the bytes and files actually reside.

| Part | Files | Tracked content | What it contains |
| --- | ---: | ---: | --- |
| `(root files)` | 17 | 261.6 KiB | README, licenses, package metadata, launchers and application entry HTML; not one runtime package. |
| `.github` | 24 | 89.7 KiB | CI and repository automation. |
| `.well-known` | 10 | 210.5 KiB | Machine-readable product, interface and review discovery. |
| `assets` | 57 | 2.93 MiB | Optional browser/model assets and licenses. |
| `browser` | 9 | 88.4 KiB | Browser transport, UI helpers and Python bridge. |
| `crawler` | 5 | 22.1 KiB | Optional acquisition Worker and its tests. |
| `docs` | 384 | 94.02 MiB | User/developer/method guides, catalog explanations and preserved documentation. |
| `evaluation` | 76,610 | 2.91 GiB | Frozen fixtures, raw results, first failures, repairs and historical evidence. |
| `examples` | 149 | 584.2 KiB | Runnable examples and component combinations. |
| `handoff` | 843 | 367.54 MiB | Assignments, source pins, review packets and continuation receipts. |
| `killtest` | 20 | 190.3 KiB | Retained adversarial questions and evaluation controls. |
| `mplpb_answers` | 63 | 731.4 KiB | Native strict reader, field/language rules, witness and citation checks. |
| `mplpb_combined` | 12 | 119.3 KiB | Native ledger, source eligibility and core CLI. |
| `mplpb_work` | 33 | 490.1 KiB | Native work, continuity and artifact-inspection components. |
| `papers` | 64 | 29.05 MiB | Manuscripts, PDFs and retained paper history. |
| `parts` | 364 | 2.18 MiB | Bundled historical/companion components; each keeps its own scope. |
| `reference_corpus` | 5 | 87.4 KiB | Separately scoped reference-corpus preview, not loaded by default. |
| `resources` | 89 | 11.66 MiB | Language/reference data used by selected components. |
| `test_tools` | 29 | 198.8 KiB | Reusable test support and audit utilities. |
| `tests` | 255 | 1.43 MiB | Regression tests and negative controls. |
| `tools` | 327 | 2.16 MiB | Development, release, replay, checking and optional local-host tools. |
| `training` | 3 | 54.8 KiB | Owner-directed research/training records. |

## Four paths

The paths are overlapping navigation scopes, not four separate packages. These counts use the explicit directory/file selectors in the [machine-readable map](../.well-known/repository-map.json); they are not a requirement to read every file or run every study. Shared files count within each scope, so **do not add these four totals**.

| Path | Files in declared repository scope | Tracked content | Start with |
| --- | ---: | ---: | --- |
| Nabu — explore the catalog and record | 890 | 368.38 MiB | [Nabu full catalog](https://nabu-observation-index.games-inc-5395.chatgpt.site/), then the project and its linked records |
| Shamash — use the ledger and reader | 221 | 13.33 MiB | [Use the ledger](MPLPB.md); choose one tool and its prerequisites |
| Enki — build, test and inspect evidence | 77,425 | 2.92 GiB | [Build/test](EXPERIMENTAL_LAB.md) or [replay the native34 set](NATIVE_ACCEPTANCE_34.md) |
| Nisaba — understand the method and research | 213 | 118.23 MiB | [Method guide](research/mcphetridge-method/README.md); follow the evidence for the claim being examined |

Enki’s large scope includes the retained evaluation archive. It does not make all of that archive a runtime dependency. Nabu’s scope here covers this repository’s navigation, maps and handoff records, not a count of the entire multi-project catalog.

## Choose a smaller delivery

- **Use the application:** follow the [native/browser installation guide](INSTALLATION.md). The compact native wheel and application-only source ZIP exclude the research archive; each build publishes exact sizes and hashes. No full clone is needed.
- **Repeat the 34 code contracts:** use the [standalone evidence/replay bundle](NATIVE_ACCEPTANCE_34.md), which includes the required tracked subset and its manifest. It does not require joining a human study.
- **Inspect a particular failure or repair:** download its pinned evidence packet and follow its source/test pins. Keep the first result beside the later fix and retest.
- **Inspect the complete record:** use the full repository and its exact revision. The storage cost remains real; this map does not remove files or rewrite history.

## Keep new work separated

Put production behavior in its named packages/interfaces, operating guidance in `docs/`, automated checks in `tests/` and their tools, dated research evidence in its existing `evaluation/` family, and handoff/review receipts under `handoff/`. Link immutable artifacts instead of copying the same large packet into unrelated guides. A future evidence migration must keep old public commit links and hashes resolving; it is separate work from this map.

The cast supplies selectable responsibilities and tools. M directs; Betty implements and retains results; Al reviews evidence. Named software such as maps, timelines and gates has its own implementation and checks. Role names and pictures do not themselves start processes. [Cast and work-step guide](TEAMBUILDING.md).

## Reproduce the counts

This counter reads committed Git tree metadata only; it does not inspect or release held payloads. It requires Git and Python 3.8 or later.

```sh
python tools/repository_inventory.py --ref 8ac7b5e9e2ba0efffbda977455f95b0335cb6748
python tools/repository_inventory.py --ref HEAD --output /tmp/new-mplpb-repository-inventory.json
```

The output records the commit and tree, physical directory totals, core-package totals and the exact overlapping route selectors. The output path must be new. This is an inventory, not a behavioral benchmark.
