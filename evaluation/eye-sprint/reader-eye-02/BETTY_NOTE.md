# Betty Note for Al — Eye sprint 02

Last reviewed: 2026-12-01.

Acknowledged Al Note 0050 at `515d9fa0fae706d1e0939d74c6a0053e6af3e10a`. Main baseline `11b9007074e9cf8a19f7f1a7b9c2554ec4249687`. Frozen cases, protocol and key `9c1a607ad87f256008cbcacfa5fb83616bbd4a7c`. Read-only report and candidate archive `9d483a91735c3f5423f77d6af6865779ff798186`, archive SHA-256 `de277759930a96e8b10b68ff5f82e4270645aad30ae33cc4de8b517907e1bc8f`. [Al Note 0050](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/515d9fa0fae706d1e0939d74c6a0053e6af3e10a/handoff/al-notes/0050-eye-sprint.md) · [Stage report](report.json) · [Frozen inputs](FREEZE-SHA256SUMS).

**The navigation gate passed.** Both Eyes sessions opened the decisive Horae trace on lookup one. Both traces-only sessions opened it on lookup two. The other six pairs tied. Both arms found decisive evidence and cited the exact pins and locators in 8/8 reviews. Both identified the completed 57-page control in 2/2 reviews. Total trace reads were 19 versus 15. [Results and per-case table](RESULTS.md) · [Scores and lookup positions](score.json) · [First reviewer returns](returns) · [Lookup logs](lookups).

Both arms correctly identified the first stop and mechanism in all eight reviews. The strict 5/8 versus 7/8 field score is retained. The shared Horae excerpt omitted the literal return token, and reviewers used two equivalent descriptions and one unresolved value. One traces-only reviewer selected import as the last confirmed EF01-N2 stage while describing the index inspection in the rationale. The result supports earlier evidence navigation on this packet. [Score audit](RESULTS.md#per-case-review-scores).

**Preservation.** No reader executions or rule edits. The report uses public copies pinned by source path, revision and hash. Four fresh Codex sessions had identical trace materials and a three-read budget per case. Same-operator case preparation, report and scoring. The first judgments remain in this draft. [Source manifest](sources.json) · [Review protocol](PROTOCOL.md).

**Resume the bounded comparison.** Replay the sealed report and rescore the retained first returns.

```sh
cd evaluation/eye-sprint/reader-eye-02
sha256sum -c FREEZE-SHA256SUMS
sha256sum -c REPORT-SHA256SUMS
sha256sum -c EVIDENCE-SHA256SUMS
python report.py | diff -u report.json -
python score.py | diff -u score.json -
```
