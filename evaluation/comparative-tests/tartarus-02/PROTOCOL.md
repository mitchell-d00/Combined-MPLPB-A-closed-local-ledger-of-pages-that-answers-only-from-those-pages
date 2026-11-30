# Tartarus-02 — replacement environment restore

Authorized in the [Al handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/169#issuecomment-7288204730). The [Tartarus-01 draft](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/169) is pinned to `5883f4434db290ff7833a371efd4ff70513427cf`. Its original transport failure and passing retry keep their original results. Use the unchanged tested gate and role launcher from that tree.

## Prospective method

Create a new dummy run on the selected Codex Cloud environment, seal its first returns and stop in `judge` at version 2. Preserve the original workspace, store and receipts. Commit an archive containing the synthetic-only SQLite image, gate and role launcher, public synthetic fixture, restore harness, exact manifest, snapshot and digests. The prototype’s real packet and evaluator material are outside the test. This archive contains an intentionally public dummy key and demonstrates transport, so it cannot establish private custody.

The replacement is a newly provisioned GitHub-hosted Linux VM. It downloads the archive from its exact GitHub commit and verifies the expected archive and manifest digests before extraction and use. Require provider job provenance, a different nonce-scoped boot fingerprint, and the absence of the marker retained in the origin workspace. This is a cross-provider test. A new managed Codex Cloud instance is a separate observation.

## Frozen contracts

| Check | Required result |
| --- | --- |
| Replacement environment | GitHub-hosted Actions VM, different scoped boot fingerprint, no origin marker |
| Outer archive and manifest integrity | Match the published pins before opening SQLite |
| Original sealed checkpoint | Exact stage, version, receipt chain, manifest and return/artifact digests match |
| Mutated archive | Changing one byte fails the pinned outer digest |
| Mutated database | Changing one byte fails the inner digest before SQLite opens |
| Repeated first return | Withholds as a duplicate and preserves the exact audit state |
| Legal judge turn | Admits the existing judge and records the expected score once |
| Reveal | Succeeds once under the approved synthetic operator and matches the expected release digest |
| Retries of completed turns | Both are denied without changing the final state |
| Original image and committed returns | Input archive and database bytes remain unchanged; final run still has exactly the original first-return receipt |

Keep the first hosted outcome, including setup failures. Record the workflow job, provider scope, distinct environment observations, exact hashes and next legal turn. Tartarus-03 private access, Codex-to-Codex recovery, independent judging and real footnote transfer are separate measures. No production dispatch or deployment.
