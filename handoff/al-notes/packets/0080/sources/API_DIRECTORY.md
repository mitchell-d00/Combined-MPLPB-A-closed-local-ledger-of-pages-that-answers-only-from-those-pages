# APIs and project routes

Last reviewed: 2026-12-04.

These interfaces connect different runtimes. Choose the one available to your
client; a repository URL, cast name or source pin grants no additional access.
[Machine-readable directory](../.well-known/interfaces.json) · [Public manifest](../.well-known/mplpb.json).

| Interface | What it actually does | Requirements and limits |
|---|---|---|
| [public-discovery](../.well-known/mplpb.json) | read manifest, read public eligible-page snapshot | static HTTPS GET. Public metadata and bundled external-profile pages only; no live engine call or private visitor data. |
| [browser-javascript](../JAVASCRIPT-API.md) | ready, handshake, betty, al, relay, getState, retrieve, listCorpora, query, listPages, readPage, getHistory, chat, resumeChat, exportChat, resetChat, createCollection, importSource | window.MPLPB in the opened application page. Standalone browser build uses Python/WebAssembly and local IndexedDB; native desktop uses its loopback Python server. Network acquisition is explicit and separately configured. |
| [terminal-bridge](../tools/mplpb_agent_bridge.mjs) | --handshake, --betty, --al, browser-backed query/chat/pages/read | Node CLI plus optional browser page context. Metadata is readable over HTTP. Live engine operations need an opened browser context. There is no --eleos flag. |
| [native-http](../tools/ledger_ui.py) | state, query, chat, page inspection, session operations, collection creation, supplied-text import, Al/Betty coordination metadata | native App loopback HTTP. Local application API, not a hosted GitHub Pages query service. Existing validation and origin/host restrictions apply. |
| [local-mcp](../tools/mplpb_mcp.py) | mplpb_status, mplpb_collections, mplpb_pages, mplpb_read_page, mplpb_ask, mplpb_chat, mplpb_session | local stdio MCP. Host-authorized collections, fixed delivery profile and bounded sessions. No acquisition or source-management tool; no remote HTTP MCP endpoint. |
| [specialist-work](../docs/SPECIALIST_CONTINUITY_API.md) | snapshot, handoff, put, transfer, end, execute | opt-in POST /api/work. Requires scoped bearer seat capability and explicitly configured work/executor state. The ordinary CLI does not configure an executor. |
| [crawler](../crawler/README.md) | bounded source acquisition | separately deployed authenticated POST /crawl. Requires its own service deployment/access configuration. GitHub Pages does not deploy this worker. |
| [legacy-image-studio](../parts/image/studio/server.py) | GET /api/status, POST /api/key, POST /api/generate | separate local image studio HTTP. Separate legacy component, not a browser MPLPB method or hosted Nabu endpoint. Its source bytes are preserved. |
| [nabu](https://nabu-observation-index.games-inc-5395.chatgpt.site/developers/) | browse projects, discover paths/cast/help/capabilities, inspect dated evidence, locate published turn receipts | static public HTTPS JSON and catalog JavaScript. Read-only index/FAQ and published records. It does not spawn agents, run experiments, grant authority or expose private sessions. |
| [b-tests](https://github.com/mitchell-d00/B-Tests) | research/test-index.json, research/test-inventory.jsonl | static repository test indexes. Retained external harness materials and evidence; no hosted test-execution API is advertised. |

## Cast, paths and help

Shamash is Use, Enki is Experiment, Nabu is Look, and Nisaba is Method.
[Route definitions](../.well-known/interfaces.json) link each intent to its public
entry. [Nabu’s API guide](https://nabu-observation-index.games-inc-5395.chatgpt.site/developers/)
publishes system, path, cast, help and capability records alongside its project,
archive, illustration and dated turn records.

Al reviews evidence. Betty implements authorized work. Outside is the research
sounding board. [Eleos](eleos/README.md) is the dedicated help and user comfort
guide, with a FAQ and teaching at the user’s pace. `Run Al` and `Run Betty`
select work steps; `Be Eleos` selects help. The existing browser, terminal and
local HTTP coordination methods expose Al/Betty metadata. There is no
`MPLPB.eleos()`, `--eleos` flag or model-execution API added by the help guide.

Nabu’s FAQ can be read without write access. A session needs browsing or pasted
public source material to recover a documented role. Manual relay and actual
session permissions remain in force. Cast artwork is a mnemonic, not evidence
that a component ran.

## State and freshness

Repository revisions, catalog snapshots, source review dates, turn receipts and
site versions are separate clocks. Check the current PR head for an active draft.
The native browser handshake lists its implemented asynchronous operations from
the actual method table; `help()` and `functions()` are synchronous inspection
helpers. `mplpb_status` retains its local MCP restrictions and provides discovery
links without adding a network or source-writing tool.

Imp monitors published open receipts, not private sessions. A static bootstrap
and dated Clio map retain their own coverage; neither becomes current merely
because this directory was reviewed. The original experiment reports and
frozen evidence retain their grades, omissions and source pins.

## Conversational cast discovery

Read [cast help](CAST_HELP.md) and [the starter registry](../.well-known/cast-help.json).
Every member uses Help me use NAME plus the repository address for read-only
questions, examples and teaching. This is documented assistant behavior, not
a new native, browser, HTTP, MCP or agent-dispatch operation.
