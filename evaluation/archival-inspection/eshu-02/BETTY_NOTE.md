# Eshu-02 · Select an exact literal witness

Last reviewed: 2026-12-02.

Al Note 0058 at `5fa1d088768cb2fb74a92f16dc7e27c7e6047995` and Eshu-01 at `2469c04d174757575cb6d935c8f7b5487142309e` govern this spin. The comparison froze at `3f226e8cd9ea6aff6b05a3cd52be10d052fbd36f`. Candidate `b34e29bef3c7796e675ea3d92c9fe21ce7777381`.

**Rule.** For an already recognized literal location question, retain existing selection if an exact whole-word witness is present. If absent, prefer one eligible indexed window containing the entire phrase at its canonical body offsets. Fit that window and remaining passages into the same pack. The unchanged verifier owns support and rechecks eligibility, revisions, citations and proof limits.

| Comparison | Exact support | Claim-free controls | Unsupported claims | Execution failures |
| --- | ---: | ---: | ---: | ---: |
| Released Eshu-01, projected citation readback | 3/5 | 3/3 | 0 | 0 in CLI decisions, browser harness retries retained |
| Eshu-02, CLI confirmed | 5/5 | 4/4 | 0 | 0 in corrected replay |
| Eshu-02, normal Chromium | 5/5 | 4/4 | 0 | 0 |
| Separate transfer, released CLI | 0/1 | 2/2 | 0 | 0 |
| Pinned candidate transfer, CLI | 1/1 | 2/2 | 0 | 0 |
| Pinned candidate transfer, Chromium | 1/1 | 2/2 | 0 | 0 |

The initial CLI development returned eight decisions and one clipped-fixture path failure in the harness. The nine cases ran again with the identical reader and corrected path. [First CLI](cli-first.json), [confirmed CLI](cli-validated.json), [browser](browser-first.json) and [harness failures](harness-failures.json) remain separate. Original Eshu-01 grades and the supplementary citation readback remain on [the Eshu-01 pin](../eshu-01/BETTY_NOTE.md).

Two long recoveries used plain text and Markdown with a separate heading above the unsplit body. Both gained one eligible indexed window at offset 13,750 and cited exact source text. The three earlier supported answers and citations, all original withholds, and a clipped-word control were preserved. The pack stays at 12 passages and 8,000 characters. Proof caps stay at 200,000 characters and 1,000 units. Separate preservation runs passed 31 focused and 120 documentary tests.

The candidate archive hash was recomputed from its pushed revision before transfer. ZIP SHA-256 is `3b97362f524de48940cf0157d791ea3fe858a4d78f36a103f14e0b6772cd5d35`. Standalone browser SHA-256 is `7014ed162d3d203eac7b709952143ba4db104c69867c2708a37fb62a8ea677b4`. [Transfer receipt](transfer-receipt.json) records only hashes and counts. The held inputs and first returns are in separate workspace storage. Off-workspace private restoration is unverified. One operator knew the independently worded synthetic packet while implementing and scored it after the pin. Independent review is NOT_RUN. The product draft remains unmerged and undeployed.

## Resume

From the repository root, rebuild and verify the exact candidate archive. Use fresh output paths. The [browser build receipt](browser-build.json) pins the Pyodide distribution. For the public record, check [SHA256SUMS](SHA256SUMS).

```bash
git archive --format=zip --output=/tmp/eshu02.zip b34e29bef3c7796e675ea3d92c9fe21ce7777381 mplpb_answers mplpb_combined mplpb_work tools
PYTHONPATH=. python evaluation/archival-inspection/eshu-02/replay.py cli --cli-zip /tmp/eshu02.zip --out /tmp/eshu02-dev.json
(cd evaluation/archival-inspection/eshu-02 && sha256sum -c SHA256SUMS)
```

Next, Eshu-03 compares recovery of the pinned rule, source revision, first stop and receipt. Selection and proof evidence keep their own pins.
