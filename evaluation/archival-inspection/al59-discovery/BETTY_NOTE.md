# Al Note 0059 · Unfamiliar-cue discovery

Last reviewed: 2026-12-02.

Spin 1 is closed on the first measured result. The archive is 317 public Markdown records and 1,615,034 bytes at `a13da6d14cfa996d16e8625f649b335af4211f5a`. [The inventory](archive.json) pins every authorized record to its Git blob and size, including the README and navigation pages. The README SHA-256 is `2e1d74d594a91dda4911dc2ff92a9210381ab77ce9b403638ac33a9ac6357748`. Reviewers navigated only these frozen bytes. Live Nabu and Outside's ongoing edits were outside the packet.

## Calibration and freeze

Betty followed the pinned Argus result through the Gremlin relationship to JANUS-001. The first report records functional parity and a missed efficiency gate. The follow-on path is proposed. The earlier held fresh packet remains NOT_RUN. [Three pinned reads and content hashes](calibration.json). Neither that known route nor the paper's 22-check audit counts toward the unfamiliar-cue score.

The [packet](packet.json), archive, gateway, scorer and evaluator-key digest froze at `a87aa5af450d4bdbddc8cc64ccf4b3900e282026` before reviewer access. A separate preparer wrote the cues and verified all ten key witnesses. Two fresh AI sessions got opposite case orders, a twelve-attempt budget per case, and no answer key or target identifiers in the cues. Reviewer instructions limited access to the pinned gateway. The shared Cloud workspace provides role separation by procedure. Human and independently administered review are NOT_RUN.

## First results

| Case | Offered opportunities | Exact hit or disposition |
| --- | ---: | --- |
| D01, near distractor | 2 | 2 exact targets and verified dispositions |
| D02, hosted recovery record | 2 | 2 exact targets. Neither citation set covered all three frozen witnesses. |
| D03, shipping decision | 2 | 2 exact targets and verified dispositions |
| D04, ambiguous cue | 2 | 2 withholds. Each cited one of the frozen alternatives and a different record. Neither met the frozen two-alternative evidence rule. |
| D05, absent target | 2 | 2 justified bounded withholds |

**6/6 exact positive record and revision hits, 4/6 verified positive dispositions, 0 false matches, and 2/4 justified control withholds.** All four controls withheld. Both D02 answers named the measured 10/10 result and scoped recovery, but their cited ranges omitted the line establishing transfer of the exact archive revision. D04 shows uncertainty about identity even when the frozen evidence set is incomplete. Its first grade stands.

The first ten attempts used **45 lookups** including **18 successful pinned record opens**, **26 searches**, and **one failed record open**. Five operations failed to produce requested evidence, including four no-hit searches. There were zero repeated reads and zero budget stops. The gateway returned 177,782 payload bytes. Summed elapsed time per review case was 289.3 seconds and gateway dispatch was 0.67 seconds. The reviewers ran concurrently. Payload counts exclude tool message framing and storage I/O.

## Resume and verify

From a checkout of this draft, run the same pinned archive and gateway. A completed assignment has no remaining cases. Reproduction of the frozen grades requires the separately held key with the hash recorded in the packet.

```bash
d=evaluation/archival-inspection/al59-discovery
(cd "$d" && sha256sum -c FREEZE-SHA256SUMS && sha256sum -c FIRST-SHA256SUMS)
python -B "$d/gateway.py" . "$d" r1 start
python -B "$d/score.py" . "$d" /path/to/approved/spin1-key.json
```

[Row scores](first-score.json) and [first returns and operation traces](logs/) preserve each case. The next experiment measures recovery cost on a separately frozen archival packet.
