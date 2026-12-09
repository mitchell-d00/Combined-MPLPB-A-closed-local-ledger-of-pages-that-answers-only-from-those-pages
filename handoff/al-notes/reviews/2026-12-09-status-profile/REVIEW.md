# Al documentation follow-up — shipped status and MCP profiles

Last reviewed: 2026-12-09.

Reviewed product base: `9047b1faddfa7ba7eebebaf211505319faf51afb`.

The current summary still called merged #274 a draft. Its Pages workflow
48143786179 succeeded, including deployment and live Chromium checks.
Correct the present-disposition text while retaining the first failures,
separate repair and all historical measurements. The conversation guide's
opening also needed to distinguish the older stateless rewrite milestone
from the subsequently shipped one-turn Sunday context.

The MCP guide already documented its external launch default and the excluded
logic demo. The missing explanation was that external sets prose=False and
disables the body-Name proposal and the Sunday anchor, separately from depth
eligibility. Native human/reader default is internal. Host policy cannot be
changed by a tool request. No default or runtime rule was changed here.

The retained synthetic probe calls the actual MCP Runtime/ScopedApp against
one sealed human-origin depth-zero leaf ledger under both profiles. Under
internal, the full question, declared alias and Sunday follow-up return source
support. Under external, the full question still succeeds through the native
path, but the body-name proposal is unresolved, the alias is unsupported and
the fragment has anchor_required with no returned value. This is a bounded
same-operator documentation check, not independent-user evidence or general
coverage. Its sources are synthetic; it uses no model or external lookup.

Additional wording and multi-page follow-up limits remain product coverage
findings. They do not authorize a new inference rule. All existing study and
release holds remain. No merge, release, deployment or new feature is performed
by this documentation update.

Replay from the repository root with `python -B handoff/al-notes/reviews/2026-12-09-status-profile/profile-probe.py /tmp/mcp-profile-replay.json`. The retained first observation is profile-probe.json; a replay has new temporary paths/session IDs.

The first post-builder documentation audit reported a stale HANDOFF.md review marker in the documentation catalog. The generated handoff correctly used this update's explicit 2026-12-09 date; the catalog still expected December 8. That initial error is retained. The targeted catalog entry was corrected to the actual handoff review date; historical dates and hashes remain unchanged.
