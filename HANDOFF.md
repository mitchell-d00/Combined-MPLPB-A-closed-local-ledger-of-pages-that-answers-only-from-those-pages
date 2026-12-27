# Repository handoff

Last reviewed: 2026-12-27.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `adf8c2eb3c0ec8a44f834dbcc6061ab70fbe2d0e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e37d655ac5cc2f4f7fd3d43d8666267860a43e987a3f12e0dd56d22a89cb602b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

You are the assistant recovering past runs for use in modern pins

### Implemented scope

- Recover original public Bunyip, Wampus Cat, Cryptid, Pole and named-person inputs, source pins and scoring dependencies; compare archived426791113348b259797223316f6ca2d6e6b7ccb8 with modern38231020084305c9c4b66344fe8a159150b2b739.
- Document this continuing Al assistant as the actual deep-past recovery actor; retain design timing, human direction, incoming artifact uptake and separate future outgoing-recipient use.
- Publish scoped technical results and safe component ZIP on a new draft branch, separate from PR311. Exclude private keys, mixed legacy key-bearing archives, private chats, ledgers, screenshots and held material.

### Validation recorded

- Native98/108 Python files match archived/modern pins exactly; all100retained BB fixture files remain unchanged.
- Core55cohorts:941memberships each,925samecontracts and16Bunyip changes. Original scores and first setup/scorer failures retained.
- D%692cases each; BB900values/citations plus200withholds each; public832contract comparison each reuses569core memberships and executes263additional public cases. Private17 not run.
- Pole core/named/history and six intact extensions executed; original named-proof key/public tree recovered exactly before rescoring saved runs. Final packet, documentation and remote checks are recorded separately after they occur.
- Outbound ZIP CRC and all25988member SHA-256 hashes verified after writing; source archives contain no declared custody key/dice members. Targeted document classification/changed-marker/tracked-link and protected-path checks passed; README remains178lines.
- Current-status snapshot passed. Full audit_documentation and infrastructure checks are blocked locally by unchanged omitted sparse baseline files; first pre-stage classification stop and both sparse block logs retained. No full local audit pass is claimed.
- First post-generation marker check stopped on HANDOFF.md documentation date; its separate failure/correction record is retained. Current generated marker and catalog now agree.
- Retain first local candidate adf8c2eb3 and its CSV-whitespace/sparse-stage observations; normalize only repository summary CSV to LF and explicitly stage the existing verified current-status snapshot. Original ZIP/outputs and scores stay unchanged.

### Limitations and blocked checks

- Open consumed-input component replay and live same-assistant recovery; no blinded/independent or context-controlled comparison.
- TwoBunyip conditional-field cases retain frozen-key failures; sixRound2 strict flags remain. Missing Wampus/Thoth/Egyptian keys limit semantic grading.
- Earliest twoPolecoordinators unrecovered; shared unchanged later coordinator used with original worker/scoring kernels. SevenFRUSroots blocked on absent sealed originals; no native repair or mutable replacements.
- OneLinuxPython3.12.14host; no universal device/browser qualification. Sparse coordination generation may reuse only unchanged baseline hashes; full-checkout CI remains separate.

### Next steps

- Verify and publish this bounded evidence packet on a new draft PR, read back hashes and record exact-head checks.
- Fresh reviewer verifies input pins, coverage and adverse findings; return next-recipient prompt to Mitchell. No new experiments, repairs, merge, release or deployment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
