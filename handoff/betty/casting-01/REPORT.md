# Casting: Charon role and working-state recovery

Betty observed the result at 2026-12-06T00:33:44.396309+00:00. Task casting-01, one-member Charon pilot.
Main is e17e1b47c936708e5fc61c645fd3fb83e3c3ecfb.
Note 0080 was read and acknowledged at 600d43149ad88344faf3c1dd0c44e6480fb26355.
The assignment ZIP SHA-256 is
81ecbf737d66597b97e8ad379f92ee36ab68028b8f7d25d4782af49bb3f626cf.
Verified CRC, inventory, eight members, the pinned guides in both proposals,
and the supplied verifier after extraction. GitHub search, branch and open Imp
receipts showed the assignment only. Unpublished activity remains unknown.

## Read, applied, deferred

- Read the current main handoff, agent instructions, TeamBuilding, Comfort Map,
  public Hangout and Imp assignment. Compared live main and the two source
  heads at preflight; all three matched. Verified free space, isolated worktree,
  tool availability, a push dry run, and exact public starter ZIP readback.
- Applied the #163 Charon guide and explicit-task recovery concept from
  bac12f92a9b7869e2906d3853c7fe04f28f31186. Kept the current Comfort Map and
  changed its Charon entry and review marker only. Al, Betty and Outside remain
  navigation roles for decisions and work authorized by M.
- Applied the conversational-starter and static/callable distinction from #237
  at d68376860e7e88e595097fed827adeda08adf346. Read both original proposal diffs.
  The old generated files, cast snapshot and broader directory were left in
  those open drafts. The pilot uses repository navigation and existing tools.
  Callable browser and MCP operations remain outside this scope.

## Measured route and regressions

| Stage | Charon route | Other checks |
| --- | --- | --- |
| Unmodified main and the older guide reached via the Comfort Map | 2 matched, 5 misses, 1 example NOT_RUN | The current-main guide returned 404 through GitHub. The fallback reached the pinned proposal. |
| First scoped candidate, 990ed894e18510f8c1bbc9e3ce25daf190f8208f | 8/8 | 29/30 Python checks; JavaScript API passed. The scoped ZIP omitted the retained Wikipedia history fixture, so the loopback history check received an empty head. |
| Retest scoped candidate, 5d97a36d0a43d27ad6f635c91cfcc538eeab2ad2 | 8/8 | 30/30 Python checks; JavaScript API, transport and UI script checks passed. The archive included the existing history fixture. |
| Draft delivery | Recorded in Betty’s PR receipt after readback | Hosted full-source CI has its own exact-head checks. |

Before the baseline, a whitespace check rejected a trailing blank line in the
plan. The failure is retained. The workspace was initially starting and
recovered. The first candidate's raw exits and a post-run display error are
retained separately. The archive command wrapper reported an exit inconsistent
with the inner exit file, which recorded success. Both scoped archives and
all extracted member hashes were independently verified before execution, and
the post-run hashes matched. The packaging repair preserved the guide, its
discovery metadata, and the callable runtime.

The baseline took two document links from README to the older proposal through
the Comfort Map. The candidate takes one link from README to its revision-local
guide. The worked example then follows the public #247 review receipt, compares
the active and earlier report pins, and fetches its sealed ZIP to a disposable
directory. The archive SHA-256 and ten member hashes matched. The retained JSON
distinguishes the original 8/8, 10/10, 12/12 and stopped 12–14 dispositions.
The example ran zero study cases. Interpreting a report against a changed PR
head and confirming which task belongs to the user still require judgment.

## Affected files

- README, Charon and the Comfort Map provide the literal function and local
  guide. AGENTS, TeamBuilding, llms.txt and the generated handoff present the
  same explicit-task precedence.
- The public manifest adds Charon's static entry. The JavaScript regression
  checks the updated role text, retains the existing explicit-PR and default
  newest-PR transport controls, and checks the callable surface. Browser and
  native server implementation bytes match main.
- The plan, input pins and walkthrough reproduce the pilot. The archive script
  records the complete local retest fixture selection. Documentation, maps and
  handoff are refreshed for the final draft after evidence additions.

## Reproduce the local route

Use the exact tested commits and scoped ZIPs in the evidence. Verify the outer
candidate hash and SOURCE-SHA256SUMS before running from its fresh extraction.
PLAN.md and INPUTS.json fix the inputs and expected observations. Each stage's
command, stdout, stderr and exit files preserve the invocation. BASE-METHODS.json
is the main methods reference. Use sources/CHARON.md from the verified starter
for the baseline fallback. The worked command needs HTTPS, curl, sha256sum and
Python. Pass a disposable path through check_route.py's scratch option.
GitHub's archive-first workflow tests the full proposed head separately.

| Member | First route | Repair/retest | Next owner |
| --- | --- | --- | --- |
| Charon — Orient a new session / recover role and working state | Baseline 2/8, then first scoped candidate 8/8; first Python archive fixture miss retained | Second archive 8/8 route, 30/30 Python and three JavaScript/UI/transport checks passed | Al for review; M decides what follows |

The blank batch template is a future handoff aid. The pilot was an engineering
walkthrough with one executed public readback. Naive onboarding, independent
Outside review, a deployed Charon service and elapsed user time or satisfaction
remain unmeasured. Original Turn 9 stays closed. r1, Asclepius 12–14 and #241
holds remain. Main merge, release, deployment and the next member remain held.
