# Frozen Tartarus — turn-based packet handoffs

Last reviewed: 2026-12-04.

Frozen Tartarus is Mitchell’s mnemonic for a handoff technique with two
branches. **Ordinary:** publish completed nonblind evidence in a draft PR so
Al can fetch it directly. **Blind:** keep future packets in custody and
release only the authorized turn’s ZIP, with a pinned draft ledger of approved
commitments and receipts. It is not a new agent, cast role or execution API.

## Versioned turns and patches

The [method patch log](FROZEN_TARTARUS_PATCHES.md) records changes as they occur,
including the PR-versus-attachment handoff clarification, per-cast timestamped PR
turns and multi-reader/multi-judge routing. The canonical example is
**Al → Betty → Reader → Betty releases key → Judge → Al**. Al and Betty form
the recurring loop under M’s direction; temporary readers/judges branch from
the frozen plan. Every cast records its turn and gives M the next addressed
prompt. Actual writes require permission and approved visibility; read-only
participants return an exact entry for an authorized recorder. Keep original
artifacts and immutable receipts, not only a mutable PR paragraph.

The [turn protocol and patch JSON](../.well-known/frozen-tartarus-patches.json)
specifies stage fields, allowed views and aggregation rules. These patches do
not silently repair, retry or change an already frozen attempt.

Every work/handoff instance follows the [outbound ZIP contract](FROZEN_TARTARUS_HANDOFF.md):
push the ZIP to the approved draft, verify the published bytes, record the
timestamp and full commit/path/hash, then give M the prompt for the next cast.
Include the contract in every packet so temporary instances inherit it.
The current dummy check tests this PR route, not a live case. A held artifact
may enter a public draft only at its explicitly authorized public stage.

The #241 dummy PR route now has a retained blocked card and a verified
Reader receipt, plus Al’s independent public-byte check. Its literal URL,
commit, path and hash card is the default format. See the
[scoped review](frozen-tartarus-pr-dummy-delivery-review.json). This is a
nonsecret delivery/receipt example, with no live case or judging result.

## Who acts next

Al starts by proposing the turns and their release conditions. M authorizes
scope. Betty carries out the authorized step and gives M the next addressed
prompt. That next recipient can be another test instance, a judge, Al for the
next PR packet, or another assigned role. The route is defined per turn;
it need not follow a fixed subject/judge sequence. M relays the prompt/link.

Every cast member, including temporary instances, ends its return with
**Give this to [exact next recipient]** and a copy-ready prompt. Use stable,
neutral run-local IDs such as `tested-1`, `tested-2`, `tested-3`, `judge-1`.
Do not encode conditions, expected results or hidden arm identities in names,
filenames, links or recipient-facing metadata. State whether the target must
be a fresh instance. A role’s acknowledgment is not its first answer or score.

Al or the designated custodian keeps the unreleased plan and future packets.
Recipients see only their permitted current instructions, evidence and return
destination. Subjects do not browse the full PR, main, status board or Al plan
unless that exact view is approved in the frozen visibility policy. A judge
can receive the frozen rubric/key when authorized; subjects do not receive it,
and judges do not receive the held arm mapping or another judge’s score.

Before advancing, Betty checks the recorded M authorization and preceding
receipts. A multi-turn authorization may already cover the next conditional
release; do not ask again automatically. If the action is outside that scope,
return **M authorization needed: [specific action and reason]** and wait.
Al advises and plans; only M’s direction grants implementation/release scope.

## Stage card and addressed prompt

Each draft stage records run/turn ID, status, sender, recipient, permitted
reads, held material, exact source commit, artifact/custody path, outer and
member hashes, required prior seals, expected return, return destination and
next owner. Publish only fields allowed for that audience. The full private
route and future payloads need not appear in the public stage card.

Copy this template and fill every bracket from the authorized frozen plan:

```text
Give this to [exact recipient / fresh instance ID]

Run [ID], turn [ID], role [role]. M authorization: [exact direction/pin].
Read only [released packet/custody link] at [commit]; expected ZIP SHA-256 [hash].
Verify the outer hash before extraction, then inventory, run/role bindings
and member hashes. A missing/mismatched packet is a blocked first attempt;
return the exact error without guessing, repairing, switching source or retrying.
Allowed reads: [list]. Keep [withheld categories] closed.
Perform [this turn only, with frozen budget and stop condition].
Return [exact first-return/score ZIP and format] to [Betty / assigned recipient]
with separately supplied outer and member hashes. Preserve original bytes.
End with “Give this to [return recipient]” and the approved copy-ready return
prompt. Do not invent or release the later step. If no released next prompt
exists, return to [Betty or Al] for the next PR packet.
```

Betty’s return then names the next authorized recipient and provides that
turn’s released prompt, or asks M for a specific new authorization. Temporary
instances do not forward a future key or plan merely to make their return
self-contained. A blocked turn returns to the named owner; no silent repair,
replacement first return, repeat exposure or scoring retry follows by default.

## Procedural blinding and private activity

A **procedurally blinded handoff** keeps held information unavailable to the
assigned participant when the human and cast follow the frozen custody and
release rules. Record the declared visibility rules, what each participant
actually received, acknowledgment/readback, and every known exposure,
deviation or unavailable observation. If exposure compromises a turn, mark
that turn compromised or unmeasured as the frozen protocol requires; do not
silently repair it or count it as blind. This conditional claim is distinct
from separately tested technical/account isolation.

Private user activity, cast conversations and held files stay outside the
public record unless the user explicitly authorizes the particular disclosure.
A task’s draft handoff scope does not authorize publishing the private chat.
Imp observes approved published receipts, not private sessions. Its absence
of a receipt is unobserved activity, not inactivity. Publish only approved
stage artifacts and minimal neutral receipts. This is a publication/custody
rule; each host’s privacy and account controls still apply.

## Custody, verification and timing

Keep unreleased ZIPs in approved private custody and give only the authorized
recipient its released packet. Do not commit a held ZIP to a public draft,
even if the page does not link to it. A later deletion cannot erase its Git
history. Public draft labels are routing instructions, not access control.
SHA-256 binds packet identity/integrity; it does not encrypt a ZIP or prevent
anyone who already has the bytes from opening it. Where custody relies on
operator instructions in a shared workspace, report that procedural limit.
Fresh chats alone do not establish isolated accounts, tools or file access.

Verify the released outer digest against the separately supplied commitment,
then the archive inventory, file hashes and run/role/source bindings. After
the first return arrives, retain exact bytes and verify/read back the seal
before releasing a dependent turn. Verify and seal first judge scores before
any separately authorized reveal. A text summary or matching filename is not
a substitute for the actual returned bytes. Keep first failures and blocked
attempts under their original IDs; a successor has its own authorization.

Record each actual release in the PR with the packet pin/hash and observed
UTC time; record acknowledgment/readback and first-return/score-lock times
separately. Git author/committer dates, PR publication, push/workflow dates and
recipient exposure are different events. Do not backfill an unavailable time
as though observed. An initial commitment can precede release without exposing
the payload. Do not publish held prompts, keys, mappings or revealing metadata
until their audience and stage are authorized.

The ordinary branch needs only a draft PR URL, full commit and evidence path
for Al’s direct fetch. The blind branch uses the same review ledger but staged
custody and released links/ZIPs. The [two-ZIP relay](TEAMBUILDING.md#blind-tartarus-across-separate-sessions)
remains the attachment fallback when a fresh instance cannot fetch approved
links. Public receipts can feed Imp; blind roles read only approved neutral
views or record an eyes-closed skip without reading.

## Path to a blind human-in-the-loop test

This is a proposed test path, not an additional completed onboarding or blind
trial. Freeze what the relay human may know before exposure. The human can
know purpose, scope, authority and how to forward or stop, while remaining
blind to the key, condition mapping, interim scores and future held payloads.
Each neutral card names only the next recipient and approved link/prompt;
Betty verifies returned bytes and supplies a neutral seal receipt. Retain a
per-turn exposure/deviation record. Owner access plus voluntary noninspection
is procedural blinding, not technically enforced denial. A fresh, unconsumed
packet and its frozen criterion are needed for a new evaluation.

## Synthetic test population and empirical limits

Use **synthetic test population** for the cases, roles, sources and conditions
varied by the bag and dice. FT supplies staged handoffs and retained first
returns. Freeze each draw/generator revision and criterion before exposure;
report size, diversity and correlated draws separately. This does not establish
representation of real human demographics.

The located records support recoverable, inspectable handoffs in the reported
settings. The #238 integrity/helper replay was independently reproduced here;
other historical outcomes retain their reported/checked scope in the index.
No aggregate reliability rate, large concurrent-run scalability, universal
provider portability or private-account isolation is established. Successful
custody cannot establish answer quality, rubric validity or broad semantic
competence. The experimental criterion and transport outcome stay separate.

## Pinned precedents and coverage

The [machine-readable index](../.well-known/frozen-tartarus-examples.json)
captures the public records located through PR #238, including the Clio
snapshot, Imp turns and supplied handoffs. It keeps full pins, original
dispositions, limits and public comment snapshots. This covers located public
examples, not all private history. Older cases predate the mnemonic; they
are examples of its constituent patterns, not retroactive claims that every
draft ran Tartarus. Stage rows and reviews are not independent experiments.

### Ordinary draft evidence and review

The retained #207–#238 chain is indexed below where public evidence was
located; #212 uses the blind branch and #213 is documentation. These ordinary
drafts preserve failures as well as passes. In particular, #209’s original
1/2, #231’s incomplete stop, #232’s separately authorized 10/10 successor,
#233’s first 12/12 and later offline replay, and #235’s original NOT_RUN setup
remain distinct. Publication of a handoff does not imply a model ran.

- [207 · Mnemosyne 0064 test 1 · Unchanged request binding](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/ae4fd9bfe5a5b4d66f6fd6c64ac2e46e4355b1e0/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [208 · Mnemosyne 0064 test 2 · Bind trusted request receipts](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/02991864f79cef5c8de6b2000f308176a966ef82/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [209 · Mnemosyne 0064 test 3 · Fresh two-request integration](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/61ed4d5ce359ded0c99f880b107647d50a7a13bd/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [210 · Mnemosyne 0065 · Closure follows the evidence state](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/de2aa7524a577db0c8da0791f54eed63729b8100/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [211 · Mnemosyne 0067 · Fresh model integration under the state criterion](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/cc67fcec80a16da9dc5c96b40e97d6785d2829d7/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [214 · Mnemosyne 0069 · First citation-proof matrix](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/154eb6a68afe32534f112a5511c829b3154c73d7/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [215 · Mnemosyne 0069 · First retained-return replay](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/075000f4d93ebc1ef5519b180e357b35d5697ed4/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [216 · Mnemosyne 0069 · First fresh deterministic citation-proof transfer](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/1073947d7fcf5ec4f9bd9c8f19420e65a8770519/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [217 · Infrastructure and public coordination integration](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/0d35aab49c04db3660c7fd40db332ad57ee7b3b8/HANDOFF.md) — Pinned published handoff; original first disposition remains unchanged.
- [218 · Mnemosyne 0072 · First unchanged report-time baseline](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/932f79e298754f93f286aa44cee253ffc97d491d/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [219 · Mnemosyne 0072 · First current-report gate](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/71a55b746662f230d1acae91e3fc3cd69f720051/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [220 · Mnemosyne 0072 · First fresh current-report transfer](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/85fbb20fa684027ab35a2f2287e13611fb8c07ac/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [221 · Mnemosyne 0073 · Turn 1 incomplete unchanged host-route baseline](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/5237cec386accf6404d22894cbfaa3a2d20c50a9/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [222 · Mnemosyne 0074 · First storage-recovered host baseline 1R](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/07c085abcca890989e2d7762f10ece2476c9cb3d/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [223 · Original codec/host mandatory-gate stop](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/199cfddfaa297830a17ba633efb0afcd1906ce51/HANDOFF.md) — Pinned published handoff; original first disposition remains unchanged.
- [224 · Native codec controls · C reported 10/10](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/368822abbdaf5a406624d5d21164dec068eddf2a/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [225 · Renewed host-route matrix · 2R reported 9/9](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/3b88acba9ab8d1b2290924da9493cce5d0968659/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [226 · Turn 3 · transfer reported 12/12](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/601b5fb650ac84c3585093168cce22abf02f9fd1/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [227 · Turn 4 · recovery baseline reported 8/8](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b79ef7c29f9e349f9efd54a44b5e86af095b3d21/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [228 · Turn 5 · no-change durability reported 10/10](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/c7caa8d9c08ac120def2f2911dbd857aab76c3ca/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [229 · Turn 6 · restart transfer reported 12/12](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/12196b18282ec76d79e9ee2d048ae4aa3099a0c1/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [230 · Turn 7 · authority baseline reported 8/8](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/84001ec12a8d91d92d8ab256a6d071c7f4d42532/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [231 · Turn 8 · evidence-runner stop reported](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d43cf3f6c73f4b25770bdbc361f79188c0f96f4d/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [232 · Turn 8 successor · #232 score replayed 10/10](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/c70b8abbb0864f0cbeb395cc310e7e9af6fcef5e/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [233 · Final host transfer; reported first 12/12, later offline replay separate](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/362476e7a3c33ccc924ce3b7c89366f1984e0fb3/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [234 · Main reconciliation and Imp publisher](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d29270364728eee0a727806240ac73543ac17000/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [235 · Fresh-session setup stop; both original episodes NOT_RUN](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/3dae16359a7ba3e2ecc40c291a43ab2a7bb51721/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [236 · Public onboarding observation packet](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/10eeee0f394d15818488a714bc1bd95dfdfd272b/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [237 · Nonblind draft preference and help documentation](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d68376860e7e88e595097fed827adeda08adf346/HANDOFF.md) — Pinned published report/context; historical first disposition remains unchanged.
- [238 · Source-verification diagnostic evidence handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/5b339f69a6cac0955aa860d910855c75d05926e6/evaluation/mnemosyne/source-verification-diagnostic-01-evidence.zip) — Al fetched the ZIP directly: outer/Git-blob hashes and 37 manifest entries verified; four frozen dummy helper cases reproduced with exact stdout/stderr/exits.

For #238, Al independently fetched the pinned archive without individual
file relay, verified all 37 manifest entries and reproduced all four frozen
helper cases with exact streams/exits. The
[review receipt](frozen-tartarus-pr238-review.json) records that scope.
The diagnostic does not reconstruct the unavailable original empty-manifest
command or rerun the closed model study.

### Blind stages, completed relays and blockers

- **[Footnote custody precondition · #168](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d5821ec5795641776bbc3a0f01fbae01a0e5ecb6/evaluation/archival-inspection/editorial-footnote-provenance-01/BETTY_NOTE.md)** (blocked setup). Stopped before private custody provisioning; fresh run NOT_RUN. A custody blocker, not a completed blind review.
- **[Tartarus-01 · #169](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/5883f4434db290ff7833a371efd4ff70513427cf/evaluation/comparative-tests/tartarus-01/RESULTS.md)** (synthetic gate rehearsal). Original 4/43 with 39 execution failures retained; corrected candidate 43/43. Synthetic role processes; does not establish independent judge or private-account isolation.
- **[Tartarus-02 · #169](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/3a92c74b3e273b37fecc918468d80506ecd5ce13/evaluation/comparative-tests/tartarus-02/OUTCOME.json)** (synthetic hosted restore). First replacement restore 10/10; judge/reveal gates and altered/duplicate denials recorded. Public synthetic Codex-to-hosted-VM transfer; Codex-to-Codex and private custody NOT_RUN. [Stage/source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/ef191f8f5295e6a43cf793ecc4ee715aaada6d31/evaluation/comparative-tests/tartarus-02/checkpoint.json)
- **[Tartarus-03 · #169](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/3a92c74b3e273b37fecc918468d80506ecd5ce13/evaluation/comparative-tests/tartarus-03/OUTCOME.json)** (blocked custody rehearsal). Stopped before private provisioning; role-isolation checks NOT_RUN. No verified separately credentialed private-role boundary.
- **[Separate-session judge handoff · Al Note 0046](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/7715637c58f66b43fa9a27e4223e9d3a6ec355ff/handoff/al-notes/0046-separate-session-ai-blind-judging.md)** (separate AI judge relay). Missing packet/digest stops retained; eight grades returned; Betty reported score seal and version 3 reveal-ready. Eight grades is not an 8/8 correctness score. Al could not inspect the private acknowledgment bytes; mapping remained held.
- **[Separate blind transfer retained in #183/#184](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/ada0e3f94a627eb9ec3cc18151b42e013495a78f/HANDOFF.md)** (reported locked blind grades). Integration report retains locked 5/7 per neutral label; two provisional failures lacked required native status in supplied returns. Result is reported in the captured public PR body (snapshot below); this commit is integration context, not a newly verified raw score. Separate raw-return audit did not replace the first grades. [Stage/source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/183) · [Stage/source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/184)
- **[Phrase Eye · Stop at Support · #187](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/ed80ba86004a986608e8df1c72bcc29aecb48357/evaluation/sweeps/phrase-eye-stop-at-support/RESULTS.md)** (live separate-session relay through reveal). Four subject returns sealed; separate judge score relayed by Betty to version 3, then M-authorized version 4 reveal. Judgments 7/8 versus 8/8; citations 8/8 each; 12 reads each; gate missed. Used a judge ZIP and standalone score file. The repeat two-ZIP return format was documented afterward; private score/key/raw returns remained in custody.
- **[Phrase Eye · Room to Save a Read · #188](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/evaluation/sweeps/phrase-eye-room-to-save-read/RESULTS.md)** (live two-ZIP score lock and authorized reveal). Sixteen first returns sealed; returned score ZIP verified; version 3 lock preceded separately authorized version 4 reveal. Both modes 8/8 judgments and citations; 10 reads each; read-savings gate missed. A completed relay can still miss the scientific criterion. Held originals were not all public Git files. [Stage/source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/89409a687deb1eaedb184bd0c06715fa6309df3a/evaluation/sweeps/phrase-eye-room-to-save-read/PROTOCOL.md) · [Stage/source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/02b7ab17524f77a7f736ff6b2b01e17d2d7ac74d/evaluation/sweeps/phrase-eye-room-to-save-read/JUDGE-HANDOFF.json) · [Stage/source 3](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/76b8d1c6960a01df92d2aa309e06d87f1529b9e1/evaluation/sweeps/phrase-eye-room-to-save-read/SCORE-SEAL.json) · [Stage/source 4](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/evaluation/sweeps/phrase-eye-room-to-save-read/REVEAL-RECEIPT.json)
- **[Six-case semantic setup · #212](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f5caacb926a76b9c52ffcca4bb685ec9ff5017ae/evaluation/mnemosyne/13-tartarus-setup/RESULTS.md)** (frozen setup snapshot). Owner-only subject/dummy references; same-host rehearsal passed; actual store still version 1 with zero claims/returns at this setup pin. This earlier NOT_RUN snapshot is preserved separately from later completion. [Stage/source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/517483884be7db9f211ff230af1c6e87e2252abe/handoff/al-notes/0068-tartarus-semantic-packet-setup.md)
- **[Six-case semantic closeout · #212](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f5caacb926a76b9c52ffcca4bb685ec9ff5017ae/evaluation/mnemosyne/13-tartarus-setup/RESULTS.md)** (reported attachment relay through reveal). One fresh subject and separate fresh judge: 6/6 judgments and 4/6 exact citation sets; frozen joint criterion missed. Subject and judge ZIPs verified; score locked before authorized reveal. Later public comments are separately captured below. Original gate stayed at version 2; full twelve-field score and reveal had separate custody receipts. Do not claim native gate version 4 here. [Stage/source 1](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/212#issuecomment-7362108088) · [Stage/source 2](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/212#issuecomment-7362360148)

### Supporting reuse and documentation

- [Eye sprint 05 · #179](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/214b0455cca6c9a1d8e93e8d31342dd48425a9c7/evaluation/eye-sprint/05-tartarus/RESULTS.md) (review of prior synthetic restore) — Decisions 6/6 in both modes; earlier decisive reads 0/6; all six tied. Navigation gate missed. Reuses dummy gate receipts; not another live blind study or the real #168 transfer.
- [Relay documentation · #213](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/2381189974654ba90df32ae69a47c362e0866e66/docs/TEAMBUILDING.md) (method documentation) — Two-ZIP TeamBuilding instructions; content later integrated through #198. Documentation propagation, not an additional experiment or reveal.
- [Method integration · #198](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/e5446c04f8fbf929aefa56d95d1e1531a785df59/docs/TEAMBUILDING.md) (method integration) — Merged documentation retains the separate relay and research roles. Merge/publication is distinct from subject execution or judge receipt.
- [Locked-score preservation · #218](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/932f79e298754f93f286aa44cee253ffc97d491d/evaluation/mnemosyne/17-report-freshness-baseline/RESULTS.md) (nonblind reuse of prior evidence) — Original reporter criterion 2/5, with three stale admissions; prior locked Tartarus score preserved. No new blind judge turn; baseline miss remains unchanged.
- [White Rabbit · Book Club](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4b6ef1e219117888f12e9c4b99358f8634f2dec8/docs/WHITE_RABBIT.md) (local relay adapter rehearsal) — Original wrong expected rejection code retained; corrected local candidate 40/40 dummy checks on unchanged Tartarus gate. Published description of local evidence; not a public draft delivery or independent live Book Club blind study at this pin.

The #212 setup commit still says NOT_RUN because it records setup. Later
closeout comments report the completed relay; their exact public bodies,
IDs, timestamps and SHA-256 digests are captured in the index. Its original
Tartarus gate stayed at version 2 while full-score and reveal custody receipts
were separate. The separate #183 blind-transfer grades are reported in the
captured PR body; its linked integration commit is context, not raw-score
verification. Do not turn either report into a stronger implementation claim.

Successful transport, correct custody transitions and the experimental
criterion are separate outcomes. This documentation update launches no study,
exposes no new held packet, changes no original grade and authorizes no reveal.
