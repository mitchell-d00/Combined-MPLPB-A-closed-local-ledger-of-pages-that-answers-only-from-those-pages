# Argus — deeper investigation

Last reviewed: 2026-12-19.

**Spend more work inspecting your local evidence while keeping the same Strict answer standard.** Argus is an optional investigation setting in MPLPB. It can recover additional verified documentary observations when Standard stops at its smaller search budget. Small collections and already-supported questions may produce the same result.

In **Ask**, keep **Evidence standard → Strict** and select **Investigation effort → Argus**. The setting is separate from Strict/Assisted/Inspect. The original Strict answer stays visible; an Argus panel shows inspected records, declared dates and an expandable report with citations, remaining gaps and execution receipts. Nothing starts downloading or searching the web.

| Investigation budget | Standard | Argus |
| --- | --- | --- |
| Visited source records | Up to 4 | Up to 24 |
| Declared link hops after seeds | 1 | 3 |
| Examined source characters | 200,000 | 800,000 |
| Within-hop scheduling | Original order | Prioritize declared supersession and uncovered query terms |
| Source eligibility, independent rereads and proof rules | Unchanged | Unchanged |

These are ceilings, not required amounts of work. Ask's Standard option performs the normal Strict query without an extra investigation. The `advanced` coordinator retains its existing automatic routing: partial proof can trigger an investigation, unresolved questions ordinarily get a lookup, and fully supported, conflicting or unavailable-source results stop. Argus changes an eligible unresolved automatic lookup into an investigation. An explicit `--follow-up none` still prevents inspection. A complete Strict answer does not trigger unnecessary additional work.

## Use from a script or assistant

```sh
python -m mplpb_answers advanced /path/to/ledger "Your question" --effort argus --json
```

```python
from mplpb_answers.advanced import advanced_query
result = advanced_query('/path/to/ledger', 'Your question', effort='argus')
# result['strict'] is the original Strict decision.
# result['inspection'] is separately labelled, with answer_supported=False.
```

```js
const result = await window.MPLPB.query('Your question', {
  corpus: 'your-existing-collection-key', mode: 'supported', effort: 'argus'
});
// Check result.ok, result.data.reader and result.data.advanced separately.
```

The same request works through local `POST /api/query`. Unknown effort names fail explicitly. An Argus request combined with Assisted or candidate-only query mode is rejected. No API key, provider call or model installation is needed; the browser build includes the same native Python investigation modules.

## What the additional work means

Argus's evidence report is not a new supported answer. Each observation retains its eligible source hash and exact span, and the independent native verifier rereads the sources. Source changes discard the old output. An ambiguous target stays ambiguous; missing, withdrawn, restricted or out-of-corpus targets remain unavailable. A `Related` declaration does not establish causation or endorsement. Declared dates are not authenticated event or publication dates. Finite discovery and observation limits still apply.

More work can take longer and can find more evidence. There is no deliberate wait and no guarantee of better answers or a fixed duration. The benefit must be measured on the material actually used. This setting does not add a new grammar to Strict Ask or broaden its proof authority.

[Engineering comparison and actual checks](../evaluation/argus-effort/REPORT.md) · [Development controls](../tests/test_argus_effort.py) · [Bounded investigation contract](HISTORICAL_EXPERT_PATH.md)

This selectable effort policy reuses the existing investigation engine. The older Argus chunk-directory efficiency study and the separate [Argus PR relationship watcher](argus/README.md) retain their own results and functions. A deeper-inspection result does not overturn the original lookup timing failure. Frozen v3 comparative trials are unchanged.
