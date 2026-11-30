# Tartarus-02 — first replacement environment restore

The frozen checkpoint at `ef191f8f5295e6a43cf793ecc4ee715aaada6d31` holds exactly the sealed first return at judge, version 2. Both gate source files match Tartarus-01’s passing candidate `be0d47e184b6574daf8ffb9353671bcdef7659f8`. The publishing and execution commits are distinct.

| First hosted observation | Result |
| --- | --- |
| Replacement VM and frozen pins | GitHub-hosted Ubuntu 24.04, different scoped boot fingerprint, origin marker absent |
| Sealed state | Exact manifest, artifacts, return receipt, stage and version |
| Corrupted ZIP and SQLite image | Both rejected by digest before opening the changed image |
| Continued turns | One judge score and one reveal. All three duplicate transition attempts refused |
| Origin preservation | Original Codex Cloud store still at judge, version 2, with the original image bytes |
| Frozen checks | 10/10 matched on attempt 1. Zero execution failures |

The fresh VM received the public synthetic archive from GitHub by exact commit. Its only accepted destination transitions were judging and reveal. The return receipt and SHA-256 stayed the same across both environments. No real held packet or evaluator artifact was read.

The [provider job](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46488456666/job/142094243459) ran at `2cf90e703042b0a53aa09278aad2080fe6287370`. The [pinned outcome](OUTCOME.json) records the environment, hashes and artifact ID. The [first hosted artifact](first-hosted-artifact.zip) is the original byte-for-byte Actions artifact. A direct CLI redirect denied the download. The GitHub connector returned bytes matching the provider digest and both runner-emitted member checksums.

This establishes synthetic state recovery across the tested Codex Cloud to GitHub-hosted VM boundary. A new Codex Cloud instance, private role custody and independent judging remain `NOT_RUN`. The [Betty Note](BETTY_NOTE.md) has the exact evidence checks and hosted reproduction command.
