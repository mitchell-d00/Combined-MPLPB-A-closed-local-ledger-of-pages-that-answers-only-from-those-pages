# Repository map and December11 documentation review

Last reviewed: 2026-12-11.

Mitchell asked whether README/product/cast documentation had kept up, then requested repository size, component roles and file counts for the paths. He noted that78k-plus files impose a real cost unless kept clean and separated.

Measured source: `8ac7b5e9e2ba0efffbda977455f95b0335cb6748`, tree `9d8af0e959d4da092ee223a1e0830189effa0fc9`. Total79372tracked blobs /3663963791bytes. Evaluation76610files /3124976449bytes. Core packages108files /1372897bytes. These are stored-file bytes, not ZIP-expanded contents, compressed Git history, clone/download size or full Nabu catalog totals.

The map explicitly defines overlapping repository scopes: Nabu890files; Shamash221; Enki77425; Nisaba213. The selectors are published in JSON and the counter; totals must not be added across paths. Counts are not required reading or completeness/correctness scores. Physical directory rows are disjoint and sum exactly to the snapshot totals.

README retains its product definition, Nabu-first order, unchanged quickstart and179lines, with a count link per path. The public description, integrated overview and TeamBuilding now make the reusable pattern, optional cast and distinct executable components explicit. CURRENT_STATUS now marks280shipped and retains its strict87/96 failure beside the separately approved96/96 record verification. Earlier historical reports and study holds are unchanged.

The metadata-only counter reads Git tree entries without opening held payloads or archive members. Its two fixture tests passed onPython3.8.20 and3.12; they check exact binary/path byte counts, pinned-tree independence from dirty/untracked files, and overlapping scopes. The generated map was independently compared with the source pin and disjoint sums. Documentation/status/infrastructure checks passed before publication; generated handoff is checked separately.

Nabu Site source work uses the same count snapshot. Local build exposes visible path counts, a repository-map page/JSON and Nabu.repositoryMap(); paths and cast put Nabu first.18existing Site checks and cross-surface assertions passed; historical turns.json was not changed. Managed browser QA was unavailable, so no browser/screenshot result is claimed. Site source/publication and GitHub exact-head CI are recorded separately after they actually complete.

No native reader, ledger, gate, frozen corpus, comparator or answer contract changed. No files were moved or deleted. The full research clone remains large. Smaller existing application and native34 replay deliveries are linked; an evidence migration or history rewrite is not part of this documentation update.
