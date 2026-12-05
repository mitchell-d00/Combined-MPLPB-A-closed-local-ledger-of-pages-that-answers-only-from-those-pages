# Paper-to-evidence guide

Last reviewed: 2026-12-05.

All paths in this guide are **inside the named evidence ZIP** unless prefixed
`papers/` or `references/`. Full immutable commits and every member SHA-256 are
recorded in [source-manifest.json](source-manifest.json). Extract an evidence ZIP
into an empty directory to read its original guides and run additional commands.
The default runner deliberately performs only the documented offline checks.

| Paper | Included evidence and executable entry point | What remains outside replay |
| --- | --- | --- |
| Empirical Continuation, working draft v0.1 | `matched-handoff-first-records.zip`: `evaluation/archival-inspection/handoff-matched/RESULTS.md`, `FIRST_SHA256SUMS`, `evidence/*/first-return.json`, raw traces, original `run.py`, protocol and rubric. `mnemosyne-public-continuation.zip`: `evaluation/mnemosyne/10-binding-fresh`, `12-fresh-state`, `13-tartarus-setup`, `14-citation-proof-matrix`, `15-citation-proof-replay`, `16-citation-proof-transfer`, shared host/checker code and preservation evidence. `references/note-0061.md`, `note-0062.md`, `responsibility-boundaries.md`. `verify.py --replay` invokes the retained transfer's `score.py evidence`. | The unfinished audit remains unfinished. No old model session is resumed or rerun. The 6/6 judgment and 4/6 exact-citation aggregate is preserved; held source/rubric/first-return custody needed for a private semantic regrade is not supplied. Public aggregate consistency and a structural synthetic transfer are separate findings. |
| Prompt, Program, and Proof | `released-sorter-source.zip` at the paper's historical sorter pin; `released-reader-source.zip` at the cited reader pin; `shamash-long-paragraph-code.zip` at PR #189's head, including `tests/test_sorter_excerpts.py`, `tests/test_sorter.py`, the three native packages, tools and sorter contract. `paraphrase-repair-evidence.zip` preserves loose original/updated/final case records, scores, failures and reproduction receipts under `evaluation/field-question-normalization` and `evaluation/field-aliases`. `bunyip-public-records.zip` preserves the cited BB report. `verify.py --software` runs the pinned tests and an explicitly new unsplit 8,001-byte fixture. | No separate 8,001 ZIP existed according to the author. The original named companion ZIP and original 7,773-pair probe input/transcript have not been recovered. The private 64-record/40.17% measurement and private Ben corpus cannot be independently replayed here. Same-packet 750/750 repair is not a new independent 750 sample. The larger original execution archives have separate public pins/hashes in `external-execution-archives.json`. |
| The Dangers of Prompt-Level Governance | `b-tests-paper-sources.zip` at the PDF's exact reference pin. Includes `docs/COMPARISON_SCOPE.md`, all 12 cited document/directory targets, `evaluation/agent-pilot-1`, `critical-bench-1`, `discovery-1`, `propagation-1`, `human-export-1`, `mplpb-native`, `ppc-live`, `public-claims`, `witness-section19`, original supplied papers, `research_lab`, `comparative-tests` and their protocols/runners. `verify.py --replay` runs six existing saved-output/record checkers and `evaluation/ppc-live/2026-11-24/score.py`, then compares both output files byte for byte with the retained score. | This paper is a synthesis, not a new measurement. Thirty target sessions include dependent stages; their normalized outputs are retained but original provider receipts are unavailable. The later PPC traces supply request-level evidence for that separate experiment. No fresh model inference occurs. Native OOCC/M6 were not either prompt arm and remain `NOT_RUN`. |
| Rejection Without Erasure v1.1 | `Rejection_Without_Erasure_Reproduction.zip` is the original byte-preserved B-Tests package: `audit.py`, manuscript, first syntax-failure preparation, original freezes, `AUDIT-RESULT.json`, public sources and original checksum manifests. `verify.py --replay` runs `audit.py` on a temporary extraction and compares its output with the frozen original. Direct use: extract this ZIP and run `python -B audit.py`. | The 22-check audit tests public synthetic recovery, verifier behavior and receipt arithmetic. The original hosted Tartarus-02 10/10 is inspected, not rerun. Private Phrase Eye score/trace files remain absent; the original efficiency miss and Argus failure remain failures. No native OOCC or independent certification is claimed. |
| Testing OOCC v1.4 and Comparative Experiments | Additional PDFs in `papers/`; their Markdown/TXT editions, comparison-scope qualifications and retained probes are under `docs/paper`, `docs/OOCC_CLAIMS_AND_REQUIRED_TESTS.md` and `evaluation/public-claims` in `b-tests-paper-sources.zip`. | The 34 required test families are an acceptance roadmap, not 34 completed native OOCC trials. Evaluator-owned controls, instruction treatments and actual MPLPB effects keep separate attribution. |

## Reading external references

The papers' bibliography also links external publications, public discussion,
Academia/PhilArchive versions, a Google Drive folder and books. Their existence
is a reference, not evidence that a runnable controller or private dataset was
released. Existing B-Tests archived public paper editions are included with their
attribution. No missing external material has been invented or silently replaced.

## Additional reproduction

The complete original B-Tests `REPRODUCTION.md` files and runners remain in its
source snapshot, including executable-gates, dispatch-enforcement, witness and PPC
fixture/native replication. Some additional commands require a separately pinned
MPLPB checkout, Git or model assets. Their prerequisites and scope remain in those
guides. The provided `verify.py --all` is the tested offline route for this file
set, not a claim that every additional native/hosted command has been executed.
