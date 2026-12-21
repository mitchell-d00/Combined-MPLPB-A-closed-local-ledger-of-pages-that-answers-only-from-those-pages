# Repository handoff

Last reviewed: 2026-12-21.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `cd1f05be51ade52956cdf268ba0d58637d2e93a5` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9ea09feacb67dc4848e21c1e832b7530b48a1af5b154a28d6b85501bb9d2c121`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s add https://github.com/mitchell-d00/Al-Betty-and-the-Outside to the loop so it’s updated as we test boa

### Implemented scope

- Direct Mitchell-authorized Al documentation and receipt work. Added the Cast repository to the continuing authorized test loop at https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/967c02f697b9d0483348b6d3dd23149b0bb14762/docs/testing/README.md. Draft Cast PR11; no native implementation rule, frozen case, protocol, report or kit changed.
- Corrected current NOT_RUN wording: the actual Betty execution → Mitchell relay → Al review is recorded completed, distinct from six programmed inner seats and sealed pilot slots. Prior documented Cast use is not erased.
- Published only content-free receipts, hashes and own summaries in the Cast repository. Raw private returns and conversations remain unpublished.

### Validation recorded

- Own read-only return verifier checked both ZIP CRCs/member manifests, exact source kits, retained source/freeze, actual outputs, denied writes, native receipts and sixteen SQLite event logs. It did not execute uploaded code.
- Betty return supports19/19 with zero execution errors; Al final71 checks have zero remaining mismatches. Initial3 and subsequent2 reviewer comparison mistakes remain recorded.
- Cast repository validation passed unchanged27-case two-arm replay,9/9 recovery checks,6 lifecycle tests,11 Al Notes tests and8 new loop tests. Exact967c02f Cast push CI passed.
- Existing native fixture qualification remains at5692f8729d010eb2eef9475236339d89e90539ca:19/19,61 focused regressions and extracted replay. No new native run is claimed by this documentation update.

### Limitations and blocked checks

- Missing-readback external outcome is indeterminate; internal receipt passed and recovered action payload says completed. Al recognized this already. Persistence/consumer reconciliation remains an open gap; no fix or live retry decision was tested.
- One open worked relay is not independent replication, provider-attested identity, technical context isolation, broad reliability, model accuracy advantage or measured labor savings. The nineteen-case runner itself makes no model calls.
- Private original NOT_RUN wording is retained in its original archives and qualified by the new current record. First fixture/setup and reviewer errors remain visible.
- Disk-limited sparse checkout prevents full local historical documentation audit; missing unchanged paths use retained baseline hashes for derived inventories. Full-checkout hosted checks must qualify the new Combined candidate.

### Next steps

- Keep the Cast repository test index updated with pinned, public-safe receipts as further authorized tests occur; retain exact source/evidence and prior failures.
- Review the open missing-readback persistence gap before proposing a new freeze or live retry/acceptance test. No new experiment, merge or deployment is implied.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
