# Eshu-02 release control · A second eligible owner outside the pack

Last reviewed: 2026-12-02.

**Release verification is held.** The frozen claim-free control failed in CLI and Chromium. Reader code remains pinned to `b34e29bef3c7796e675ea3d92c9fe21ce7777381`. Al's direction was to preserve an exact cited answer when the complete wording has one eligible owner and require a claim-free withhold after a second owner is added outside the ranked pack. The paired fixtures, runner and score froze before execution at `c94a7197a92dffe30a35a66976156cf6d6e7de6f`. All 11 freeze files matched GitHub readback.

| Frozen case | CLI | Chromium | Exact pack and proof readback |
| --- | --- | --- | --- |
| ES2-R-ONE | **Pass.** Supported, one exact claim and citation. | **Pass.** Supported, one exact claim and citation. Opened the cited original. | One eligible owner. The primary witness reached the ranked pack. |
| ES2-R-TWO | **Fail.** `clarify` with one claim and one citation. | **Fail.** **CLARIFICATION NEEDED** with one claim and one citation. | Two indexed, eligible owners. Zero duplicate-source windows in the pack. Native verification detected both owners and withheld completion. |

Both lanes selected two windows covering 4,928 characters. The duplicate's exact wording was present at canonical offsets 15,372–15,421 and its full document was outside those windows. For Chromium, the separate readback reloaded the exact sealed pages from the test collection and reproduced the first Ask's corpus snapshot. It did not make or alter the normal decision. Native proof inspection completed in both cases within existing limits, examining 23,431 characters and 281 units with one owner and 45,620 characters and 635 units with two. No execution errors occurred. The one-owner quote was “The final label reads deep amber press inspection.” at offsets 14,900–14,950.

In the two-owner case `answer_supported` was false and the diagnostic was `documentary_scope_ambiguous`. The verifier found two owners independently of ranking and denied the unique-owner certificate. The composer retained the first owner's textual-occurrence claim and citation when issuing the clarification. That fails the stricter release requirement of zero claims and zero claim citations. The existing [duplicate-owner regression](../../../../tests/test_documentary_text_location.py) checks the supported-answer flag. The new control also grades surviving claims. These are separate outcomes.

The [CLI first returns](cli-first.json), [Chromium first returns](chromium-first.json) and [output hashes](SHA256SUMS) preserve both normal decisions and separate rank/proof readback. The study is public synthetic work performed by one operator. Prior Eshu-02 recoveries, its same-operator transfer and the Eshu-03 missed gate retain their original pins. The held transfer packet was unused in this control. No reader repair, merge or deployment was made. Draft #191 targets `main` for the full existing hosted suite. Existing software checks and this failed release control have separate dispositions.

## Resume

From the repository root, use new output paths and the exact staged native archive and standalone browser bytes in [the freeze](freeze.json). The native archive is reproducible with the Eshu-02 [archive command](../BETTY_NOTE.md#resume). Rebuild the browser from the same candidate using the pinned Pyodide distribution in [its build receipt](../browser-build.json) and check the expected SHA-256 before replay.

```bash
d=evaluation/archival-inspection/eshu-02/release-control
python -B "$d/replay.py" cli --runtime-zip /tmp/eshu02.zip --out /tmp/eshu-release-cli.json
python -B "$d/replay.py" chromium --runtime-zip /tmp/eshu02.zip --browser-html /tmp/eshu02-browser.html --out /tmp/eshu-release-browser.json
(cd "$d" && sha256sum -c FREEZE-SHA256SUMS && sha256sum -c SHA256SUMS)
```

Al's review checkpoint is a confirmed claim-free gating gap at documentary composition after correct ambiguity detection. Keep the first return and the release hold visible regardless of the exact-head CI result.
