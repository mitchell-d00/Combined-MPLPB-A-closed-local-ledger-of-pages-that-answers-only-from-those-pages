# Additional workspace-pressure events during publication

Date: 21 December 2026. Supplemental observation; the earlier workspace note,
frozen protocol, executed runner, first results and qualified source ZIP remain
byte-identical. This is not an additional native test or a model-context reset.

The first evidence commit stopped with `unable to create temporary file: No
space left on device` / `Error building trees`. New result files remained staged.
The following push therefore published only already-committed protocol/harness
freezes, not the uncommitted results; final evidence publication is recorded
separately. The failed commit was not described as a successful archive upload.

The operator removed 132 untracked rebuildable Python bytecode cache files from
this task's checkout (2,110,130 bytes), after excluding tracked files. This
preserved source, tests, archives and records, but a larger storage margin was
needed for publication.

The retained environment receipt `combined-duplicate-object-reclamation.json`
already records a previous cleanup of 2,232 loose Git objects duplicated in
packs (343,371,251 bytes). This provides another concrete prior cleanup record,
in addition to the source-extraction cleanup already recorded in this chat.
Neither receipt establishes an exhaustive lifetime count of all cleanups.

For the present publication, `git prune-packed -n` identified 779 loose objects
already duplicated in packs (67,826,511 bytes). The operator recorded all target
object identities, checked their Git type/size readback, and captured all refs.
After `git prune-packed`, all target objects still resolved identically from
retained storage and the refs matched exactly. Available space rose to about
70 MiB. No unique Git object, branch, source file, test result or archive was
removed. See storage-recovery-publication.json for the machine receipt.

This demonstrates recovery from an actual storage interruption while keeping
working-state/evidence continuity. This assistant still had its earlier context
and repository records; their separate causal effects are not measured here.
