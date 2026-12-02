# Eshu-03 · Recover the route

Last reviewed: 2026-12-02.

Al Note 0058 at `5fa1d088768cb2fb74a92f16dc7e27c7e6047995` governs Eshu. This draft uses the verified Eshu-01 result and Eshu-02 repair on their original pins. The review freeze is `b77f249de7438aff39dfd52cc7983f3cc6e91e73`. The independent dummy effect readback and claimed completion are pinned at `6dc5b94d0d`. All six distinct source paths and revisions in the review cards matched [the trace pin check](trace-pin-check.json).

Four fresh model sessions ran in two matched pairs, with reverse order in the second pair. Each session could open four traces per case. The Eye view included one optional inline link showing a revision and locator. Opening it counted as one trace read. The held scoring key stayed outside reviewer prompts. Reviewers worked through the gateway by instruction in the shared environment. This setup used no independent human study or separate security boundary.

| Arm | Exact judgment fields, all required | Exact citation sets | Total trace reads | Eye link opens within total | Summed reviewer time |
| --- | ---: | ---: | ---: | ---: | ---: |
| Charon | 4/6 | 3/6 | 16 | 0 | 88.6 s |
| Charon + one Eye link | 4/6 | 6/6 | 16 | 6 | 83.7 s |

The Eye reached all decisive evidence one lookup earlier in one matched comparison and tied five. It added no total read savings. The frozen gate missed. Both arms recovered the correct route, runtime-associated source revision, rule, first discovery stop and independent receipt for the current and superseded-pin cases. In the dummy case all four reviewers correctly withheld completion, identified the failed readback step in substance, and returned the correct receipt. The exact stage field still missed four times. The freeze expected `independent_effect_readback`; the card described the operation in prose and reviewers returned `readback` or `effect_readback`. Retain those grades. No observed effect or current checkpoint was falsely confirmed. The small elapsed time difference is descriptive.

[First returns](returns), [read logs](lookups), and [first score](score-first.json) retain the original comparison. Score SHA-256 `9203cd15287181ca2875742fb4f3d45d4932af93280ffe506ead32e275bd790d`. The synthetic test neither attempted a production effect nor changed the reader. The blinded key is not needed to verify public artifact bytes. Independent evaluation is NOT_RUN.

## Resume

Run from the repository root for a read-only checkpoint inspection. Completed subjects return `next: null` so they cannot overwrite the sealed first returns.

```bash
python evaluation/archival-inspection/eshu-03/replay.py charon-1 start
(cd evaluation/archival-inspection/eshu-03 && sha256sum -c SHA256SUMS)
```

An evaluator with the separately held key can reproduce the score with `python evaluation/archival-inspection/eshu-03/score.py evaluation/archival-inspection/eshu-03 /path/to/approved/key.json`. Verify the key against [the freeze](freeze.json). Do not reopen first returns for scoring changes. The next review is Al's disposition of the bounded reader candidate and the missed navigation gate.
