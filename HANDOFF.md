# Repository handoff

Last reviewed: 2026-12-10.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `22a976d9ae47598da280f4c697768ccc466a638a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ed4a6dedc61e380edc7d74bacdfee6c6e619fee72e7b15339cfc65bc48584d96`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note this in a card what is the product and in repo note it. The modularity is the product. Not MPLPB as a single ledger, not the Nabu site as a single index, and not any one research idea. Make it explicit in APIs as well.

One precise addition that would help: State the product in one sentence that does not name MPLPB or the research cast at all: “Nabu is a pattern for turning a public collection of sources into a selectable catalog of standalone entries. Each entry keeps its own literal description, retained evidence, and independent entry point. You direct which pieces to include; the original research system is one instance, not a requirement.” Then the dice example under it shows the pattern in action without any of the surrounding process language.

The only optional refinement would be a single short field in the machine-readable records (something like "product": "selectable catalog pattern for public collections" or equivalent) so an API client can surface it without parsing the longer explanation.

### Implemented scope

- Add the M product note with the requested plain-language lead and dice example; no personal attribution or signature.
- Put the product statement before research-specific wording in README and the AI index without changing the executable quickstart.
- Add canonical .well-known/product.json and matching short product and complete product_definition fields in the repository agent manifest.
- Nabu Site has a separate matching human card, product endpoint, system discovery and Nabu.product() accessor; publication is tracked separately.
- Refresh the reviewed Gremlin map after the first exact-head CI freshness failure; preserve its hosted log and first evidence ZIP.

### Validation recorded

- 10 documentation-audit/handoff unit checks passed locally.
- Repository and Nabu Site product records match; short product fields agree; README remains 179 lines and its executable quickstart block is unchanged.
- Nabu Site existing 14 checks and asset/profile controls passed; Nabu.product() returns independent copies and agrees with system discovery.
- Documentation audit passed:1696 classified documents and72 evaluation families; historical/vendor hashes preserved.
- Evidence ZIP passed CRC, exact11-member inventory and all10 payload-member SHA-256 checks.
- Nabu Site version56 deployed successfully from source a0546c234f8980f7393debfd0af50dc3e87f732d; native Sites deployment receipt is separate from repository CI.
- First full-source archive passed CRC and extraction; extracted handoff, documentation audit and10 unit checks passed. The first unsupported --root invocation is recorded separately.
- Gremlin9/9 boundary tests passed locally; first hosted freshness failure is preserved at head22a976d9ae47598da280f4c697768ccc466a638a and workflow48508518265.

### Limitations and blocked checks

- This is a product-definition documentation/discovery update, not evidence that an automatic catalog generator or a new dice catalog shipped.
- Full native runtime, archive-first hosted CI and production browser checks are not claimed by these local documentation checks.
- All prior frozen results, study holds and open repair tracks remain unchanged; no runtime answer rule is modified.

### Next steps

- Publish the scoped repository draft and retained evidence; observe exact-head required CI separately.
- Return the live Nabu card/API URLs and the repository note/PR pins for review.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
