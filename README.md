# Combined MPLPB / Nabu

**[Native growth, November 10–December 28](https://github.com/mitchell-d00/B-Tests/blob/c1d5e4df736dac8085cecd1656e5fadbb0625f9e/docs/research/native-growth-20261228/README.md):** shared dated source pin, November 11 public-repository account, five owned MIT projects, author-paper crosswalk and exact stress replay limits. [Mirrored archive withdrawals](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/main/docs/research/stress-revisit/HOSTING_SCOPE.json) preserve original hashes and grades.
Last reviewed: 2026-12-31.

Nabu is a pattern for turning a public collection of sources into a selectable catalog of standalone entries. Each entry keeps its own literal description, retained evidence, and independent entry point. You direct which pieces to include; the original research system is one instance, not a requirement.

[The Package — MPLPB / Nabu](docs/research/the-package/README.md) maps native parts, connections, portability and retained comparisons. Browse the [public catalog](https://nabu-observation-index.games-inc-5395.chatgpt.site/) to find a project, tool, game or record. Use one entry and its help without learning the research cast. The reader demo below is one selectable component. [Source-attributed reading comprehension](docs/READING_COMPREHENSION.md): bounded native classes for observation versus habitation, observer versus reporter, dates and source counts, preserving aliases, reference uncertainty and citations. [Language evidence](evaluation/reading-comprehension-02/REPORT.md) · [integration correction](evaluation/reading-comprehension-integration-01/REPORT.md).

## Collect and organize your own information

**[Open OneOwner — the everyday product](https://mitchell-d00.github.io/OneOwner-powered-by-MPLPB/).** Build collections of sources, notes, recipes, research and reference material; organize working notes and tasks, retain revisions, and check important answers against your saved pages. No research-cast vocabulary or language model is required for the core workspace.

Use OneOwner's UI directly, or let your usual AI guide the project you build. ChatGPT, Grok, Copilot, Meta AI, Claude, Gemini or another assistant can use your explicitly shared guide/context; authorized tool-enabled clients can use its documented API. Source support and writes remain with MPLPB. [Everyday-product guide and current release boundary](docs/ONEOWNER.md) · [OneOwner repository](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB).

## Try the research reader in 30 seconds

1. [Open the browser app](https://mitchell-d00.github.io/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/), choose **Chat logic · synthetic facts**, then open **Ask**.
2. Select **Strict: only supported source statements**. Type **What is Dungeons and Dragons?** and submit it with **Ask**.
3. Choose **Read source and sealed metadata** under the answer. The passage identifies it as a tabletop RPG. Close the source and ask **What time does the museum close?** to see **No supported answer**.

The app initially needs internet access to load. Its bundled example pages are synthetic demonstration material. [Browser and offline options](docs/INSTALLATION.md)

**Your documents.** Select **Use my documents**, then [create a collection and review your own text](docs/MPLPB.md#how-to-add-documents).

## Strict answers and Argus investigation

**Strict sets the answer standard. Standard and Argus set the investigation effort.** You can use Strict with either effort setting; selecting Argus keeps the same source-support rules.

| Setting | What it does | When to choose it |
| --- | --- | --- |
| **Strict** — evidence standard | Returns a supported answer with eligible source evidence, or preserves a partial result, conflict or refusal under the reader's bounded rules. | Check what your saved pages support. |
| **Standard** — default effort | In Ask, performs the normal Strict query without an additional investigation. | Start here for a quick source check. |
| **Argus** — deeper effort | Keeps the Strict result and can inspect more local records and declared links, showing additional verified observations separately. | Investigate an unresolved question or follow an evidence trail. |

**In the browser:** open **Ask**, keep **Evidence standard → Strict**, then choose **Investigation effort → Standard** or **Argus**. Argus can inspect up to **24 records**, **3 link hops** and **800,000 source characters**. These are ceilings: an already-supported answer does not trigger unnecessary investigation.

More investigation may take longer and recover more evidence; it does not guarantee a better answer or relax Strict's proof rules. Additional observations are not automatically supported answers. Missing evidence, ambiguity and reader limitations can still leave the question unresolved. Argus uses the local collection, without a web search, provider call or deliberate delay.

**From the terminal:** use the advanced coordinator to select either effort explicitly:

```sh
python -m mplpb_answers advanced /path/to/ledger "Your question" --effort standard --json
python -m mplpb_answers advanced /path/to/ledger "Your question" --effort argus --json
```

The coordinator's automatic follow-up routing and smaller Standard investigation budget are described in the [Argus guide, including Python and JavaScript API examples](docs/ARGUS_EFFORT.md). [Retained comparisons and limits](evaluation/argus-effort/REPORT.md) distinguish this investigation setting from the retained [Argus indexing timing failure](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/RESULTS.md) and the separate [PR relationship watcher](docs/argus/README.md).

## Choose a route

- **Collect, organize and use your own information.** [OneOwner](https://mitchell-d00.github.io/OneOwner-powered-by-MPLPB/) is the everyday workspace, usable directly or with your AI as a guide.
- **Find something useful and explore it.** [Catalog and guide (Nabu)](https://nabu-observation-index.games-inc-5395.chatgpt.site/) for public visitors, users and watchers.
- **Use your documents and check answers.** [Read the ledger (Shamash)](docs/MPLPB.md) for installation, importing text and inspecting citations.
- **Build, test or inspect experiments — optional.** [Research and development (Enki)](docs/EXPERIMENTAL_LAB.md) for developers and researchers.
- **Understand the approach and its limits — optional.** [Method guide (Nisaba)](docs/research/mcphetridge-method/README.md) for the research method and retained evidence.

Start with the plain description; the function follows, then an optional name to remember it. [Repository and archive counts](docs/REPOSITORY_MAP.md) describe reading scopes, not required downloads. [Compact installation](docs/INSTALLATION.md#wheel-and-command-line-tools) excludes the research archive.

## Try it from the terminal

In a new, empty directory on macOS or Linux, use Python 3 with `venv` and pip:

<!-- quickstart:start -->
```sh
python3 -m venv .venv
. .venv/bin/activate
python -c "import urllib.request; urllib.request.urlretrieve('https://mitchell-d00.github.io/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/downloads/mplpb-native.zip', 'mplpb-native.zip')"
python -m zipfile -e mplpb-native.zip mplpb-native
python -m pip install --no-index mplpb-native/combined_mplpb-2.1.0rc1-py3-none-any.whl
mplpb-combined write demo-ledger --title "Museum hours" --scope "museum hours" --body "Name: Riverside Museum

Opening time: 09:00."
mplpb-combined ask demo-ledger "What time does Riverside Museum open?"
mplpb-combined ask demo-ledger "When does Riverside Museum close?" --record-id DOC-0001 --field "Closing time"
```
<!-- quickstart:end -->

`--body` takes plain text. A blank line keeps the name and opening time in
separate paragraphs so the reader can verify both fields. `--title` and
`--scope` supply metadata. The closing-time command checks a specific field
with `--record-id` and `--field`.

Expected answer lines (the command also prints diagnostic and source-scope notes):

```text
SUPPORTED ANSWER
Museum hours

  Name: Riverside Museum
  Opening time: 09:00.
```

The final command instead begins:

```text
NO SUPPORTED ANSWER
Not in the corpus.
```

That refusal exits with code **3**; the supported answer exits with **0**.
The write command reports `wrote DOC-0001` plus its file and content hash.
[Exact clean-install transcript and verification](evaluation/newcomer-navigation/README.md)
· [Direct wheel, small source ZIP and other installation options](docs/INSTALLATION.md) · [User guide](docs/MPLPB.md)

**Central engineering idea: make a claimed outcome answerable to retained evidence, and preserve the mismatch when they disagree.** [Research overview and goals](docs/RESEARCH_OVERVIEW.md). [Repository parts, sizes and file counts](docs/REPOSITORY_MAP.md).
[Public description and operating boundaries](docs/PUBLIC_DESCRIPTION.md) · [Full environment](docs/COMBINED_MPLPB.md) · [Project history (Clio)](docs/clio/README.md) · [Coordination board](handoff/CHATGITTY_CAST_HANGOUT.md)

[M notes: artifact-carried continuity](handoff/M_CONTINUITY.md#artifact-carried-public-continuity) · [Provisional naming and recursive decomposition](handoff/M_RECURSIVE_DECOMPOSITION.md) · [TeamBuilding procedure](docs/TEAMBUILDING.md#artifact-carried-continuity-and-re-entry). These record method and direction; they are not new fresh-agent test results.

## Shipped modular components

Nabu is the modular product catalog and user guide. Choose a cast role, tool, game or method and adopt as much or as little as needed, with each component’s documented prerequisites. Combined MPLPB demonstrates the full system being used to build and maintain MPLPB under human direction.
Plain explanations lead; literal functions follow, with optional names and illustrations as memory aids. [Function and name guide](docs/USER_COMFORT_MAP.md). [Source-to-question mapping (Arachne)](docs/ARACHNE.md). [Audit and reconciliation (Themis)](docs/THEMIS.md). [What is the product?](handoff/M_MODULARITY_IS_THE_PRODUCT.md) · [Product definition JSON](.well-known/product.json).

<a href="https://nabu-observation-index.games-inc-5395.chatgpt.site/"><img src="docs/assets/nabu-tablet.webp" alt="Cuneiform tablet illustration for Nabu" width="440"></a>

[Inspect the evidence](docs/TESTING_APPARATUS.md) for frozen tests, results and custody. [Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with the dependency map and timeline.

[Responsibility and distribution map](docs/RESPONSIBILITY_BOUNDARIES.md) · [Component map](docs/COMPONENT_MAP.md) · [Standalone tools](docs/MPLPB_STANDALONE_TOOLS.md)

## Method note

Keep the first failure with its tested version. Make the fix separately, repeat the failed check, then run regression checks. Pin the tested code, inputs and receipts, and record what shipped. Describe current capability from the latest tested result; retain earlier misses beside their repairs. A pass covers its tested conditions. [Follow a fix and its regression record](docs/SYSTEM_REVIEW.md#follow-a-fix-and-its-regression-record).

[Nisaba’s reader guide](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/explore-the-method/) · [McPhetridge Method](docs/research/mcphetridge-method/README.md) · [Research arc, 2024–2026](docs/research/arc-2024-2026/README.md) · [B-Tests harness and papers](https://github.com/mitchell-d00/B-Tests)

## What can I do today?

- **Ask about supplied documents.** Get cited record fields, hours, roles and prices, with supported Sunday follow-ups.
  [Current forms and December 12 replay](docs/READER_CAPABILITIES.md) show working examples, repairs and remaining wording limits.
- **Keep documents and revisions.** Stored records support continuity; a later
  session must retrieve them to use them.
- **Inspect uncertainty.** See checked parts, competing evidence and unresolved
  questions. A source statement is not an independently verified fact.
- **Use local tools.** Choose the browser, Python command line or desktop
  application. Optional model assistance has separate labels and requirements.

The reader recognizes declared question families. Citation validation checks the quoted span
against eligible source bytes at the cited revision. Native proof checks
whether the passage supports the claim under the reader’s rules. Outside-world
truth requires independent evidence.
[Capabilities and limits](docs/MPLPB.md#answers-and-their-limits)

## Pruning keeps the record

Pruning withholds a candidate; it preserves its source, first failure, decision and revision. Start from a name or purpose in [Nabu](https://nabu-observation-index.games-inc-5395.chatgpt.site/), then follow the [dependency map (Gremlin)](docs/gremlin/README.md), [timeline (Chronos)](docs/chronos/README.md) and [possible-paths index (Janus)](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f0c19799549b3a0eb7215db3559388d20d7ead39/docs/JANUS.md) to recover the pinned record. Finding a possible path grants no source support or execution authority. [Pruning and recovery guide](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/pruning/) · [Papers with pinned evidence and offline reproduction](docs/papers/README.md).

## Follow an answer to its source

The opening-time answer in **DOC-0001** quotes the name and time from the
body and prints its citation. Use `--verbose` for more detail or `--json` for
structured results and exact citation coordinates.

```sh
mplpb-combined ask demo-ledger "What time does Riverside Museum open?" --json
```

Each entry in `answer_contract.claims[].citations[]` includes a quote, source
identifier, revision hash and text coordinates. The browser shows supporting
passages with its answer. [Adding documents and inspecting citations](docs/MPLPB.md)

## Limitations and evidence

**Current record · 28 December 2026.** [Historical stress revisit](evaluation/dpercent-revisit-01/REPORT.md) · [Native wording repair](evaluation/question-framing-01/REPORT.md) · [Deep-past recovery replay](docs/research/deep-past-recovery/README.md) · [Cryptid/Bunyip/BB expansion](evaluation/cryptid-expansion-01/REPORT.md) · [Current evidence guide](docs/research/evidence-consolidation/README.md) · [64-configuration native round](evaluation/composed-boundaries-02/README.md) · [Live continuity and completed cleanup](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/bf28d1dd68e4ce85bb92f768b13ad011b1715855/docs/testing/workspace-continuity-20261221/README.md) · [Nabu evidence page](https://nabu-observation-index.games-inc-5395.chatgpt.site/observations/2026-12-21-continuity/). The same 64 authored native configurations passed on Python 3.8/3.10/3.12 on one Linux host; the live same-chat recovery/cleanup case has a separate operating receipt. Historical grades and the seven remaining comparison questions keep their scopes.

> **Reviewing the whole system?** Start with [Nabu’s full catalog](https://nabu-observation-index.games-inc-5395.chatgpt.site/), then [MPLPB’s project entry](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/mplpb/) and the [review guide](docs/SYSTEM_REVIEW.md). Nabu is the catalog; MPLPB is one project in it; the ledger is one MPLPB component. Report intent, path/help coverage and scoring criteria. Ordinary use needs only your chosen path.

Complete answers cover the obligations the reader checked. Partial answers leave named parts unresolved. Conflicts preserve competing source claims. Refusals can mean missing evidence **or a reader limitation**; inspect the source when it matters.

Experimental results apply to their tested cases. Detailed measurements, version
pins and remaining misses live in the [Test Index](docs/TEST_INDEX.md), [standalone34 native contracts](docs/NATIVE_ACCEPTANCE_34_CROSSWALK.md), the
authoritative test inventory, and its linked reports. Human onboarding execution
is still **NOT_RUN**. [Current technical status](docs/CURRENT_STATUS.md) · [Executed native tests and comparison status](docs/MPLPB_SOLO_AND_COMPARISON_STATUS.md)

For integration and review: [MCP](docs/MCP_AGENT.md), [browser helper](docs/FREE_PUBLIC_HELPER.md), [reference corpus](reference_corpus/README.md),
[architecture](docs/PACKAGE_GUIDE.md), and [full technical reading guide](README-TECHNICAL.md).
Implementation files, commands and retained evidence remain at their existing paths.

<a id="combined-mplpb"></a><a id="deterministic-training-loop"></a><a id="train-a-rule-with-the-coordinator"></a><a id="how-it-decides"></a><a id="advanced-mplpb"></a><a id="train-a-deterministic-rule"></a><a id="work-with-your-own-material"></a><a id="directions-for-an-ai-to-inspect-the-full-combined-mplpb-package"></a><a id="read-in-this-order"></a><a id="open-the-actual-modules-and-tests"></a><a id="verify-these-boundaries-in-code"></a><a id="research-and-development"></a><a id="contributor-coordination"></a>

Earlier technical sections are preserved in [the technical README snapshot](README-TECHNICAL.md). Original project material is available under the [MIT License](LICENSE). Third-party material retains its own notices. See [license scope and retained grants](LICENSE_SCOPE.md).
