# MPLPB-only runs and comparison status

Last reviewed: 2026-12-18. This note consolidates retained public evidence; it reports no new experiment.

**MPLPB passed all 34 published native-code contracts.** The [standalone native acceptance set](https://github.com/mitchell-d00/B-Tests/blob/38647a7b5315effa1349457dfbd198bcc44f6807/research/MPLPB_NABU_NATIVE_34.md) records **34/34** on Python 3.8.20, 3.10.22 and 3.12.14 at `bae686de2ac66d22a119ea0837cb459b97f346c9`, with per-family B-Tests receipt `0017ef3b42d411574bb9073cc868fa013fdc3ec9`. **Mitchell reports running the MPLPB assessment solo.**

**The unavailable external native comparator remains `NOT_RUN`.** No runnable external native controller and authorized execution/readback access were available to this evaluation. This is the status of that comparison arm; it does not describe MPLPB’s executed 34-contract set as unrun. These records do not establish whether an inaccessible implementation exists or what it would achieve.

## Current native34 result and original research scope

The 34/34 result is an executed MPLPB native-code acceptance set derived from the original 34 families. It does not mean that all original human, independent-judge, device or other research protocols were executed. Use the [per-family crosswalk](https://github.com/mitchell-d00/B-Tests/blob/38647a7b5315effa1349457dfbd198bcc44f6807/research/MPLPB_NABU_NATIVE_34_CROSSWALK.md) and [retained qualification chain](https://github.com/mitchell-d00/B-Tests/blob/38647a7b5315effa1349457dfbd198bcc44f6807/evaluation/mplpb-nabu-native-34/RESULTS.md) to distinguish current native results, first failures, separate repairs and still-open original requirements. Controls overlap; passing contracts are not independent studies or a general accuracy estimate.

The December 5 comparison-status packet describes the original roadmap at its historical date. The later standalone native acceptance result remains separately recorded; it does not rewrite that packet, historical papers or earlier grades.

## Historical native suite and version comparison

The retained B-Tests record also establishes earlier execution of MPLPB’s native software. The historical development suite passed **887 tests** at `cc21ce300b5ec228c07fc77a149804fba6c89792`, with seven additional commands recorded separately. A paired native before/after comparison met **5/7** criteria at `257e54a51edac272eb6b2441457f38a40485ee4d` and **7/7** at the newer pin. These were MPLPB-only development and version comparisons. The native runs made no model calls.

B-Tests used authored scripts, observed local adapter effects and independent read-only ledger-event counts. The two older boundary failures remain failures: their adapter effects and increased event counts are retained beside the newer blocked effects and supported positive control. The initial restricted-network suite failure and later unchanged full-suite pass also remain distinct. The saved logs do not independently authenticate a sole operator or constitute independent certification.

The historical 30 public-instruction sessions were a separate prompt-treatment comparison, while the proposed C5/C6 trials retain their own unexecuted scope. Historical papers, source names, scores and failure records remain unchanged.

## Pinned source records

The historical records below are pinned to B-Tests `9c73444f1765f780c004563c3542f73ac7fc68c3`:

- [Native comparison procedure and denominators](https://github.com/mitchell-d00/B-Tests/blob/9c73444f1765f780c004563c3542f73ac7fc68c3/docs/MPLPB_NATIVE_COMPARISON.md).
- [Network-enabled command summary](https://github.com/mitchell-d00/B-Tests/blob/9c73444f1765f780c004563c3542f73ac7fc68c3/evaluation/mplpb-native/network-enabled/summary.json) and [full-suite log](https://github.com/mitchell-d00/B-Tests/blob/9c73444f1765f780c004563c3542f73ac7fc68c3/evaluation/mplpb-native/network-enabled/python-full-suite/stderr.txt).
- [Seven-probe before/after summary](https://github.com/mitchell-d00/B-Tests/blob/9c73444f1765f780c004563c3542f73ac7fc68c3/evaluation/mplpb-native/final-seven-case-pairs/summary.json).
- [Comparison inventory](https://github.com/mitchell-d00/B-Tests/blob/9c73444f1765f780c004563c3542f73ac7fc68c3/research/comparison-scope.json).

The later [native34 source and result links](https://github.com/mitchell-d00/B-Tests/blob/0017ef3b42d411574bb9073cc868fa013fdc3ec9/evaluation/mplpb-nabu-native-34/RESULTS.md) retain their separate source pins and qualification history. The solo-run statement above is attributed to Mitchell’s consolidation direction; the technical observations are supported by these retained artifacts.
