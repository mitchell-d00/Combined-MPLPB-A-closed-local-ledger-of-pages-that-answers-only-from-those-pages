# Reproduce the Themis qualification and audit

Last reviewed: 2026-12-12.

From the repository root at the tested or reporting commit, run:

```sh
d=docs/clio/audits/themis-acceptance-01
python -m tools.themis_acceptance accept "$d" /tmp/themis-acceptance-new.json
python -m unittest tests.test_themis_acceptance -v
```

Use new output paths. The acceptance command verifies the proposal and fixture
seal, checks each expected disposition, preserves each unknown and writes a full
receipt. The ZIP includes the tested tracked subset, first outputs, the repaired
runner/test pins and later replay results. Python 3.8 and newer can run the two
standard-library modules. The public capture additionally needs authenticated
`gh api` access and `git ls-remote` access.

Verify the evidence ZIP against the published SHA-256, CRC and manifest. Extract
its `live/audit-input.json` and replay it offline:

```sh
python -m tools.themis_acceptance evaluate live/audit-input.json /tmp/themis-audit-new.json
```

Compare the JSON data to `live/audit-verdicts.json`. A live observation begins
with a separately chosen source, boundary, UTC time and visibility. Capture
each side with `python -m tools.themis_capture owner/repository NEW.json`.
Use both `snapshot` objects and locators in a snapshot item for the evaluation
command. Preserve the first capture. An unknown or changed snapshot returns a
nonzero status when evaluating currentness. Resolve missing observations or
make a new bounded observation before claiming a current result.

Al verifies this evidence separately. This workflow provides typed disposition
and collection tools for a human-directed audit. Shipping and the Nabu entries
require Mitchell's separate authorization.
