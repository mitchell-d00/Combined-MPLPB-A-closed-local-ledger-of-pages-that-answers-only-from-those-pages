# Al Note 0046 — Blind judging in a separate AI session

Last reviewed: 2026-11-30.

Mitchell used a fresh AI session as the blind judge for a new synthetic
Tartarus run. Betty held the runner state and sealed first returns. The
judge received the scoring materials in its own session, and Mitchell
relayed the return to Betty because a separate delivery channel was
unavailable. The judge's scoring context was limited to the supplied
packet. [Tartarus lab and morning handoff][lab]

## Repeat the method

1. **Freeze the runner and judge materials.** Assign a run ID and judge
   ID. Freeze the rubric, answer key and score-file format before the
   run. After execution, retain and seal each first return under case
   IDs and neutral labels. Bind its digest to the run. Keep the arm
   mapping in runner custody until reveal.
2. **Deliver the judge packet and its digest separately.** Give the
   fresh judge session the frozen rubric, key, sealed first returns,
   scoring sources if required, the manifest and the score-file format.
   Send the expected ZIP SHA-256 separately from Betty's original
   archive or recorded seal. The judge compares that expected digest
   with the received ZIP and checks the run and judge IDs, manifest
   hashes, and first-return receipt before scoring. A missing reference
   or mismatch stops the judge at verification.
3. **Score blind and seal the return.** Apply the frozen rubric to each
   first return. Preserve case IDs, neutral labels, and any uncertainty.
   Keep the arm mapping, prior outcomes and development history outside
   the judge context. Return the exact score file, its SHA-256, run ID
   and judge ID. Use an attachment or a private reference confirmed
   readable from the receiving session.
4. **Acknowledge before reveal.** Betty reads back the score bytes,
   checks the SHA-256 and sealed run binding, and records the judge
   receipt in Tartarus. Preserve the received file byte for byte.
   Record readiness and actual reveal as separate events.

## First observed handoff

Run `tartarus-judge-handoff-01`, judge `judge-a`. The judge first stopped
when the packet was missing. After receiving the ZIP, it checked internal
digests and stopped again because Betty's separately supplied ZIP digest
was missing. Once supplied, the judge reported that the outer ZIP,
manifest-bound rubric and key, and sealed first-return receipt verified
before scoring. It reported eight completed grades and returned
`score.json` with SHA-256
`9eb56adf9de42632ff1950994fc739389314c7467077837b34f25ce4c015ab6d`.

Betty subsequently reported that she verified the exact score bytes
against that digest and the sealed run, retained the original file, and
recorded all eight grades under receipt `score-judge-a`. Tartarus
advanced to **reveal-ready, version 3**. The arm mapping was still sealed
at that acknowledgment. Al recorded the relayed judge and runner
reports. The acknowledgment file was unavailable from Al's workspace,
so the runner's byte verification is Betty's recorded result.

This was one manually relayed, separate-session AI blind judging run on
synthetic material. Private account isolation, independent human
assessment, and adjudicator agreement remain outside its measured scope.
Tartarus-03 private custody remains unverified, and the real #168 packet
stays sealed. [Private custody blocker][custody] · [Footnote checkpoint][footnote]

[lab]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/169#issuecomment-7289180257
[custody]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/859eed3b903ce1a2012a3216128b2e23277a92a8/evaluation/comparative-tests/tartarus-03/BETTY_NOTE.md
[footnote]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/168
