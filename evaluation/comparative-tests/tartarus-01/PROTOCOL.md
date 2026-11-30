# Tartarus-01 — blind turn gate freeze

Scope is a synthetic lab from released main `824d28ce71aafeb69abed1d615cb6081c7aaf365`. [Al’s authorization](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/168#issuecomment-7286700430) follows the [footnote custody blocker and same-host recovery check](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/168#issuecomment-7286619869). PR #168 and its real packet stay paused.

## Identities and artifact access

The local lab administrator provisions an owner-only SQLite store and starts isolated role processes. The administrator chooses the identity bound to each process’s private inherited socket. The process may send a request but cannot assert its own role. This tests the bound transport and the trusted launcher. An administrator or anyone who controls the launcher or its host account can inspect, change or bypass the store. The ordinary Mitchell operator process has only the permissions below. Service authentication, separate private storage accounts and recovery after loss of the Cloud environment are outside this freeze.

| Identity | Before permitted reveal | Allowed writes |
| --- | --- | --- |
| Preparer | Packet, dummy key, arm mapping | Confirm freeze using manifest digest |
| Runner | Packet after freeze | Seal first neutral returns exactly once |
| Listed judges | Packet, key and sealed neutral returns after the runner seal, own score only | Seal one score bound to those returns |
| Watchers | Stage, version and approved digests | None |
| Ordinary Mitchell operator | Stage, version and approved digests | Request reveal once every listed judge has sealed |

After reveal, every listed identity may read the named synthetic release record with the dummy key, neutral returns, score envelopes and mapping. All other pre-reveal limits remain explicit. Withheld reads return a reason without artifact content. The public freeze contains commitments to the salted key and salted mapping. Their bytes are held by the administrator and can be published only as part of a successful synthetic release.

## Turn and persistence rules

Prepare → freeze → run → judge → reveal. Preparation starts at version 0. Each admitted mutation advances the version once and records a uniquely identified receipt in the same transaction as its artifacts. Freeze binds the identified base, roles, packet, key and mapping. Runner seals require both declared neutral arms, all question IDs once per arm, and the exact return digest. A judge seal must carry the exact frozen key digest and the exact sealed return digest, with complete per-arm grades. The gate checks bindings and shape; the judge scores semantic correctness. Reveal admits only the ordinary operator and requires exactly the judge identities in the manifest. Neutral returns and scores stay sealed and hash-checked.

Reads and denied actions do not advance state. Reject wrong digests, wrong identity, injected identity fields, stale versions, duplicate accepted IDs and premature actions without mutation. Trusted persistent-state verification checks the manifest commitment, event sequence and sealed hashes before making the next decision. A missing acknowledgment is indeterminate to the caller. Reopen the store and determine whether the exact request receipt committed. A missing or invalid store produces a named recovery blocker.

The two planned interruption points are immediately before commit and after commit before the caller sees any reply. Use an actual process exit at each point. After the before-commit exit, compare all state with the previous checkpoint, then retry the same previously uncommitted request. After the after-commit exit, compare the sealed readback with the uninterrupted equivalent and require a duplicate refusal on retry.

## Frozen scoring

`freeze.json` lists both manifests, packet and neutral-return data, every required outcome ID, and the exact access/turn observables. Declare a pass only if both valid paths reach reveal, all controls match their expected error and retain the prior audit state, the process never receives the other protected store directly, and both process interruption checkpoints reconcile the exact receipt and hashes. Score infrastructure failures separately. Preserve the first return even if it fails. No broader independence or availability claim follows from a local synthetic pass.

[PR #111 controller](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/111) provides precedent for host-bound authority, revision-scoped receipts and duplicate refusal. Its action vocabulary and Git-CAS adapter are outside this freeze. The restart store is specific to Git effects. Code reuse remains unproven; SQLite transactions can bind each Tartarus turn to its receipt and artifacts in one local operation.
