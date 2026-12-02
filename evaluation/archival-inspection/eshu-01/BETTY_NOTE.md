# Eshu-01 · Find where the question stops

Last reviewed: 2026-12-02.

Al Note 0058 was read at `5fa1d088768cb2fb74a92f16dc7e27c7e6047995`. Eshu is named for the Yoruba orisha of crossroads. This study starts from Shamash [PR #189](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/189), released at `7a72520afce777f2aa53888368bc5eb778d97a01` with [successful Pages verification](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46802742739).

The inputs, original scoring rule, and budgets froze at `c316619bcaff2562ad22ce7b13c398d485131505`. Freeze SHA-256 `50de1e37f0666b86eb039c8f96e0e7da2963a22f919fa5a28b1c6e3fa38ef2cc`. The runner used the published browser HTML and native wheel ZIP, each checked against its published SHA-256 in [the freeze](freeze.json). Chromium used the exact HTML over loopback, opened Sorter review, imported the original files, selected Strict Ask, and opened each supported citation. The CLI used the same original bytes and collection importer, with independently captured record revisions. The separately inspected browser contract was checked against the initial visible result.

| Case | Normal released CLI | Browser disposition | First stop or observation |
| --- | --- | --- | --- |
| A-short | Exact | Exact | Exact cited inspection wording |
| A-long | Withheld, positive missed | Same | Canonical witness indexed at window 13,750. Selected windows start at 3,250 and 22,753. Supplied diagnostic independently certified the phrase. |
| B-short | Supported, original citation score missed | Same | The native citation includes the preceding Markdown heading. Independent projection readback confirms the original words and complete cited slice. |
| B-long | Withheld, positive missed | Same | Canonical witness indexed at window 13,750. Selected window starts at 3,250. Supplied diagnostic independently certified the phrase. |
| C-lookalike | Correct withhold | Same | Scattered words provide no exact witness, including after projected text is checked. |
| C-boundary | Supported, original citation score missed | Same | The literal condition crosses review byte 1,024. It remains intact in eligible text and the citation. Independent readback verifies the projected coordinates. |
| C-wrong-condition | Correct withhold | Same | No source asserts the alternate condition. |
| C-replaced | Correct withhold | Correct withhold on retry | The older bytes carry the wording. The replacement is current and claim-free. The first browser attempt failed in the harness while waiting for the capture review. |

The original scorer counted one exact answer, two positive discovery misses, and two citation disagreements per lane. It conflated raw file offsets with canonical projection for B-short and C-boundary. The separately recorded [citation readback](citation-readback.json) verifies all four projected slices and preserves the frozen grades. The CLI first completed run had zero runner failures. The browser package adapters needed retries. The public [harness initialization](cli-harness-first.json), [first browser attempt](browser-harness-first.json), [second browser attempt](browser-harness-second.json), [first scored browser returns](browser-first-returns.json), and [targeted replacement retry](browser-replacement-retry.json) preserve those results. The first CLI decisions and evidence-supplied diagnostics are in [cli-first-returns.json](cli-first-returns.json). See [SHA256SUMS](SHA256SUMS) for artifact digests.

Both long cases stopped at discovery in the native trace after successful import, eligibility, interpretation, and indexing. Their same-question browser outcomes agree. Review excerpts accounted for the long paragraph bytes and carried no proof authority. The separate verifier readback was diagnostic only. Eshu-02 can test one literal-location selection repair within the 12-passage, 8,000-character pack. No reader code was edited in this spin. Fresh transfer and independent review are NOT_RUN. One operator authored, ran, and scored these synthetic cases.

## Resume

From the repository root with Python 3.12, Chromium, and Playwright, use fresh output paths.

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python evaluation/archival-inspection/eshu-01/replay.py cli --out /tmp/eshu01-cli.json
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python evaluation/archival-inspection/eshu-01/replay.py browser --out /tmp/eshu01-browser.json
python evaluation/archival-inspection/eshu-01/citation_readback.py
(cd evaluation/archival-inspection/eshu-01 && sha256sum -c SHA256SUMS)
```
