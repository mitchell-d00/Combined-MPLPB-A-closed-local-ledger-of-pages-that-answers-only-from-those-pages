"""Render the diagnostic report from first outputs and existing grades."""
import argparse
from collections import defaultdict
from pathlib import Path

import sweep

parser = argparse.ArgumentParser()
parser.add_argument('out', type=Path)
parser.add_argument('freeze')
parser.add_argument('pr')
args = parser.parse_args()
output = args.out
prior = sweep.PRIOR
key = sweep.read(prior/'frus-expectations.json')
ref = sweep.score.read_gz(prior/'frus-released-reference.json.gz')
events = sweep.identify(output)
groups = defaultdict(list)
for event in events:
    groups[(event['before'],event['after'])].append(event)
boundary_tiers = sorted({n for pair in groups for n in pair})
short = {
    n: (sweep.rows(output/f'short-{n:03}.jsonl.gz'),
        sweep.read(output/f'short-{n:03}-score.json'))
    for n in range(17,101)
}
full = {
    n: (sweep.rows(output/f'full-{n:03}.jsonl.gz'),
        sweep.read(output/f'full-{n:03}-score.json'))
    for n in boundary_tiers
}

def fetch(phase, n, ident):
    raw, scored = phase[n]
    return (next(r for r in raw[1:-1] if r['id']==ident),
            next(g for g in scored['rows'] if g['id']==ident))

def caps(phase,n,ident):
    row, _ = fetch(phase,n,ident)
    if not row['native_counters']:
        return 'Route not reached'
    items = []
    for c in row['native_counters']:
        if c['route']=='native_literal_kernel':
            items.append(f'{c["examined_characters"]:,} examined chars / {c["examined_units"]:,} units')
        else:
            items.append(f'{c["eligible_characters"]:,} eligible chars / {c["eligible_lines"]:,} lines')
    return ', '.join(items)

def category(phase, n, ident):
    _, grade = fetch(phase, n, ident)
    return 'checked partial' if grade.get('checked_partial') else grade['outcome'].replace('_', ' ')

def fmt_caps(values):
    return ', '.join(v.split('.',1)[-1].replace('_',' ') for v in values) or 'none'

def summary(scored):
    counts=scored['counts']
    p=sum(bool(g.get('checked_partial')) for g in scored['rows'])
    return (counts.get('exact_complete',0),p,counts.get('miss',0)-p,
            counts.get('correct_withhold',0),counts.get('execution_failure',0))

def total(*phases):
    return sum(len(g['rows']) for phase in phases for _,g in phase.values())

def count(grade,*phases):
    return sum(g['counts'].get(grade,0) for phase in phases for _,g in phase.values())

ids = sweep.FREEZE['short_ids']
positives = [i for i in ids if key[i]['expected']=='supported']
controls = [i for i in ids if key[i]['expected']=='withhold']
first = {
    ident: next((n for n in short if category(short,n,ident)!='exact complete'),None)
    for ident in positives
}
reentries = {
    ident: [n for n in short if first[ident] and n>first[ident] and category(short,n,ident)=='exact complete']
    for ident in positives
}
loc = 'FRUS01-LOC-30'
retained = {
    n:next(r for r in sweep.rows(prior/f'evidence/frus-{n}.jsonl.gz')[1:-1] if r['id']==loc)
    for n in (17,100,500,1000)
}

print(f"""# Pantheon-02 first proof boundaries

Last reviewed: 2026-11-29.

[Acknowledged Al Note 0024](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/fd83d74d02673b8607c7ac0136cf3891477a5be0/handoff/al-notes/0024-pantheon-first-proof-boundary.md) and froze this diagnostic at `{args.freeze}`. The released reader `{sweep.FREEZE['release']}`, original 77 questions, profile, page order and proof budgets match [Pantheon-01](../pantheon-01/RESULTS.md). The eight selected contracts and all original trace fields matched Pantheon-01 at both endpoints. [Draft PR]({args.pr})

## First complete-answer loss

Eight unchanged questions ran at each of 84 prefixes. The five positive cases started complete. The original full set ran at every adjacent pair chosen by the frozen transition rule.

| Case | Last complete before first loss | First incomplete | First incomplete answer kind | Later complete prefixes through 100 |
| --- | ---: | ---: | --- | --- |""")
for ident in positives:
    n = first[ident]
    print(f"| {ident.removeprefix('FRUS01-')} | {n-1 if n else 100} | {n or 'None'} | "
          f"{category(short,n,ident) if n else 'None'} | {', '.join(map(str,reentries[ident])) or 'None'} |")

print("""
## What stopped the reader

The literal verifier reports characters and statement units it actually examined. A counter can reach its ceiling before the next prefix produces a truncation flag. The reference verifiers assess the eligible body census before matching targets. Their separate line cap counts newlines plus one per eligible body. The reference character and line ceilings are 200,000 and 1,000. The literal ceilings are 200,000 characters and 1,000 statement units.

| Adjacent pages | Case | Counts before → after | Native limits before → after | Normal answer before → after |
| --- | --- | --- | --- | --- |""")
for pair, changes in groups.items():
    a,b=pair
    for event in changes:
        ident=event['case']
        either = f'{a} → {b}'
        print(f"| {either} | {ident.removeprefix('FRUS01-')} | {caps(short,a,ident)} → {caps(short,b,ident)} | "
              f"{fmt_caps(event['old_caps'])} → {fmt_caps(event['caps'])} | {category(short,a,ident)} → {category(short,b,ident)} |")

literal_checks = [
    c for phase in (short,full) for raw,_ in phase.values() for r in raw[1:-1]
    for c in r['native_counters'] if c['route']=='native_literal_kernel'
]
unit_stops = sum('source_units' in (c['limits_reached'] or ()) for c in literal_checks)
max_units = max(c['examined_units'] or 0 for c in literal_checks)
print(f'\nAcross the sweep and full confirmations, the largest observed literal count was {max_units:,} statement units. The unit ceiling fired in {unit_stops} verifier calls.')

print("""
The index and ranked pack are observed separately. The table counts original citation spans wholly contained in a single observed index or ranked passage. Some literal citations can cross statement boundaries. A dash means that this route never used a ranked pack.

| Case and prefix | Eligible witnesses | Indexed spans | Ranked spans | Verifier diagnostic |
| --- | ---: | ---: | ---: | --- |""")
for ident, n in first.items():
    if not n:
        continue
    for tier in (n-1,n):
        raw, graded = fetch(short,tier,ident)
        match=sweep.trace_witnesses(raw,ref[ident])
        total_spans=len(match)
        counts=[sum(w.get(k) is True for w in match) for k in ('eligible','indexed','ranked')]
        ranked=f'{counts[2]}/{total_spans}' if match and match[0]['ranked'] is not None else '—'
        print(f"| {ident.removeprefix('FRUS01-')} at {tier} | {counts[0]}/{total_spans} | "
              f"{counts[1]}/{total_spans} | {ranked} | `{graded['diagnostic']}` |")

print("""
## Full 77-question confirmations

The complete, partial and miss columns partition the 52 positive targets. The 25 controls have their own column. Wall seconds include source import and all native question returns, with three worker processes.

| Pages | Exact complete | Checked partial | Positive misses without partial | Correct withholds | Execution failures | Wall seconds | Worker peak MiB |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |""")
for tier, (raw, graded) in full.items():
    vals = ' | '.join(map(str,summary(graded)))
    peak = max(row['process_peak_rss_kib'] for row in graded['rows']) / 1024
    print(f'| {tier} | {vals} | {graded["wall_seconds"]:.2f} | {peak:.1f} |')

print(f"""
The sweep and confirmations total **{total(short,full)} executions** across 77 distinct questions. Frozen scoring flagged {count('unsupported_completion',short,full)} unsupported completions, {count('citation_failure',short,full)} citation failures and {count('execution_failure',short,full)} per-question execution failures. {count('correct_withhold',short,full)} control executions correctly withheld.

## LOC-30 at larger tiers

This table reads the first normal returns already retained by Pantheon-01. It is separate from the sweep and confirmation counts.

| Pages | Eligible | Wholly indexed | Wholly ranked | Claims | Native diagnostic | Proof limits |
| ---: | --- | --- | --- | ---: | --- | --- |""")
for n,r in retained.items():
    match=sweep.trace_witnesses(r,ref[loc])
    assert len(match)==1
    row=match[0]
    print(f'| {n} | {row["eligible"]} | {row["indexed"]} | {row["ranked"]} | {len(r["answer"]["claims"])} | `{r["answer"]["diagnostic"]["code"]}` | {", ".join(r["trace"]["limits"]) or "none"} |')
print("""
The target remains indexed at 500 pages and is absent from the ranked pack. The native proof scan also reaches its character limit. The retained trace does not isolate the causal effect of rank loss from the proof cap. No supplied-witness or wider-budget run was needed for this diagnosis.

## One repair proposal

Test an eligibility-complete index of reference headers and explicit target identifiers for the direct-link routes. Use it to narrow the exact rereads while checking competing eligible records outside the ranked pack. Require bounded work, exact current source bytes, unique resolution and unchanged read-time withdrawal checks. Freeze a contrast with a duplicate eligible target outside the rank pack and a missing target to detect false support. The literal proof caps and LOC-30 ranking need separate experiments.

The reader, ranking and defaults did not change in this diagnostic. The same operator ran and scored the public evidence. Independent semantic and historical assessment and held historical Sprint 4 remain `NOT_RUN`. PR #142 stays separate.

A temporary storage error interrupted detached scoring after the completed 75-page native return. The first bytes were preserved and scored after rebuilding the projection. No native output was overwritten. See the [interruption record](evidence/scoring-interruption.log).

See the [Betty Note](BETTY_NOTE.md) for commands and the [first-results checksum inventory](EVIDENCE-SHA256SUMS) for detached review.
""", end="")
