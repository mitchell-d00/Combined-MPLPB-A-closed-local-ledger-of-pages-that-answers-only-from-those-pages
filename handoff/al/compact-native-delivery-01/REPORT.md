# Compact native delivery qualification

Date: 2026-12-11. Maintenance qualification; no research study or human onboarding claim.

The native application and retained research archive remain in the same repository with separate delivery scopes. Existing native ZIP installation was already small. A direct wheel, an application-only source ZIP and a per-build size/hash/source-pin receipt make that separation explicit and checkable. No evidence was moved/deleted and no full-clone reduction is claimed.

Starting main: `91ad5475d04e6c6a8971210842c8f98e182c9f0f`.
Tested delivery helpers and source: `6446eb566782ed691a349c2def2d5b8fbd3861f8` (tree `bf99d5e91614fbd9cfa52132d75e22f3122dbf89`). Subsequent reporting/map/handoff changes are separate; exact reporting-head CI is required before merge.

## Measurements and qualification

- Observed public baseline native ZIP: 452,030 bytes; 459,849-byte wheel; 1,397,782 bytes of expanded runtime/metadata. Its three package roots and metadata excluded the research archive. Baseline URL/hash and local timing are retained in baseline.json, without inferring an unreported source pin.
- Frozen candidate wheel: 459,939 bytes; native ZIP: 452,313 bytes; compact source: 458,715 bytes / 111 files / 1,388,217 expanded bytes. Wheel expanded bytes: 1,398,095. Python/pip, installed bytecode and user collections are outside these measurements.
- Ten focused controls pass on Python 3.8.20 and 3.12.14: scope separation, stale module rejection, research payload rejection, changed downloads/member receipts, source pins, size caps, unsafe paths and pinned inventory scopes.
- Both interpreters rebuild the compact source and install both original/rebuilt wheels with --no-index --no-deps in fresh environments outside the checkout. Isolated reader, source-withdrawal, artifact inspection and candidate-workspace checks pass. Installation timings are local observations, not guarantees.
- An HTTP manifest/artifact download replay also passed before the additional metadata-layout correction; the final identical artifact inventory was subsequently requalified locally on both interpreters. Actual Pages publication/readback is separate and NOT_RUN for this candidate at packet freeze.
- Documentation/infrastructure checks pass. The first local full regression (2068 tests, 2 skips) failed with 11 loopback socket PermissionErrors and 3 researcher-journey failures under the restricted sandbox. Preserve full-first-regression.log. The loopback-enabled retest passed all 95 checks in the affected server/narrator/reader/continuity/journey modules (loopback-retest.log). Exact-head hosted full regression remains a separate gate; do not treat the first full run as a pass. Exact-head hosted regression, archive-first and native34 (3.8/3.10/3.12) are separate public workflow receipts.

## First outcomes and corrections

1. The initial 7-control run had one assertion failure: byte tampering was correctly rejected as ZIP/direct-wheel mismatch before the test's expected checksum diagnostic. Keep first-focused.log; the test expectation was corrected and later controls passed.
2. An early unfrozen preview contained caller-supplied pins and is explicitly marked UNFROZEN_DIAGNOSTIC_NOT_A_PINNED_BUILD. Do not cite it as a release. The builder now rejects mismatched checkout pins and dirty application inputs.
3. The first generated map check at `8ebf2f27b107a693f18dab85ba790797cc6a72f6` was stale after a discovery edit. Preserve its failure; refresh the map/Chronos independently without weakening their checks.
4. Real-wheel qualification at `8449b6e4698ae1731c98309088758934d044f2ab` rejected valid nested dist-info/licenses/LICENSE. Preserve its build and attempted-install failures. The repair permits safe metadata nesting while keeping runtime modules constrained and adds that layout to the synthetic wheel. Final qualification is pinned above.

## Repeat

Clone the tested pin or retrieve its tracked source. Install build tools (setuptools and wheel; separate from runtime dependencies). From that frozen root, use a new empty wheel directory:

```sh
python -m pip wheel --no-deps --wheel-dir /tmp/new-mplpb-wheels .
python -m tools.build_native_delivery --wheel-dir /tmp/new-mplpb-wheels --output /tmp/new-mplpb-downloads --source-commit "$(git rev-parse HEAD)" --source-tree "$(git rev-parse 'HEAD^{tree}')"
python -m tools.check_native_delivery_install --directory /tmp/new-mplpb-downloads
python -m unittest tests.test_native_delivery tests.test_repository_inventory -v
```

The packet's application artifacts can also be verified with `python -m tools.build_native_delivery --verify --output PATH_TO_ARTIFACTS`. Native runtime packages are standard-library-only; rebuilding source needs build tools. Desktop host, MCP launcher, browser resources, research replay fixtures and human studies remain separately scoped. This is not PyPI publication or a signed attestation. All existing holds remain unchanged.
