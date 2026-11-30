# Tartarus-03 — conditional private role custody

The [Al handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/169#issuecomment-7288204730) authorizes this synthetic test when an already approved private destination and separate role credentials are available. Begin only after the [Tartarus-02 restore](../tartarus-02/RESULTS.md) is durably published. No real held data enters the test.

| Frozen check | Required observation |
| --- | --- |
| Destination | Verify the existing approval, distinct runner/evaluator/ordinary-operator credentials and a documented administrator and reveal authority |
| Own-archive recovery | On a replacement environment, each role retrieves its different dummy archive and matches the committed SHA-256 |
| Cross-role access | Runner cannot obtain evaluator archive, evaluator cannot obtain runner archive, ordinary operator cannot obtain the key archive |
| Administrative control | Record who can change those grants or override reveal. Identify any shared administrator |

Freeze the concrete role manifest, archive digests, approved recovery references and source/destination environment identities before testing. Keep storage references and credentials in approved custody. If the destination or credentials cannot be verified, stop before creating archives, testing reads or making access changes. A blocked prerequisite does not score as an access denial.
