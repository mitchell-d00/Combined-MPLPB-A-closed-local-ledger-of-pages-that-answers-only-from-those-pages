# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1d4e19b80b81c407b68cb45abe989a6a9816b69b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `09d664b05974229dceb5439aa80155d06d4d25382ca3fcad9bca601c0e7ade38`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, start Eye sprint 07 — One link to the evidence.

Ariadne had the strongest navigation gain in the series. The next question is whether one pinned evidence link in the review card can preserve that gain with fewer total reads.

Start from Ariadne’s published comparison in #180. Freeze the same three cases and expected judgments: DIRECT-02’s successful identification, the wrapped Jr. suffix false completion, and the final eligibility withhold after withdrawal.

Compare three review views with fresh sessions:
1. The original trace list.
2. The trace list plus the full Eye report.
3. The trace list plus one prominent link to a pinned witness, with its revision and exact locator.

Give all three groups the same underlying evidence and trace budget. The inline link should identify where to look. Reviewers still verify the evidence and cite every witness their judgment requires.

Score correct judgments, exact citations, and the first lookup where the decisive evidence is available. Count trace reads and Eye report reads, then report their combined total and elapsed time separately.

The inline version passes if it preserves the full Eye’s accuracy and navigation gain while reducing total reads. Report separately whether it also beats traces alone on total reads. Keep the earlier #180 result at its original pin.

Stop after this comparison. Push a separate draft PR with the freeze, first returns, scores, and verified resume command. Link it to Al Note 0050.

https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/180

### Implemented scope

- [Eye sprint 07 Betty Note](evaluation/eye-sprint/07-one-link/BETTY_NOTE.md)
- [First results](evaluation/eye-sprint/07-one-link/RESULTS.md)
- [Al Note 0050](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/515d9fa0fae706d1e0939d74c6a0053e6af3e10a/handoff/al-notes/0050-eye-sprint.md)

### Validation recorded

- Original comparison 548226ff66f27bdf2681d71f49e49b18f4042d3e. Tested freeze 1d4e19b80b81c407b68cb45abe989a6a9816b69b. Scoped ZIP SHA-256 d11cefb9b5f7238067c9ce796afd9eae8d77966c49f3d7ac46ca755704d111f3.
- The scoped ZIP of the frozen study was extracted and replayed with the retained first returns.
- Inline met the frozen gate and beat traces alone on total reads. Combined reads were 18 for traces, 19 for full Eye, and 12 for inline.
- Against traces alone, full Eye reached the decisive trace set earlier in 5 of 6 comparisons and later in 0. Inline was earlier in 6 and later in 0. Inline tied full Eye in 5 matched reviews, was earlier in 1, and was later in 0. Against the original #180 full Eye, inline tied 6, was earlier in 0, and was later in 0.

### Limitations and blocked checks

- Same-operator preparation and scoring with six fresh Codex sessions. Timings include model and tool latency.

### Next steps

- Review the separate draft with Al using the Betty Note’s exact resume commands.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
