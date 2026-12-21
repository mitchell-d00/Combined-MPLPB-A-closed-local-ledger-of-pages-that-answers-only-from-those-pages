# Repository size, parts and reading paths

Last reviewed: 2026-12-21.

## Pinned counts, with separate scopes

This count measures **79,962 tracked files** and **3.46 GiB of Git blob content** at [`3fd43f03133ceb9a384c39c4e5a93a6bace3d31c`](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/tree/3fd43f03133ceb9a384c39c4e5a93a6bace3d31c). The core Python packages account for **108 files**, 1.31 MiB. The research/evidence repository and a selected runtime distribution have different sizes.

[Current count JSON](repository-inventory-2026-12-21.json) · [Retained December 11 count JSON](repository-inventory-2026-12-11.json). This is a fixed source snapshot before this documentation update, not a live total of later commits.

Tracked Git blob paths and blob bytes; archives count once without expansion; excludes Git history, untracked/generated local files and external Nabu projects.

The separate operator cleanup counted 869 local workspace paths, including local copies and Git data where present. It recovered 3,901,771,776 bytes of volume space. Those local measurements are separate from this tracked-repository count; [read the scoped public cleanup receipt](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/bf28d1dd68e4ce85bb92f768b13ad011b1715855/docs/testing/workspace-continuity-20261221/README.md).

## Physical parts

| Path | Files | Tracked content | Function |
| --- | ---: | ---: | --- |
| `(root files)` | 18 | 269.75 KiB | README, licenses, package metadata, launchers and application entry HTML; not one runtime package. |
| `.github` | 24 | 92.03 KiB | CI and repository automation. |
| `.well-known` | 12 | 232.65 KiB | Machine-readable product, interface and review discovery. |
| `assets` | 57 | 2.93 MiB | Optional browser/model assets and licenses. |
| `browser` | 9 | 88.36 KiB | Browser transport, UI helpers and Python bridge. |
| `crawler` | 5 | 22.08 KiB | Optional acquisition Worker and its tests. |
| `docs` | 455 | 104.02 MiB | User/developer/method guides, catalog explanations and preserved documentation. |
| `evaluation` | 77,042 | 2.92 GiB | Frozen fixtures, raw results, first failures, repairs and historical evidence. |
| `examples` | 149 | 584.23 KiB | Runnable examples and component combinations. |
| `handoff` | 892 | 393.87 MiB | Assignments, source pins, review packets and continuation receipts. |
| `killtest` | 20 | 190.25 KiB | Retained adversarial questions and evaluation controls. |
| `legal` | 1 | 2.45 KiB | Preserved prior-license notice. |
| `mplpb_answers` | 63 | 732.97 KiB | Native strict reader, field/language rules, witness and citation checks. |
| `mplpb_combined` | 12 | 119.30 KiB | Native ledger, source eligibility and core CLI. |
| `mplpb_work` | 33 | 490.06 KiB | Native work, continuity and artifact-inspection components. |
| `papers` | 77 | 34.70 MiB | Manuscripts, PDFs and retained paper history. |
| `parts` | 364 | 2.18 MiB | Bundled historical/companion components; each keeps its own scope. |
| `reference_corpus` | 5 | 87.39 KiB | Separately scoped reference-corpus preview, not loaded by default. |
| `resources` | 89 | 11.66 MiB | Language/reference data used by selected components. |
| `test_tools` | 29 | 198.76 KiB | Reusable test support and audit utilities. |
| `tests` | 262 | 1.46 MiB | Regression tests and negative controls. |
| `tools` | 341 | 2.26 MiB | Development, release, replay, checking and optional local-host tools. |
| `training` | 3 | 54.80 KiB | Owner-directed research/training records. |

## Audience paths

Explicit scope selectors, not required reading lists or separate packages. Routes overlap; never add route totals.

| Path | Files | Tracked content | Entry |
| --- | ---: | ---: | --- |
| Nabu — explore the catalog and record | 942 | 394.76 MiB | `https://nabu-observation-index.games-inc-5395.chatgpt.site/` |
| Shamash — use the ledger and reader | 222 | 13.35 MiB | `docs/MPLPB.md` |
| Enki — build, test and inspect evidence | 77,879 | 2.92 GiB | `docs/EXPERIMENTAL_LAB.md` |
| Nisaba — understand the method and research | 231 | 123.98 MiB | `docs/research/mcphetridge-method/README.md` |

Routes overlap; use the disjoint physical-part table for totals. These are navigation scopes, not separate installations or required reading lists.

## Reproduce a new count

```sh
python -B -m tools.repository_inventory --ref 3fd43f03133ceb9a384c39c4e5a93a6bace3d31c --output new-repository-count.json
```

The output path must be new. The tool reads Git tree metadata, counts ZIPs once and never expands them. It does not inspect private/held payload contents. Browser assets, optional reference data and historical packets retain their own runtime/custody requirements.

[Choose a delivery](INSTALLATION.md) · [Package architecture](PACKAGE_GUIDE.md) · [Current evidence](RESEARCH_OVERVIEW.md) · [Nabu count page](https://nabu-observation-index.games-inc-5395.chatgpt.site/repository-map/).
