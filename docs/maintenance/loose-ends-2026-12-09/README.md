# December 9 maintenance and loose-end reconciliation

Last reviewed: 2026-12-09.

Mitchell authorized fixing actionable loose ends and testing the Python version.
Al handles compatibility, status, publication and distribution; Betty separately
handles `citation-budget-contract-01`. This candidate does not change the native
reader or restart the held Wampus study. Main reviewed: `c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c`.

## Current dispositions

| Item | Actual action and remaining boundary |
| --- | --- |
| Earlier #278 CI failure | Corrected head `cc3a7998deb8d6b99ec24e0717bc00676c004f9b` passed all 13 checks and shipped through main c1e54cbe; Pages run 48295494073 succeeded. First failed checks remain failed at their original pin. |
| Citation-budget crash | Al reproduced the public direct companion with one slot; Betty owns the separate repair and its evidence. No held inputs or runtime edits in this maintenance candidate. |
| Python support | Python 3.8.20 failed reader import with `TypeError` at an evaluated `dict | None` annotation. The first Python3.10 full run executed 2,021 tests with three errors in an archive helper using the Python3.11-only `hashlib.file_digest`; replace that call with streaming SHA-256 and preserve the first failed run. Six focused helper/desktop tests passed after that fix. Metadata now declares 3.10; actual minimum-version suite, installed-wheel and extracted-desktop results have separate receipts. Required regression CI adds the full minimum-version suite. No 3.8 compatibility claim or backport. |
| Current status | Reconcile shipped #278, observed Nabu52, the original prototype versus shipping native conversation, and the dated open-work register. Historical paragraphs and first outcomes retain their pins. |
| Two M notes | Both verbatim source notes from #279 remain, with separately attributed Al clarification. Nabu52 pairs them; repository integration is this candidate, not a claimed merge. |
| CED paper, #159 | Recover the original 158,981-byte PDF from commit `02404849e4bc86ecb44abfd84d4e2b9135d05226`; SHA-256 `109b0cc04f7e8a34f3b8b6453d51fdb38dc9f8b0dc43c9468d1625c05a49b1b2`. Catalog and manifest updated; original PDF bytes unchanged. Keep source PR open until integration. |
| Comparison guide, #255 | Recover its byte-identical detailed system/test-type guide from `cd19286230007d35dc8ab0724943a70a308701d4`; link it from the current index. Public OOCC instruction trials and unavailable native OOCC remain distinct. No experiment rerun. Keep source PR open until integration. |
| Older README proposals | #157, #166 and #173 are closed as superseded by shipped current wording and four paths. Their branches, comments and evidence are retained; no old tree was merged. |
| Distribution footprint | Keep all evaluation/history in the repo. Add a selected desktop runtime ZIP with licensed assets, examples and support scripts; qualify extraction, CRC, complete inventory, member hashes, local HTTP answers/refusals and minimum-version operation separately. It is not the full research/development checkout. The existing native wheel remains the smaller CLI-only route. |
| #106 incident | Current-tree containment and historical exposure have separate records. The existing scoped [recovery plan](../../recovery/THOTH_CLEAN_RELEASE.md#separate-publication-incident) still requires private custody/provider administration for historical remediation. No private blob retrieval, ref deletion, history rewrite or erasure claim is part of cleanup. |

[Complete public PR metadata and dispositions](open-pr-dispositions.json) records
92 initially open PRs and the focused superseded-proposal closures. Other research
checkpoints are preserved; an open PR or a failed historical study is not itself
a current product defect. #160, #163 and #237 remain open.

## Reproduce source and distribution checks

```sh
python -m tools.build_desktop_package --output /tmp/new-mplpb-desktop.zip
python -m tools.check_desktop_package /tmp/new-mplpb-desktop.zip
python -m unittest tests.test_desktop_package -q
python -m tools.audit_documentation
python -m test_tools.status_freshness
python tools/build_handoff.py --check
```

Build packaging from a committed candidate; choose new paths to preserve first
outputs. `DESKTOP-MANIFEST.json` records the exact source commit and every selected
member hash. The extracted host check is not a graphical browser or independent
user study. Normal/extracted-ZIP/Pages CI remains required for the integrated head.

## Retained first observations

The original Python3.8 import failure remains in the evidence packet. The first
desktop checker incorrectly expected a different response envelope; its failed
runs are retained alongside the separate corrected-checker result. The product
API did not change to satisfy that checker. Desktop integrity tests use a
self-contained temporary Git fixture, so they also run from extracted archives
without the source repository’s Git directory. The first incomplete temporary
fixture and corrected fixture results remain separate. Qualification of the final committed
archive and exact-head CI are recorded separately from this preparation.

## Holds

#241 live packets/judging/reveal; #182 original four-span loss; original Journey9
STOPPED_BEFORE_EXECUTION and Journey10 NOT_RUN; original Mnemosyne/Charon closures,
r1 stops and Asclepius12–14 NOT_RUN; independent/Outside/BOA/onboarding studies.
No registry release, blind study, grade change or next Betty feature is authorized
by this maintenance report.


## Qualified candidate and outbound packet

The full Python3.10 retest ran **2,024 tests, zero errors/failures, three
skipped**. Its runtime/tool inputs are hashed in the packet. The desktop-test
fixture changed during that run; the final hermetic tests passed separately
on3.10/3.12 and without source Git metadata. Final-head hosted CI tests the
actual committed test tree and remains a separate conclusion.

Selected desktop source `f33409cb9f1e5040d40a16250b779f50b2ebfe70` produced
a 15,645,660-byte ZIP with749 source members. Both3.10.22 and3.12.14 passed
CRC, exact inventory, every source hash and extracted-host HTTP qualification.
SHA-256: `3afcac822706aecf698c56dbfe0de21e6a7e91a9702a8566f778e4b812f291d4`.
The earlier full archives are also retained losslessly in the packet as a
verified base plus deltas; each reconstructed original hash was checked.

[Outbound evidence ZIP](loose-ends-evidence.zip),44 entries, SHA-256
`c7d25afacfd0764f59294aed7e32d9b335004adfd064419aa03c3844cc7117e0`.
It includes first failures, separate retests, input hashes, the qualified desktop
ZIP, installed wheel and shared HANDOFF-CONTRACT.md. Repository publication
and exact reporting-head CI have their own PR receipts; this paragraph does not
claim merge or deployment.
