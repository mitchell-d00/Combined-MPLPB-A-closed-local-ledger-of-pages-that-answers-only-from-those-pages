# Editorial Footnote Provenance 01 — public preflight

2026-11-30. Initial checkpoint `bb373507bc1ee5ad496d495a6638f990f54209cd`.
[Prospective freeze](FREEZE.json) `63da85eeeb30243c6f4751ebc086b153c7aadeb2`.
Preparation fix `77095ed2457d8eb1ce3a710d5b093babcf272ca6`.
The [first mapper responses](evidence/baseline.json) were recorded
before the preparation edit.

| Synthetic input | Unchanged mapper | Preparation preflight |
| --- | --- | --- |
| Matching original and stock revision | Exact selected note | Verified original slices and exact UTF-8 |
| Fixture revision in publisher field | `publisher_revision_mismatch` | `publisher_revision_mismatch` before native |
| Changed XML comment byte | `original_revision_mismatch` | `volume_sha256_mismatch` before native |

The reproduction replaced the projector compatibility revision with a
synthetic fixture revision. The generated corpus then copied that value
into `original_ref` even though XML and visible text matched. The mapper
compared it with the exact stock `PIN` and correctly refused it.
Preparation now derives `original_ref` from the archived projector.
Synthetic identity stays in its URN and independent volume SHA-256.
The preflight checks the independent archive and volume pins, raw
fragment bindings and complete stock projection before sealing or running.

The rebuilt source map, corpus and original slices matched the frozen
stock bytes. The unchanged trusted importer and #167 reader yielded
one independently checked note receipt and exact pointer and heading
citations. See the [native score](evidence/matching-native-score.json)
and [first response hashes](evidence/checkpoint.json).

Fresh transfer is **NOT_RUN**. #167's first results and the older held
packets remain on their original pins. The authorized temporary
private GitLab destination still needs authenticated access and
verified off-workspace readback before any fresh packet opens.
