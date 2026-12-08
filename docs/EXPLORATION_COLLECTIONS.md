# Browser exploration collections

Last reviewed: 2026-12-08. See [current status and result-to-test index](CURRENT_STATUS.md). Dates and numeric results in historical validation sections retain their original scope; this review is not a rerun or independent certification.

Package role: [how this part fits Combined MPLPB](PACKAGE_GUIDE.md#connections-and-acquisition). Collection capture/import precedes eligibility and does not authenticate testimony.

Open “Build and search your MPLPB collections” and create a named MPLPB. Select
it in the corpus selector. Wikipedia searches run in chat; importing a title adds
its pinned main revision slot to that collection. The existing shared imported
topics collection remains available, as do all bundled corpora.

For local material, choose **Use my documents**, create or select a collection,
then paste text or choose a UTF-8 `.txt` or `.md` file. The chooser reads text in
the browser and puts it in the reviewable text field. With the URL blank, Import
seals the supplied text under a local content identifier and makes no web request.
Local imports withhold external delivery and record unknown authorship, like other
user-supplied captures. The hash pins the submitted UTF-8 text. Use **Review
imported source** to read the eligible sealed page before asking a question.

Send `search TOPIC` to build a new independent collection. Wikipedia mode captures
the first search result's pinned revision and follows literal wiki links breadth-first,
up to five pages, ten page requests and depth two. `find TOPIC` lists candidates for
manual exact-title import. Search rank and links do not prove semantic relevance.

Web mode uses the separately configured [hosted crawler](../crawler/README.md).
It searches Tavily or Brave, fetches public HTML/plain text and follows bounded
same-origin links. The browser verifies returned byte hashes and builds local pages.
Without the backend URL/token it refuses, rather than silently using Wikipedia.
The token is held only in the tab, outside saved chats; the provider key stays on the
server. A crawl record pins limits, source captures, server times, links and failures.
General-web deployment is not part of GitHub Pages deployment.

“Search web” also opens Bing for manual research. Explicit browser URL imports still
require CORS; pasted text remains labelled supplied. Desktop mode supports pasted
sources and Wikipedia exploration; hosted web crawling is a browser operation.

Each capture records a source URL or local content identifier, UTC observation date, raw SHA-256, derived text
SHA-256 and transport. HTML scripts/styles/head text are excluded from the derived
body. Raw captured HTML is never executed. Authorship stays unknown, origin machine,
external delivery withheld. The pins establish recorded bytes, not truth, identity,
semantic relevance or a Wikipedia revision. Sources at different URLs with the same
title remain separate and can correctly trigger ambiguity. A refreshed source at
the same URL/title writes a successor; previous pages and captures are retained.

Each collection has its own chat pointer and saved session. The chat view has a
scrolling transcript, distinct user/assistant messages and a composer. Enter sends;
Shift+Enter inserts a newline. All engine calls continue through the Python reader.
Saving finishes before the browser acknowledges an operation. Refresh restores the
session and marks old answers historical. Clearing browser storage can erase saves;
export important transcripts. There is no promise against browser storage eviction.

Restart MPLPB clears the selected chat, retaining its sources. Reset selected
collection requires confirmation, removes the active collection and its sessions,
and retains its prior source files in a local reset archive. Other collections and
bundled corpora are preserved. The collection limit is 32; session/turn limits still
refuse without automatic deletion. Source text is limited to 100000 characters,
downloaded payloads to 2 MB. Desktop JSON requests retain the smaller HTTP size limit.

The registry, capture manifests, raw source bytes and page inventory are pinned.
Tampering refuses rather than silently serving inconsistent source data. A failed
write can leave retained files that fail validation; no automatic repair is claimed.
No evaluation probe, published wiki capture or live evaluation score is rewritten.

Walk back: revert the collection UI/store/bridge change together. Prior desktop
corpora and shared topics are untouched. Preserve or export browser saves first;
old builds cannot understand the new collection selector. Source archives and saved
slots belong to the origin where the browser build was opened.

## Clear some or all collections

Open Build and search your MPLPB collections, then Clear saved MPLPBs. Tick named
collections and choose Clear selected MPLPBs, or Clear all my collections. A
confirmation lists the affected collections. Bundled corpora and the separate
legacy imported-topics collection are excluded. The chosen collections and their
chats leave active state; prior source files and session snapshots stay in local
archives. This is a workspace clear, not a browser-storage purge. No archive
restore of those reset archives is provided yet. The separate portable source-collection v1 backup is described below. Failed registry writes roll moved collections back.

## Portable source-collection backup and restore

Under Build and search, open **Back up or restore one source collection**. Download the selected collection, keep that JSON file, then explicitly choose it and select **Validate and restore backup** in the destination. Existing IDs or exact names refuse without overwriting. Original captured bytes, pages/revisions and required source history are preserved. Global saved chats/session notes, credentials, other collections, specialist databases and browser profiles are excluded; this is not a workspace backup or reset-archive restore. Native source/delivery checks remain. See [format/API limits](../JAVASCRIPT-API.md#portable-source-collection-backup-v1) and [first results and separate retest](../handoff/betty/casting-9b-01/RESULTS.md). The original ordinary-color-question refusal remains; backup does not expand question understanding.

> Update 2026-11-16: The [public 52-case evidence suite](PUBLIC_EVIDENCE_TESTS.md) and [bounded expert relation path](HISTORICAL_EXPERT_PATH.md) document the current update. Prior dated measurements and preserved historical sources retain their original scope; this note does not rerun or revise them.
