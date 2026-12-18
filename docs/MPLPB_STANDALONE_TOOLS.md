# Choose a standalone MPLPB tool

Last reviewed: 2026-12-18.

The linked repository guide pins below retain the December 13 discovery snapshot. For the current everyday collection workspace, start with [OneOwner’s current guide](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB#readme); its release and APIs are separate from Combined.

Start with your task. Nabu is the public catalog and guide; Combined MPLPB is
the integrated demonstration. Each repository below is a selectable entry with
its own setup, evidence and release history. Names are optional memory aids.

[Open the task chooser in Nabu](https://nabu-observation-index.games-inc-5395.chatgpt.site/tools/)
· [Machine-readable relationships](MPLPB_STANDALONE_TOOLS.json)

| I want to… | Start here | Relationship to Combined |
| --- | --- | --- |
| Package a collection as an offline website | [Browser](https://mitchell-d00.github.io/-The-Local-Mirror-MPLPB-as-a-Self-Contained-Offline-Site/) · [MPLPB Local Mirror](https://github.com/mitchell-d00/-The-Local-Mirror-MPLPB-as-a-Self-Contained-Offline-Site) · [Guide](https://github.com/mitchell-d00/-The-Local-Mirror-MPLPB-as-a-Self-Contained-Offline-Site/blob/49349140155d2fc009ac00d541ba80f70b6210be/README.md) | An earlier independently runnable implementation is preserved in Combined under parts/local-mirror/. The current upstream repository and retained copy have separate revisions. |
| Ask a bounded local web | [Smart Local MPLPB](https://github.com/mitchell-d00/SMART-LOCAL-MPLPB-A-Retrieval-Bounded-Front-End-for-a-Local-Web) · [Guide](https://github.com/mitchell-d00/SMART-LOCAL-MPLPB-A-Retrieval-Bounded-Front-End-for-a-Local-Web/blob/356fd2a392750edc8438b55da6652f40cae15e54/README.md) | An earlier independently runnable implementation is preserved in Combined under parts/smart-local/. Its modes and teaching interface keep their own contracts. |
| Coordinate several writers and collections | [Swarm MPLPB](https://github.com/mitchell-d00/mplpb-swarm-scale) · [Guide](https://github.com/mitchell-d00/mplpb-swarm-scale/blob/7924f9ab0ae13fa5134ddd0b363c1f1d2416e047/README.md) | An earlier independently runnable implementation is preserved in Combined under parts/swarm/. Its concurrency and federation features are not automatically enabled in the current Combined reader. |
| Connect separately maintained collections | [Networked MPLPB](https://github.com/mitchell-d00/networked-mplpb) · [Guide](https://github.com/mitchell-d00/networked-mplpb/blob/db35190e4b6a0663d301b9e1bd3532f7bfb7e94e/README.md) | An earlier independently runnable implementation is preserved in Combined under parts/networked/. Network discovery and signature flows remain separately scoped. |
| Keep images with evidence about their origin | [MPLPB Image](https://github.com/mitchell-d00/MPLPB-Image-A-Signed-Retrieval-Bounded-Wall-for-Generated-and-Captured-Pictures) · [Guide](https://github.com/mitchell-d00/MPLPB-Image-A-Signed-Retrieval-Bounded-Wall-for-Generated-and-Captured-Pictures/blob/1628fb278aa22e39a0ee0811492bc92924806d1b/README.md) | An earlier independently runnable implementation is preserved in Combined under parts/image/. Image evidence and attestation rules are distinct from ordinary text-answer support. |
| Try several project APIs in one browser workspace | [Browser](https://mitchell-d00.github.io/Advanced-MPLPB-Provenance-Gated-Refusal-Ledger/) · [Advanced MPLPB](https://github.com/mitchell-d00/Advanced-MPLPB-Provenance-Gated-Refusal-Ledger) · [Guide](https://github.com/mitchell-d00/Advanced-MPLPB-Provenance-Gated-Refusal-Ledger/blob/93bc9083f1074c2099af9585d706828c00b50317/README.md) | A separately deployed hub bundles a pinned Combined engine alongside calculator and pendulum APIs. Combined also retains its own Advanced-mode history; the repositories and releases are separate. |
| Use an evidence workspace for your own documents | [Browser](https://mitchell-d00.github.io/OneOwner-powered-by-MPLPB/) · [OneOwner](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB) · [Guide](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB/blob/84fbcf2005d6349c5ffb88243afc79e8551fb5cb/README.md) | A separate application consumes an unchanged, hash-pinned Combined engine. It has its own repository, UI, storage and deployment; using it does not require adopting the research workspace. |
| Inspect a recovery and revision experiment | [MPLPB Residual Experiment](https://github.com/mitchell-d00/mplpb-residual-experiment) · [Guide](https://github.com/mitchell-d00/mplpb-residual-experiment/blob/65dd3e7ef985dcf542220bf2f00e9b6e00ecb751/README.md) | A separate research repository runs a declared protocol against Combined revision 257e54a51edac272eb6b2441457f38a40485ee4d. Its pilot results apply to that protocol and pin, not all current tools. |

## What each entry needs

### MPLPB Local Mirror

Read and search a portable HTML collection.

**Try:** Open the example collection, then search for relative-link rules.

**Requires:** A browser for the HTML collection; Python standard-library tools for crawl, search and validation.

[Own repository](https://github.com/mitchell-d00/-The-Local-Mirror-MPLPB-as-a-Self-Contained-Offline-Site) · [Setup and retained evidence](https://github.com/mitchell-d00/-The-Local-Mirror-MPLPB-as-a-Self-Contained-Offline-Site/blob/49349140155d2fc009ac00d541ba80f70b6210be/README.md) · [Nabu card](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/the-local-mirror-mplpb-as-a-self-contained-offline-site/)

### Smart Local MPLPB

Scope-routed retrieval with cited local pages.

**Try:** Ask the example corpus why links must be relative and inspect the cited page.

**Requires:** Python standard library and a prepared local HTML corpus; follow the repository setup. No model is required.

[Own repository](https://github.com/mitchell-d00/SMART-LOCAL-MPLPB-A-Retrieval-Bounded-Front-End-for-a-Local-Web) · [Setup and retained evidence](https://github.com/mitchell-d00/SMART-LOCAL-MPLPB-A-Retrieval-Bounded-Front-End-for-a-Local-Web/blob/356fd2a392750edc8438b55da6652f40cae15e54/README.md) · [Nabu card](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/smart-local-mplpb-a-retrieval-bounded-front-end-for-a-local-web/)

### Swarm MPLPB

Leases, fencing, provenance depth and deployment profiles.

**Try:** Inspect the example corpus health, then its forks and provenance depth.

**Requires:** Python standard library and the example corpora; use this repository or the documented complete preserved archive.

[Own repository](https://github.com/mitchell-d00/mplpb-swarm-scale) · [Setup and retained evidence](https://github.com/mitchell-d00/mplpb-swarm-scale/blob/7924f9ab0ae13fa5134ddd0b363c1f1d2416e047/README.md) · [Nabu card](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/mplpb-swarm-scale/)

### Networked MPLPB

Seed, node and hub discovery with signed provenance.

**Try:** Validate the bundled Seed before trying the documented node-to-node example.

**Requires:** Python standard library and prepared seeds/nodes; follow the repository setup. No permanent server or model is required.

[Own repository](https://github.com/mitchell-d00/networked-mplpb) · [Setup and retained evidence](https://github.com/mitchell-d00/networked-mplpb/blob/db35190e4b6a0663d301b9e1bd3532f7bfb7e94e/README.md) · [Nabu card](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/networked-mplpb/)

### MPLPB Image

Signed image pages, provenance evidence and human attestation.

**Try:** Inspect an image page and its origin evidence; unknown origin must remain unknown.

**Requires:** Python and a local image corpus. Optional studio generation has its own provider/API requirements; follow the repository guide.

[Own repository](https://github.com/mitchell-d00/MPLPB-Image-A-Signed-Retrieval-Bounded-Wall-for-Generated-and-Captured-Pictures) · [Setup and retained evidence](https://github.com/mitchell-d00/MPLPB-Image-A-Signed-Retrieval-Bounded-Wall-for-Generated-and-Captured-Pictures/blob/1628fb278aa22e39a0ee0811492bc92924806d1b/README.md) · [Nabu card](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/mplpb-image-a-signed-retrieval-bounded-wall-for-generated-and-captured-pictures/)

### Advanced MPLPB

Browser-local project API hub and evidence console.

**Try:** Open the project API hub, run a bundled smoke check and inspect the evidence report.

**Requires:** A browser. The hub bundles its selected engines; deployment probes are separate online actions.

[Own repository](https://github.com/mitchell-d00/Advanced-MPLPB-Provenance-Gated-Refusal-Ledger) · [Setup and retained evidence](https://github.com/mitchell-d00/Advanced-MPLPB-Provenance-Gated-Refusal-Ledger/blob/93bc9083f1074c2099af9585d706828c00b50317/README.md) · [Nabu card](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/advanced-mplpb-provenance-gated-refusal-ledger/)

### OneOwner

Independent browser application using a pinned Combined engine.

**Try:** Open the tutorial, create a collection, then inspect a supported answer and its source.

**Requires:** A browser for the bundled native workspace. Optional hosted AI/search features have separate service and credential requirements.

[Own repository](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB) · [Setup and retained evidence](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB/blob/84fbcf2005d6349c5ffb88243afc79e8551fb5cb/README.md) · [Nabu card](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/oneowner-powered-by-mplpb/)

### MPLPB Residual Experiment

Reproducible comparison of retrieval and evidence-gated recovery.

**Try:** Read the pilot summary, then follow the pinned-source reproduction instructions.

**Requires:** Python 3.10+ and the exact Combined checkout named in the protocol; a fresh output directory.

[Own repository](https://github.com/mitchell-d00/mplpb-residual-experiment) · [Setup and retained evidence](https://github.com/mitchell-d00/mplpb-residual-experiment/blob/65dd3e7ef985dcf542220bf2f00e9b6e00ecb751/README.md) · [Nabu card](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/mplpb-residual-experiment/)

## Read the relationship precisely

The five [preserved implementations](../parts/README.md) remain independently
runnable. Their upstream main branches and the copies carried under `parts/`
are different revisioned artifacts. Compatibility/adoption does not activate
every upstream feature in the current Combined reader.

OneOwner and Advanced MPLPB are separate applications which consume pinned
engines. Their own bundled versions and acceptance records apply. The Residual
Experiment is a separate research protocol with a specified Combined pin; its
pilot is not a general product acceptance score.

Catalog links express navigation and documented relationships. They do not
create a runtime dependency, merge repositories, transfer test results, grant
execution authority or replace a component's prerequisites. This page is a
documentation review, not a rerun of the eight projects' experiments.

The JSON keeps each repository, reviewed source revision, standalone entry,
prerequisites and relationship type available to API clients. The review date
is separate from older Nabu repository-count snapshots and original results.

## Reciprocal repository README updates

The following scoped PRs carry the matching start/example/prerequisite and
relationship text. They were published as drafts on 2026-12-13; follow each
PR for its current review and merge state.

- [-The-Local-Mirror-MPLPB-as-a-Self-Contained-Offline-Site](https://github.com/mitchell-d00/-The-Local-Mirror-MPLPB-as-a-Self-Contained-Offline-Site/pull/2) — README-only; published bytes verified.
- [Advanced-MPLPB-Provenance-Gated-Refusal-Ledger](https://github.com/mitchell-d00/Advanced-MPLPB-Provenance-Gated-Refusal-Ledger/pull/3) — README-only; published bytes verified.
- [MPLPB-Image-A-Signed-Retrieval-Bounded-Wall-for-Generated-and-Captured-Pictures](https://github.com/mitchell-d00/MPLPB-Image-A-Signed-Retrieval-Bounded-Wall-for-Generated-and-Captured-Pictures/pull/2) — README-only; published bytes verified.
- [OneOwner-powered-by-MPLPB](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB/pull/10) — README-only; published bytes verified.
- [SMART-LOCAL-MPLPB-A-Retrieval-Bounded-Front-End-for-a-Local-Web](https://github.com/mitchell-d00/SMART-LOCAL-MPLPB-A-Retrieval-Bounded-Front-End-for-a-Local-Web/pull/2) — README-only; published bytes verified.
- [mplpb-residual-experiment](https://github.com/mitchell-d00/mplpb-residual-experiment/pull/2) — README-only; published bytes verified.
- [mplpb-swarm-scale](https://github.com/mitchell-d00/mplpb-swarm-scale/pull/2) — README-only; published bytes verified.
- [networked-mplpb](https://github.com/mitchell-d00/networked-mplpb/pull/2) — README-only; published bytes verified.
