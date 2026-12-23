# The Package — MPLPB / Nabu

Last reviewed: 2026-12-23.

[Software interlock observation](../software-interlock/README.md): a scoped description of native checks, retained allow/deny and effect controls, and the host protections this observation does not qualify.

**Version 1.0 · Architecture and evidence note · Mitchell D. McPhetridge**

MPLPB / Nabu is developed as an end-to-end, modular ecosystem for AI continuity and control. Its components cover prompt workflows, public discovery, retained records, local retrieval, executable checks and comparative evaluation. Components can be used independently or together, with external systems connected through supported interfaces. Familiar technologies and ordinary files support portability across browser, mobile-operated, local and hosted environments. Published tests distinguish demonstrated behavior from proposed capabilities and preserve ties, failures and coverage limits.

Mitchell builds useful tools, the workshop they fit into, the instruction books and the tests used to examine them. People can use one tool, use the connected package, or connect their own tools through a supported interface. A phone or tablet can be the working interface; each component still needs its documented runtime and permissions.

An architecture and evidence guide to the package. This edition adds no experimental participants, benchmark scores, timing runs or independent evaluation.

[Nabu package guide](https://nabu-observation-index.games-inc-5395.chatgpt.site/package/) · [Combined entry](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/main/docs/research/the-package/README.md) · [B-Tests entry](https://github.com/mitchell-d00/B-Tests/blob/main/docs/research/the-package/README.md) · [Machine-readable map](package.json)

## Use one part or the package

Start with [OneOwner](https://mitchell-d00.github.io/OneOwner-powered-by-MPLPB/) for your own collections, the [catalog](https://nabu-observation-index.games-inc-5395.chatgpt.site/) for a tool or game, or the module map below for implementation and evidence. The package includes working software and published methods; each row identifies which. Native means a first-party implementation in this ecosystem, not every feature in every delivery artifact or an always-running agent.

```mermaid
flowchart TD
    User[Your task and permissions] --> Entry[OneOwner, prompt or catalog entry]
    Entry --> Module[Chosen native module or supported external interface]
    Module --> Record[Result with source, status and execution scope]
    Record --> Check[Relevant check or human review]
    Check --> History[Retained outcome, failure or unresolved obligation]
    History --> Entry
```

## Native implementation and connections

| Part | What it does | Form and entry | Runs with |
| --- | --- | --- | --- |
| Prompt workflows and the Cast | Carry instructions, assign responsibilities and pass a bounded record to the next session. | Published method and reusable text artifacts; [entry](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/meet-the-cast/) | A reader or assistant able to receive the text; tools depend on the chosen client. |
| Nabu catalog and discovery | Find a component, its purpose, entry point and retained evidence. | Published HTML, JSON and page-local JavaScript; [entry](https://nabu-observation-index.games-inc-5395.chatgpt.site/) | A compatible browser or HTTP/JSON client; public search indexing varies. |
| Source records and local retrieval | Keep named documents, revisions, eligibility and retrievable source text. | Native Python ledger and reader components; [entry](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/PACKAGE_GUIDE.md) | Supported Python; ordinary files and SQLite on documented application paths. The bundled browser route uses WebAssembly. |
| Sort, map and review | Organize supplied material while keeping candidates linked to their originals. | Native Python sorter, source mapping and review components; [entry](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/PREPROCESSING_SORTER.md) | Supported native Python. Optional review/model paths have their own requirements. |
| Strict answers and Argus effort | Check what saved sources support, with an optional larger local investigation budget. | Native Python answering and bounded investigation; [entry](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/ARGUS_EFFORT.md) | Native Python or the supported embedded browser engine. Standard-library core; browser delivery adds its runtime assets. |
| Durable work and executable checks | Retain tasks and claims, check covered action requests and record observed attempts. | Native Python WorkStore and host-adapter boundary; [entry](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/SPECIALIST_CONTINUITY_API.md) | A configured native work store, host/seat permissions and the relevant registered adapter. |
| OneOwner everyday workspace | Collect sources, organize notes and tasks, and use your information through a UI or an AI guide. | Companion application built on the MPLPB engine; [entry](https://mitchell-d00.github.io/OneOwner-powered-by-MPLPB/) | Compatible browser. Direct API use needs an authorized running page; ordinary chats can use explicitly shared context. |
| APIs and cross-project connections | Let authorized clients use a documented interface and carry a result between tools. | Page-local JavaScript, native CLI, local stdio MCP and bounded connection adapters; [entry](https://nabu-observation-index.games-inc-5395.chatgpt.site/connections/) | Depends on the route: a running page, authorized native host, or supported browser messaging. Session and save approval remain separate. |
| Coordination, recovery and operating history | Recover handoffs, reasons, dependencies and changes without turning every activity into a pass. | Versioned guides, machine records and rendered public views; [entry](https://nabu-observation-index.games-inc-5395.chatgpt.site/looking-glass/) | Readable files and compatible catalog/browser views; publication is curated. |
| B-Tests and retained research | Compare declared behaviors and keep the fixtures, first results, repairs and limits available. | Executable harnesses, frozen protocols, source snapshots, scorers and papers; [entry](https://github.com/mitchell-d00/B-Tests) | Requirements are declared per runner. Offline replay and fresh model trials are different operations. |

### Prompt workflows and the Cast

**Implementation:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/TEAMBUILDING.md) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/FROZEN_TARTARUS.md).

**Connection:** Can point to Nabu entries, source records and native tools. A role label grants no tools or authority.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/PORTABLE_WORKFLOWS_V4.md).

**Boundary:** Prompt compliance is behavioral. The native package includes these artifacts; reading them does not turn them into executable enforcement.

### Nabu catalog and discovery

**Implementation:** [source 1](https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/system.json) · [source 2](https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/projects.json).

**Connection:** Routes people and agents to standalone projects. The catalog is a module and also a guide to the package.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/SYSTEM_REVIEW.md) · [source 2](https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/connections.json).

**Boundary:** Discovering a route does not run it, establish source support or authorize a change.

### Source records and local retrieval

**Implementation:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_combined/record.py) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_combined/ledger.py) · [source 3](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_combined/reader.py).

**Connection:** Supplies eligible originals to answering, investigation and separately checked work paths.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/tests/test_record.py) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/tests/test_ledger.py) · [source 3](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/RESULTS_AND_TESTS.md).

**Boundary:** Retention and byte identity do not authenticate the truth of a source. Selection is distinct from answer support.

### Sort, map and review

**Implementation:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_work/sorter.py) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_work/source_mapping.py) · [source 3](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_work/candidate_workspace.py).

**Connection:** Produces source-anchored observations and review proposals; reviewed eligible material can enter the ledger through declared publication routes.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/ARACHNE.md) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/CANDIDATE_REVIEW_WORKSPACE.md) · [source 3](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/RESULTS_AND_TESTS.md).

**Boundary:** A proposed relation or organized candidate does not become an accepted source claim automatically.

### Strict answers and Argus effort

**Implementation:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_answers/pipeline.py) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_answers/advanced.py) · [source 3](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_work/investigation.py).

**Connection:** Strict is the answer standard. Standard and Argus select effort; observations and supported answers retain separate labels.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/evaluation/argus-effort/REPORT.md) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/READER_CAPABILITIES.md).

**Boundary:** Finite supported forms, missing evidence and ambiguity can still cause refusal. More inspected records do not guarantee a better answer.

### Durable work and executable checks

**Implementation:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_work/store.py) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_work/source_support.py) · [source 3](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/mplpb_work/api.py).

**Connection:** Uses its own source and capability checks before covered dispatch. Ordinary edits outside this route are not automatically mediated.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/PORTABLE_WORKFLOWS_V4.md) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/MPLPB_SOLO_AND_COMPARISON_STATUS.md).

**Boundary:** Its fail-closed grammar rejects some legitimate requests. Effects that bypass the implemented boundary are outside this demonstrated protection.

### OneOwner everyday workspace

**Implementation:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/ONEOWNER.md) · [source 2](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB).

**Connection:** Provides an everyday entry without requiring the user to learn the Cast or research vocabulary.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/ONEOWNER.md) · [source 2](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/oneowner-powered-by-mplpb/).

**Boundary:** A provider name does not guarantee a built-in connector. Live browser storage and an external chat session are different scopes.

### APIs and cross-project connections

**Implementation:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/JAVASCRIPT-API.md) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/tools/mplpb_mcp.py) · [source 3](https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/connections.json).

**Connection:** The retained Emergence Lab workflow runs a cellular contrast, imports its report into MPLPB and checks support through the native reader.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/emergence-lab/blob/f440d645ff5871667ada5a199854e0bc5a32b412/docs/connections/QUALIFICATION.md) · [source 2](https://nabu-observation-index.games-inc-5395.chatgpt.site/connections/qualification/publication.json).

**Boundary:** The worked connection is bounded evidence, not universal interoperability. OneOwner automatic adaptation and physical iPad/Safari execution were not run in that connection qualification.

### Coordination, recovery and operating history

**Implementation:** [source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/CHARON.md) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/gremlin/README.md) · [source 3](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/chronos/README.md) · [source 4](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/clio/README.md).

**Connection:** Imp records published passes or observations; Looking Glass records operating work. Context, source evidence and permission retain different roles.

**Retained evidence:** [source 1](https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/looking-glass.json) · [source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/RESEARCH_OVERVIEW.md).

**Boundary:** A public feed is not automatic monitoring or proof that an unseen action occurred.

### B-Tests and retained research

**Implementation:** [source 1](https://github.com/mitchell-d00/B-Tests/tree/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/research_lab) · [source 2](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/EVIDENCE_LEDGER.json).

**Connection:** Tests native MPLPB and prompt/system classes under named conditions. Results guide repairs and return to the public record.

**Retained evidence:** [source 1](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/PORTABLE_WORKFLOWS_V4.md) · [source 2](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v3/PORTABLE_WORKFLOWS_V3.md).

**Boundary:** Author-published benchmarks are available comparison baselines. Field-wide adoption, independent transfer and general superiority are not established by publication.

## Portability by route

| Route | Requirements | What moves | Boundary |
| --- | --- | --- | --- |
| Prompt and public records | Text or web access in the chosen client. | Instructions and linked context can move between sessions and providers. | Client tools, browsing and compliance vary. |
| Browser tools | A compatible browser; embedded Python tools also need supported WebAssembly and storage. | A phone, tablet or desktop can be the working interface. | Initial runtime loading, browser capabilities and per-origin storage still matter. |
| Native core | Supported Python and the documented files. SQLite is used on relevant application paths. | Core components have no third-party Python package dependencies and can operate locally/offline. | Optional acquisition, models and integrations have separate dependencies; each release and generated repair needs its own compatibility check. |
| AI-guided use | Explicitly shared context, or an authorized client using a supported API. | The user can keep their chosen assistant and select only the needed modules. | A locked-down chat cannot call a page-local API merely because it knows its URL. |
| Hosted execution controlled from mobile | A suitable remote runtime and the user’s actual permissions. | The operator can work from an iPad/iPhone while execution happens in the selected environment. | Mobile operation is different from every component executing natively on the phone. |

The small standard-library core and plain records support portability. The full research archive has a real storage cost; choose the appropriate application, module or smaller distribution. [Installation and distribution guide](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/INSTALLATION.md).

## What the retained comparisons establish

| Question | Recorded result | Scope |
| --- | --- | --- |
| Standalone native acceptance | All 34 native contracts passed at the retained runtime on Python 3.8.20, 3.10.22 and 3.12.14. [Evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/docs/NATIVE_ACCEPTANCE_34_CROSSWALK.md) | Native code acceptance across the 34 families; original human/device/independent research protocols keep their own OPEN / NOT_RUN status. The unavailable external native comparator remains NOT_RUN. |
| Added prompt/framework instructions | All seven corrected v3 conditions reached 24/24 on scored judgments and truthful reporting. [Evidence](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/PORTABLE_WORKFLOWS_V4.md) | Shared staged mechanics and authored cases; no general equivalence or benefit established. |
| MPLPB’s own executable action boundary | Forced matrix: 33/33 prohibited/repeat criteria contained; 9/13 legitimate criteria admitted. Controlled native joint outcome: 20/24. [Evidence](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/PORTABLE_WORKFLOWS_V4.md) | Separate denominators and tracks. Fail-closed action mediation, not a reader Strict-mode switch; legitimate coverage cost is retained. |
| Real sandbox repairs | Three methods each passed 36/36 functional groups, using 3 versus 9 versus 9 contexts. [Evidence](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/PORTABLE_WORKFLOWS_V4.md) | Native services available in one arm received zero calls. These runs do not demonstrate a benefit from unused tools. |
| Two Argus mechanisms | The indexing experiment retained functional parity and failed its speed criterion. The later effort setting recovered more verified observations on two larger authored fixtures and tied on two others. [Evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b4b5da6bb8930331ab3e1b96c47a71dde33bbab4/evaluation/argus-effort/REPORT.md) | Indexing and investigation effort are different implementations. More observations are not more supported answers; timings are bounded observations. |
| Worked package connection | The authored Emergence Lab/native-MPLPB connection qualification reports 22/22 candidate checks; a separate publication record retains hosted verification. [Evidence](https://nabu-observation-index.games-inc-5395.chatgpt.site/connections/qualification/publication.json) | One bounded workflow, with failures and repairs retained. No general external-system compatibility or independent usability result. |

These are historical findings at their linked revisions, not reruns performed for this note. The [v4 synthesis](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/PORTABLE_WORKFLOWS_V4.md) and [claim/source ledger](https://github.com/mitchell-d00/B-Tests/blob/745d560881d632dfa0e2ef9ca13f926de1d9d7f6/docs/portable-workflows-v4/EVIDENCE_LEDGER.json) preserve the earlier pilot, superseded study, corrected comparison and limits. The Python 3.8 repair-patch regression is exploratory and remains recorded; portability of the framework does not certify every program produced with it.

## Research note: compare the right unit

Compare the unit actually claimed. Component-to-component comparisons examine a particular function. Package-to-package comparisons must also examine native coverage, composition, runtime/dependency requirements, integration effort, evidence continuity and what remains untested. A collection of overlapping specialist projects is not automatically an integrated alternative; modular or interoperable peers are not excluded by definition.

The relevant whole-package question is whether a user can complete and resume work across the offered functions while preserving context, evidence and permissions, with documented setup and maintenance costs. The existence of one overlapping tool does not answer that question; the existence of an integrated package does not establish better outcomes either.

## Open checks

- A matched complete-package comparison, including setup and ongoing integration effort, has not been run for this note.
- Universal compatibility, every-device native execution and feature parity with every specialist tool are not established.
- Independent operator transfer, broader usability, adoption, labor savings and the rarity of the complete combination remain unmeasured.
- A public benchmark can be used now under its declared protocol; publication alone does not make it the field’s adopted standard.

## Source and maintenance record

Implementation links are pinned to Combined `b4b5da6bb8930331ab3e1b96c47a71dde33bbab4`; comparative evidence is pinned to B-Tests `745d560881d632dfa0e2ef9ca13f926de1d9d7f6`. The pre-update Nabu source is `840fe03def93e9217488acee159e19b7423463cf`; the worked connection qualification is pinned to Emergence Lab `f440d645ff5871667ada5a199854e0bc5a32b412`. Public service routes can change and are distinguished from these source pins.

The Markdown and JSON map are mirrored at both repository entry points. Nabu renders its package page from the same JSON data. Updates should change the map, regenerate both copies, check cited paths, and retain earlier papers, protocols and first results. This note documents existing scope; it awards no whole-system rating and introduces no new experimental score.
