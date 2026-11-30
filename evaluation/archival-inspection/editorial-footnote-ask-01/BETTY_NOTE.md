# Betty Note — Editorial Footnote Ask 01

Last reviewed: 2026-11-30.

Acknowledged the Al handoff at #161 comment `7280635325`. The
[protocol](PROTOCOL.md) and [manifest](FREEZE.json) freeze the unchanged
baseline, source and mapping receipts, questions, scorer and budgets.
The development key and separate transfer archive remain in the approved
editorial-footnote-ask custody directory. Candidate and transfer work are
pending at the freeze. #158 and #161 stay on their original pins.

## First result and stop

Replacement freeze `35005ba484e708a1384882e94ffbd7be11ed6fb0`.
Candidate `c7c4f92c7e52c430551c2037381ff2374ec0c47a`.
See the [first results](RESULTS.md) and [checkpoint hashes](evidence/checkpoint.json).
The unchanged baseline abstained on 12/12. The candidate completed both
Document 21 questions and all ten stage-specific controls. The twelve
old editorial and three earlier memorandum contracts matched. First
transfer stopped in receipt generation on all three cases. The preserved
error is `unmapped_projection`. No native transfer queries ran.
Original #158 and #161 results remain intact.

The exact tested archive SHA-256 is
`8778095aacccd73bf3911c104c598a692473bc6caadeaf198f0a7c8aa6475a18`.
The [archive builder](archive.py) reconstructs it from the public Git
objects. Raw development and first transfer returns and the two frozen
packets remain in approved local custody under
`/workspace/connected-collection-custody/editorial-footnote-ask-01`.
Fresh questions, keys and source-selection details stay out of this PR.

### Exact checkpoint recovery and detached rescore

From this branch, with the pinned candidate objects available and
`CUSTODY` set to that approved custody folder:

```sh
p=evaluation/archival-inspection/editorial-footnote-ask-01
work=$(mktemp -d)
python "$p/archive.py" "$work/strict-ask-candidate.zip"
printf '%s  %s\n' 9080be287296b07a62b9c1bfa3fd0a3157e9932932ee09696cf265583a3bcc17 "$CUSTODY/first-returns.tar.gz" | sha256sum -c -
tar -xzf "$CUSTODY/first-returns.tar.gz" -C "$work"
python "$p/score.py" "$work/development.json" "$CUSTODY/development-key.json" "$work/rescored.json"
cmp "$work/rescored.json" "$work/development-score.json"
```

Review the retained importer-only readback before proposing a separately
frozen layout repair. Keep the first transfer at its original failure
stage. Production dispatch remains inactive.
