# Casting 9B — portable source-collection backup and validated restore

Last reviewed: 2026-12-08.

Ordinary implementation by Betty under Note0084 and assignment #266; implementation draft #267. This is a new feature qualification, not a rerun of original Journey9 or an independent user study.

## Result and retained failures

The implementation adds versioned JSON export and validated restore of **one source collection**, through the native local host, page-local JavaScript API and generated standalone workshop UI. It preserves the original collection ID/index entry, captured raw bytes/manifests, sealed pages/revisions, topic history and crawl record. Derived combined pages are rebuilt under native checks. Unknown stored forms or inconsistent originals refuse instead of being silently omitted.

The prospective [format](FORMAT.json) and [plan](PLAN.json) were frozen at `9796e680be2a2c65b169c8cdc8eaf4f179eadf83`. The first extracted candidate `bc2020f0d362530f1326c9d6a2889a58cf852b58` matched **22/24** native cases. That result is retained, not regraded. One earlier identical invocation accidentally used the original checkout cwd and is retained as an invalid-location setup attempt.

Case02 compared installation-specific absolute `reader.root` paths. Its original ordinary question, “What is the color of Café Orchid?”, is also unsupported by the unchanged reader in both installations. Case22's corruption fixture chose an amber retired page, so replacing violet changed no bytes. [The separate retest plan](RETEST-PLAN.json) records those two instrumentation corrections and the added known explicit-record-field positive. No answer engine was repaired or relaxed. The initial temporary native fixture directories were cleaned by unittest; the frozen source/inputs and original complete logs remain. The successful browser run below retains its actual original raw capture bytes, manifests and sealed pages inside the downloaded backup.

The separately pinned candidate `232aab0af6b155d479fbe3303b0a4fa7ea3d76e4` passed **25/25** corrected native controls. This includes the known positive “What is the color for record <actual current record ID>?”, with exact `Color: violet` citation. This is a developer-authored retest, not unseen or independent evaluation. The original ordinary-question miss remains explicit.

## Real transfer and compatibility

The complete tracked candidate ZIP has SHA-256 `9218c93c3405799672f35154d63698ea0d23afc55fbd59ee841fac2b3e77791f`; CRC, exact inventory and all **78,506** file hashes were verified before extraction. After testing every tracked extracted member still matched, with zero missing/changed files. The two earlier scoped archives omitted LICENSE and then llms.txt/report-pins fixtures; their setup failures are retained. They are not successful standalone or full regression runs.

The generated HTML's SHA-256 is `2aa0ee2f0a1077acea83cce155002a9f361d24ebe37491dff18e6b0b7100b742`, built using release-pinned Pyodide314.0.7. Cloud Chromium's administrator policy rejected file:// before any browser feature case. That first setup stop is retained. No browser policy was disabled. A separately recorded localhost HTML setup followed by offline product operations passed:

- An exporting browser context created UTF-8 synthetic sources, including a retained revision, and downloaded a backup using the actual workshop button.
- That context closed before a genuinely separate empty browser context was created on the **same machine**. The destination restored using the file chooser and restore button, then used the documented page API offline.
- All10 backup members, three sealed records and three raw captures matched exactly after restore and after opening a new page/worker on the destination's saved IndexedDB state. The exact positive quote/citation, absent-field refusal and external withholding matched. Duplicate restore refused without replacing the collection.
- The request log contains only localhost HTML/model-catalog setup requests and embedded blob assets. No external HTTP requests, source acquisition or model calls were observed. This does not claim a second physical device or a file:// pass in this Cloud environment.

Real native loopback HTTP export/restore/query and exact backup readback passed between two separate App stores; ID collision returned HTTP400. Existing affected collection/topic/policy/local-host/browser-bridge tests passed **60/60**. The first host attempt was denied a local socket in the default sandbox; authorized local-network execution passed. Existing JavaScript API parity, UI-script checks, browser save/transport checks and the full existing WebAssembly checker passed. Earlier API setup/permission attempts remain recorded separately. Installed-wheel packages were not changed; final hosted archive-first includes the existing packaging checks.

`VERIFY.py` separately rereads the saved outputs, independently recomputes envelope/member hashes and verifies original/restored/reopened equality, actual cited source text and source pins. [Its receipt](retest/saved-evidence-verification.json) is a consistency check of saved synthetic evidence, not an independent human judge or source-truth certificate.

## Boundary and remaining work

Global saved chats/session notes, credentials, specialist work databases, other collections, browser profiles and bundled corpora are **excluded**. This is not a complete workspace backup. The UI/API say so. No existing ID or exact collection name is overwritten or silently reassigned.

Restore decodes bounded known paths, checks integrity/native provenance in a separate staged store, exclusively reserves a new directory and activates it by atomic registry replacement last. Injected registry failure rolled back the owned new directory and preserved existing source collections/chats. Corruption, missing/extra/duplicate members, malformed inventory, schema/path/resource violations, invalid native seals and forged wider source authority were refused. Native source eligibility and delivery restrictions remain effective. Hashes do not authenticate the sender or prove truth. The contract assumes a quiescent single operation; power loss and concurrent external filesystem writers are outside this evidence. Browser storage eviction and IDBFS flush failure still require separate recovery; the existing worker stops on save failure.

Candidate CI and reporting-head required CI have separate observations. At initial evidence assembly the required archive-first/regression checks were pending, with no failure observed on232a. This document alone does not claim final acceptance; the exact reporting-head CI receipt on draft #267 must be checked. Early plan-only head9796 failed handoff/Gremlin freshness; those first failures are retained and no failed workflow was silently rerun.

Original Journey9 remains STOPPED_BEFORE_EXECUTION; Journey10 and Asclepius12–14 remain NOT_RUN. #241 custody/subject/key/judging/reveal stays held; #182's original failed experiment is unchanged. Original Mnemosyne/Charon closures, r1 stops, independent user/Outside/BOA NOT_RUN, and #160/#163/#237 open are preserved. No merge, release, deployment or next journey was performed. Next owner: Al reviews this bounded feature evidence; M decides what follows.

## Reproduce the developer retest

From an exact tracked archive of candidate232a, not a mutable working copy:

```sh
python -B -m unittest tests.test_collection_backup -v
python -B -m unittest tests.test_exploration_store tests.test_topic_chat_sources tests.test_policy_evidence tests.test_ledger_ui tests.test_browser_bridge -v
node tests/javascript-api.cjs
python -B tools/build_browser_runtime.py --core-archive PINNED_CORE.tar.bz2 --output PREVIEW/MPLPB.html
```

For the separately corrected browser harness in the reporting tree, use the same generated candidate HTML, start a loopback-only static server over PREVIEW and pass `--setup-url http://127.0.0.1:8767/MPLPB.html` to `tools/collection_backup_browser.py HTML NEW_OUTPUT_DIRECTORY`. Only local setup is online; each browser is set offline before ready/source/restore/query operations. The actual executed harness is retained in the reporting source and the localhost server output is included with the evidence. The untouched first native test source remains at its original commit; the original22/24 is not replaced by running current tests.
