# MPLPB local JavaScript API · v1.0.0

Last reviewed: 2026-12-19.

[Full-system AI review procedure](docs/SYSTEM_REVIEW.md): inspect all four paths, actual contracts and retained evidence; state pins, coverage, access gaps and the scope of every conclusion.

Package role: [how this part fits Combined MPLPB](docs/PACKAGE_GUIDE.md#connections-and-acquisition). The page-local API preserves strict answers, candidates, gated retrieval and assisted interpretations as distinct outcomes.

`window.MPLPB` lets people, scripts and browser-capable AI agents use the same
MPLPB engine as the interface, without clicking buttons. No API key or account
is needed. This is a page-local JavaScript API, not a hosted service.

**MPLPB can be a local middleware layer for an AI frontend.** The AI sends
requests through `window.MPLPB`; MPLPB reads retained pages and returns its
structured decisions, citations and provenance. People and scripts use the same
engine. MPLPB itself needs no model provider, cloud processing, API key,
subscription, or hosted API service.

| Use | Internet / services |
| --- | --- |
| Local queries, local chat, supplied-text imports | Fully offline once the standalone HTML is available; no server or cloud processing |
| Optional Wikipedia lookup and capture | Internet to Wikipedia; no API key or hosted MPLPB service; processing and retained ledger stay local |
| Optional general-web crawler in the existing UI | Requires its configured hosted crawler and access token; not service-free |
| AI frontend | Can be local; a cloud AI has its own network, credentials and data handling, separate from MPLPB |

This lets an agent use MPLPB as **local middleware with optional online source
acquisition**. Online acquisition is not offline operation. A cloud AI does not
become local merely because it calls MPLPB. The API is not a remotely exposed
HTTP service: the frontend or agent must have access to the app's page context.

In the **generated standalone browser HTML**, operations run in the embedded
Python/WebAssembly worker with local IndexedDB saves. No Python server or
internet connection is needed after you have the complete HTML. The existing
engine is preserved: this is a JavaScript interface to Python, not a JavaScript
rewrite or a smaller replacement reader. The original repository `index.html`
also exposes the API when served by `python3 launch.py`; that desktop mode still
uses its local Python HTTP server. Opening the unbuilt source HTML as a file does
not start an engine. Download/build the standalone file for server-free use.

## Optional versioned reference corpus (not loaded into hosted app)

The [MPLPB Reference Corpus research preview](reference_corpus/README.md) is built offline as versioned local ledgers, with machine-derived, **unratified** depth-two fact pages. The public GitHub Pages app does **not** automatically include these generated pages, and `listCorpora()` will not announce an unavailable reference pack. They are not authoritative, human-ratified or eligible under `internal` or `external` profiles. Developers may use an explicit local/generated corpus through the existing supported query API after loading it into an eligible collection. Example for a corpus key that **actually exists** in that runtime:

```js
const cor = (await window.MPLPB.listCorpora()).data;
const found = cor.find(item => item.key === 'reference_lab');
if (found) {
  const result = await window.MPLPB.query('What is noun?', {corpus: found.key, profile:'lab'});
  if (result.ok && result.data.reader.kind === 'return') {
    console.log(result.data.reader.text, result.data.reader.hash);
  }
}
```

This is a conditional example, **not** a claim that `reference_lab` exists in the shipped UI. Consult the [infrastructure gate](docs/REPOSITORY_INFRASTRUCTURE.md) for release and interface synchronization; verify citation, source hash and ancestry using the actual `data.reader` response.

## Quick start

Run in the opened app's browser console:

```js
const mplpb = window.MPLPB;
await mplpb.ready();
mplpb.help();
await mplpb.listCorpora();

const result = await mplpb.query('What is Dungeons and Dragons?', {
  corpus: 'logic',
  profile: 'internal'
});
if (!result.ok) throw new Error(result.error);
console.log(result.data.reader.kind);
console.log(result.data.reader.text, result.data.reader.citation);
```

All engine methods return a Promise resolving to `{ok:true, data:...}` or
`{ok:false, code:'INVALID_ARGUMENT'|'NETWORK_DISABLED'|'ENGINE_ERROR', error:'...'}`.
`version`, `help()` and `functions()` are synchronous. Calls wait for browser
runtime startup automatically; `ready()` is optional. Startup/storage failures
return errors. Calls through this object execute in order and snapshot arguments
before waiting. There is no cancellation or transaction across multiple calls.

**`ok:true` means the operation completed, not that an answer was supported.**
Inspect `data.reader.kind`: `return`, `ambiguous`, `not_in_corpus`, or `help`.
Candidate mode can return `candidate_only`, which is not a supported answer. Explicit native assisted mode can return `model_assisted_answer`, `partial_answer`, `clarify`, `conflict` or `abstain`; its `answer_supported` stays false. Strict queries retain legacy kinds and gain `answer_contract` and `answer_diagnostics`. The hosted standalone runtime has no configured model and disables the assisted form option. [General contract and limitations](docs/GENERAL_ANSWER_PIPELINE.md).
The full reader decision, citation, gate and provenance fields are returned
unchanged. A successful chat can contain interface help, local calculations,
creative suggestions or other labeled non-source responses. Use `query()` when
you require the strict source-answer path; inspect chat authority/support labels
before treating a chat response as evidence.

## Deeper investigation (Argus)

`query(question, {corpus, mode:'supported', effort:'argus'})` adds an optional local documentary investigation. `effort` defaults to `standard`; unknown values fail. Argus with `assisted` or `candidates` fails instead of changing the evidence standard. The normal `data.reader` Strict result is preserved, while `data.advanced` carries the separate inspection and its 24-record / 3-hop / 800,000-character limits. An already-supported result needs no inspection. More work may recover more verified observations and take longer; it is not a guarantee of a better answer. Source changes stop the request. No provider or web search is invoked. [Controls, Python/CLI examples and evidence](docs/ARGUS_EFFORT.md).

## Methods

Supported answers, lexical candidates, gated page retrieval, and separate source
bundles have different authority. See [page retrieval contracts](docs/PAGE_RETRIEVAL.md).

| Method | Result in `data` / behavior |
| --- | --- |
| `ready()` / `getState()` | Engine state: corpora, profiles, rules and notice |
| `betty()` / `al()` | Public TeamBuilding role, live PR discovery URL, and tested source archive metadata |
| `listCorpora()` | Array of available corpus keys, labels and counts |
| `query(question, {corpus, profile?, mode?, effort?})` | Full query result; mode defaults to `supported`, or explicitly `candidates`; `assisted` requires a configured native local host |
| `retrieve(question, {corpus, profile?})` | One-owner page retrieval after the provenance gate. `data.kind` is `retrieved`, `ambiguous` or `not_in_corpus`; always `answer_supported:false` — a page to inspect, not an answer |
| `listPages({corpus, profile?})` | Inventory with page paths, eligibility and reasons |
| `readPage(path, {corpus, profile?})` | Eligible page text, sealed fields and hash; withheld or invalid paths fail |
| `getHistory({corpus})` | Retained source-capture history, not chat turns |
| `chat(message, {corpus, profile?, session?, allowNetwork?, wiki?, autoWiki?})` | Chat result including session ID, response, turn and transcript pin; local by default |
| `resumeChat(session)` | Saved conversation data and `chain_intact`; does not select the UI conversation |
| `exportChat(session)` | Serializable transcript with integrity result; does not trigger a download |
| `resetChat(session)` | Explicitly resets that session; source pages remain |
| `exportCollection({corpus})` | Versioned one-source-collection backup data; global chats/workspaces excluded |
| `restoreCollection(backup)` | Explicit staged validation and non-overwriting restore of v1 backup data |
| `createCollection(name)` | New persistent collection, including its `corpus` key |
| `importSource({corpus,title,url,text})` | Retains supplied text and capture metadata in a user-created collection; never fetches the URL |

Corpus keys come from `listCorpora()`; page paths come from `listPages()`. Profile
defaults to `internal`. Unknown options are errors rather than silently ignored.
Profiles are delivery rules, not authentication or access-control credentials.

## Local conversation and supplied sources

```js
const first = await mplpb.chat('remember I study dinosaurs', {corpus:'logic'});
if (!first.ok) throw new Error(first.error);
const session = first.data.session;
const next = await mplpb.chat('what do you remember about me?', {
  corpus:'logic', session
});
const transcript = await mplpb.exportChat(session);

const created = await mplpb.createCollection('My local notes');
if (!created.ok) throw new Error(created.error);
const corpus = created.data.corpus;
await mplpb.importSource({
  corpus, title:'Workshop notes', url:'https://example.org/workshop',
  text:'The workshop opens at nine.'
});
await mplpb.listPages({corpus});
```

Omitting `session` starts a separate conversation every time. Reuse the returned
ID to continue; use matching corpus/profile values. API conversations do not
borrow the visible chat's ID. An explicit ID can access/reset that same saved
conversation, so use IDs intentionally. Normal saved turns survive reload in the
current browser origin. The engine's explicit off-the-record chat mode remains
ephemeral and cannot be exported/resumed through the saved-transcript methods.

`chat()` defaults to local-only execution. Without `allowNetwork:true`, `search`,
`find`, remote `import` and their resolved command variants fail before source
acquisition, and automatic Wikipedia lookup is disabled. Permission is explicit
**on each call**: it does not carry over from another turn, and the UI's Wikipedia
checkbox does not silently change API behavior. This is a method contract, not a
sandbox for arbitrary code executing in the page.

## Optional online lookups and an AI frontend

```js
// An agent explicitly asks MPLPB to capture sources from Wikipedia.
const built = await mplpb.chat('search Cat', {
  corpus:'logic', allowNetwork:true, wiki:'english'
});
if (!built.ok) throw new Error(built.error);
if (built.data.response.kind !== 'built') {
  console.log(built.data.response); // Inspect acquisition failure or other result.
} else {
  // Network permission is omitted again: this turn reads the retained collection.
  const reply = await mplpb.chat('what is it?', {
    corpus:built.data.corpus, session:built.data.session
  });
  console.log(reply); // Pass the full result/authority/source labels to the frontend.
}

// Standalone browser only: permit its existing automatic Wikipedia fallback.
const assisted = await mplpb.chat('Tell me about dinosaurs', {
  corpus:'logic', allowNetwork:true, autoWiki:true, wiki:'simple'
});
```

`wiki` accepts `simple` (default) or `english`. `allowNetwork:true` permits explicit
`search`, `find` and `import` commands; ordinary chat does not automatically search
unless `autoWiki:true` is also supplied. Automatic fallback uses the existing
bounded topic planner, not an unrestricted web search for every sentence. Inspect
`automatic_lookup` and the response kind for failed/deferred acquisition. The
desktop server supports explicit commands; `autoWiki:true` returns an argument
error there because automatic fallback belongs to the standalone browser bridge.

Network/CORS failures remain errors or the existing labeled acquisition-failure
results. An online call may create collections and retain captures and turns.
Use returned corpus/session IDs rather than assuming they stayed the same.
Subsequent local reads need no live source connection. Retained source metadata
and byte checks do not establish authenticated authorship or factual truth.

The JavaScript facade exposes Wikipedia lookup, not the optional hosted
general-web crawler. An agent can also obtain text through its own tools and
submit it with `importSource()`; MPLPB records that as supplied text. A frontend
should keep refusals, ambiguity and candidate-only results visible, and label
any AI-generated interpretation separately from MPLPB's returned source evidence.

`importSource()` records caller-supplied bytes, not a verified site download.
The existing engine validates URLs, collection identifiers, source length and
seals. Imported text is not executable JavaScript. Importing a title does not
automatically establish answer support. Browser input text is capped at 100,000
characters; desktop mode additionally caps the entire JSON request at 16 KiB.

Mutations use the existing save system. Standalone responses arrive after its
filesystem sync; storage failures are errors. Returned values are detached data,
not live engine objects. The API does not render results, switch UI selections,
or refresh an already-displayed inventory. Reload the interface to pick up
collections created by a script. Export important transcripts before clearing
browser storage. Transcript exports do not back up source collections. Use the separate bounded collection backup/restore below; neither is a complete workspace backup.

## Browser automation

```js
await page.waitForFunction(() => Boolean(window.MPLPB));
const result = await page.evaluate(() => window.MPLPB.query(
  'What is Dungeons and Dragons?', {corpus:'logic'}
));
```

The agent must be able to execute JavaScript in that page context. A URL alone
does not grant access to a user's browser or saved data. Another website cannot
directly reach this object across origins. An AI agent's own model/cloud use is
separate from this local API; results handed to that agent follow its data flow.

## Developer checks

```sh
node tests/javascript-api.cjs
python -m unittest tests.test_browser_bridge tests.test_ledger_ui -q
python tools/check_ui_script.py
node tools/check_browser_transport.cjs
```

The API check uses the real Python bridge in an isolated temporary save folder,
including supported/ambiguous/refused answers, profile restrictions, sessions,
local imports, default remote-command rejection and explicitly enabled lookup
using synthetic Wikipedia responses. The existing WebAssembly check also
exercises the API from the generated HTML. No Node dependency is added to the app.

## TeamBuilding pipeline commands

`window.MPLPB.betty()` returns the inside repository and archive editor step.
`window.MPLPB.al()` returns the outside review step. Each returns
`{ok:true, data:...}` with the live newest-PR lookup URL in
`data.resume.latest_pull_request_api`, tested source pins, SHA-256 digests,
and the exact ZIP rebuild command. The browser calls read bundled public
metadata. A web-only assistant can follow the
[public manifest](https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/HEAD/.well-known/mplpb.json)
and ordinary links. From a repo or app URL, the terminal bridge fetches the
newest PR by creation time. A specific PR URL overrides discovery. The bridge
returns the selected PR body, current head and pinned handoff link.
Report-pin comparison uses the first exact `Current PR head` or legacy
`Public evidence pin` label outside Markdown backtick and tilde fences. A pin
inside an example cannot establish that the report matches the current head.
[TeamBuilding guide](docs/TEAMBUILDING.md#api-commands-and-source-archives)

## URL-only agent discovery and strict middleware relay

Provide either the repository URL or the live GitHub Pages URL. Resolve
`.well-known/mplpb.json` relative to the **project site URL** for discovery,
`llms.txt` for a short agent guide, and `mplpb-public-ledger.json` for a build-time snapshot of
externally eligible **bundled** pages. The repository contains the discovery files too.

For this project the manifest is under
`/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/.well-known/mplpb.json`,
not the owner site's root. For example, use
`new URL('.well-known/mplpb.json', siteUrl)` with the trailing-slash site URL.
The public-ledger snapshot is generated by the browser builder, not tracked as a
repository file. Discovery files are included in the static `dist/` deployment;
the one-file browser ZIP contains only its runtime and download instructions.

The live browser application contains the **full Python MPLPB engine in WebAssembly**.
GitHub Pages serves the code, while the browser actually executes it and stores each
visitor's own sessions and imported sources. No reduced JavaScript answer engine
is used. A remote GET does not execute that Python engine or reveal browser saves.

In the app's own browser context:

```js
const hello = await window.MPLPB.handshake();
const answer = await window.MPLPB.relay('What is Dungeons and Dragons?',{corpus:'logic'});
// answer.data.kind and answer.data.reply are MPLPB's decision and verbatim text.
const chat = await window.MPLPB.relay('hello',{corpus:'logic',mode:'chat'});
const next = await window.MPLPB.relay('what did I say?',{
 corpus:'logic',mode:'chat',session:chat.data.session
});
const withSuggestions = await window.MPLPB.relay('Give me suggestions',{
 corpus:'logic',mode:'chat',session:next.data.session,includeSuggestions:true
});
```

The default relay uses the strict local query path and exposes only the engine's
answer text, decision, citation, provenance gate and status. Its response has no
generated suggestions. In chat mode, the reply is copied directly from MPLPB's
`response.message`. Structured suggestions/guidance are omitted unless
`includeSuggestions:true`. The engine can itself include conversational offers
inside `response.message`; an external AI must not add its own suggestions unless
the user asks. Unsupported, candidate-only, ambiguous and refusal outcomes must
remain visible and must not be rewritten into supported answers.

Search, Wikipedia acquisition and source imports remain handled by MPLPB,
subject to its existing permissions and transport rules. Optional online
chat lookups require `allowNetwork:true` on each particular call. A conversation's
`session` ID is returned by MPLPB; pass it to the next call to maintain history.
Browser-local data and full runtime capabilities require a browser-capable agent.
See [Agent Middleware](docs/AGENT_MIDDLEWARE.md) and the optional Node
`tools/mplpb_agent_bridge.mjs` bridge for examples.

### Bounded predicate-polarity diagnostics (2026-11-02)

Strict graph results use `source-relation-graph-v2`. This does not change the public JavaScript API version or authorize an unrestricted contradiction detector. Inspect `reader.answer_support.candidate_checks`: supported body quotes remain in `spans`, recognized denials remain in `negative_spans`, and unresolvable denial applicability remains in `unresolved_spans`. `assertions` records subject, relation, value, polarity, exact qualification, source ID/hash/path and original quote. Negative evidence can block support even when its candidate status is `unsupported`; that status means the page does not supply an affirmative answer.

A matching denial blocks an unqualified return; an unrelated subject or different denied value does not establish contradiction. Two eligible positive owners remain ambiguous even if their wording agrees. Graph statement nodes expose polarity; do not treat a negative node's `supplies_value` edge as affirmative support. The legacy `ambiguous` kind includes both ownership ambiguity and conflicting statements: inspect the candidate checks instead of claiming that every ambiguity proves disagreement. Source quotations are declarations, not independently verified truth. See the [bounded contract, per-case audit and validation](evaluation/language-audit/README.md).

Strict incomplete procedure records now expose `answer_contract.kind: partial_answer`, exact citations and missing constraints with `answer_supported:false`; legacy kind remains `not_in_corpus`. Chat uses `partial` for source excerpts. `procedure_selector`/pending step context is conversational selection, never proof of execution. Natural request and recovery boundaries: [procedure recovery](evaluation/procedure-recovery/README.md).

## Optional public builder/chat helper

The [browser helper](docs/FREE_PUBLIC_HELPER.md) calls these same methods. It
requires review before `createCollection`/`importSource`, sends the original
question to strict relay, preserves source results/citations and labels general
model text separately. Model loading is explicit and device-dependent; no remote
paid inference endpoint or API key is configured. It does not change this API's
source, profile, network, persistence or authority contracts.

> Update 2026-11-16: The [public 52-case evidence suite](docs/PUBLIC_EVIDENCE_TESTS.md) and [bounded expert relation path](docs/HISTORICAL_EXPERT_PATH.md) document the current update. Prior dated measurements and preserved historical sources retain their original scope; this note does not rerun or revise them.

## Documentary result inspection

Existing query calls retain their signatures. Inspect `reader.answer_contract`
for `diagnostic.category`, `source_assurance`, and optional
`documentary_support.obligations`. The latter links each question part to displayed
claims using zero-based `evidence_claim_indices` and reports hidden evidence counts.
A complete source-recorded arrangement does not establish delivery or execution.
`source_assurance.outside_world_confirmation_required` stays true even when finite
source support succeeds. See [current status](docs/CURRENT_STATUS.md) and the
[solo workflow](docs/SOLO_RESEARCH_WORKFLOW.md); historical truth, candidate
interpretation and quotation fidelity remain separate.

## Finite factual wording in the native runtime

Note0085's native runtime adds `answer_contract.question_normalization` metadata
for a complete declared question rewrite: original/canonical question, eligible
record bindings, explicit rules and `normalization_is_evidence: false`. The
native checker still supplies every value, source conflict and exact citation.
The selected-collection factual chat path uses that same checker and revalidates
its original question at return. Zero-loaded chat, reference/browse modes and
explicit context remain separate. See [bounded wording guide](docs/CONVERSATION_REWRITE.md)
and the [#271 development record](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/271)
for historical qualification. #271 merged through #272.

### Complete field questions shipped in #276

`MPLPB.query` or `MPLPB.relay` in query mode uses the same complete-question
rules as `MPLPB.chat` with one selected collection. Examples include “At what
hour does Alder Hall open?”, “Who was the architect of Alder Hall?” and “How
much for kids at Alder Hall?”. Inspect `decision.answer_contract` on query
relay, `reader.answer_contract` on direct query and
`response.reader.answer_contract` in chat. The normalization and source proof
remain separate. A prose-admitting profile is required for these rewrites.
See the [field and qualifier rules](docs/CONVERSATION_REWRITE.md#complete-wording-for-hours-roles-and-prices).

### Bounded Sunday follow-ups in selected chat

Use the same session, corpus and profile for a verified opening or closing
question and a follow-up such as “And on Sundays?”. The chat reply shows the
expanded question and requires native evidence of the explicit Sunday field.
For `MPLPB.chat` and `MPLPB.relay` in chat mode, inspect
`response.factual_followup` for the original and expanded wording, scope,
subject, fields and origin pins when available. `context_is_evidence` is false.
`response.reader.answer_contract` carries the fresh field proof and citations.
The previous turn's answer does not supply a value.

The live binding lasts for one turn. A full verified question can replace it.
A change of collection, profile, source eligibility, host instance or saved
session restore requires a new full question. Session reset also clears the
binding. HTTP chat callers can send `reset_factual_context: true` to explicitly
clear only this binding before a message. The direct Ask/query path stays
stateless. This route supports Sunday opening and closing fragments and
leaves comparisons, yes/no inference and multi-collection context outside
the follow-up policy.

## Portable source collection backup (v1)

Use `await MPLPB.exportCollection({corpus})` to obtain a JSON backup in `data`,
and explicitly call `await MPLPB.restoreCollection(backup)` in the destination
installation. Both use the same validation as the workshop's **Download selected
collection backup** and **Validate and restore backup** controls. Host transport
is POST `/api/collections/export` with `{corpus}`, and POST
`/api/collections/restore` with `{backup}`. Specialist work-seat RPC does not expose
these operations. API calls do not select or render the UI.

The unit is one source collection, preserving its original ID, index entry, raw
captures, sealed pages/revisions, topic history and crawl provenance. Derived
combined pages are rebuilt. Global saved chats/session notes, credentials, work
databases, other collections, browser profiles and bundled corpora are excluded.
This is not a complete workspace backup. Keep the original backup file.

[The frozen v1 format](handoff/betty/casting-9b-01/FORMAT.json) specifies exact
inventory, content and per-file SHA-256, 24 MB JSON / 16 MB decoded / 8 MB per-file /
2,048 file limits. Paths are confined to known collection forms; source and
archived renderer bytes are data, never executed. Unknown schemas, inconsistent
originals, unsupported stored forms and existing collection IDs or exact names
are refused. Checksums are consistency checks, not sender authentication or
proof of source truth. Native source eligibility and delivery rules still apply.

Restore validates an isolated staged store before reserving a new directory;
atomic registry replacement activates it last. An application-level commit failure
rolls back the new directory and retains prior active collections. The contract is
a quiescent single operation, without power-loss or concurrent external-writer
durability claims. Browser IDBFS flush failure stops the worker and requires a
reload to inspect durable state. No implicit retry is performed.

Qualification status and retained first outputs are recorded in
[the 9B run](handoff/betty/casting-9b-01/PLAN.json); publication of this API alone is
not a passing result or evidence of independent user evaluation.
