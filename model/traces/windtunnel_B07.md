# Rig 1 wind tunnel: block B07 (chunking + transfer-span @ P4 attempt: learning)

Rule written 4 Nov 2026 (claude/unspecified, wind-tunnel agent) **before the counted runs**; driver
`windtunnel_block.py` (PLAYBOOK 5d rig 1; phase blocks). Spent seeds 0-2 only.

## The block

- Units: `chunking @ P4 attempt: learning` (chunking's only unit: a pass covers the whole mechanism) and
  `transfer-span @ P4 attempt: learning` (transfer-span also has a P3 unit, in B54: a pass here covers only this
  phase, so transfer-span's rung does not move on this block). Level: **subsystem** (two mechanisms run together).
- Slice of world.py: the span update (`far = ...`, `w.span[...] += ...`, lines 1815-1816 today) and the chunk
  discovery and takeover (`found = w.disc[i, e]` to `w.last_fail[i, e] = ~y[m]`, lines 1836-1849, with
  `readiness()` called from it).
- Stores: `w.span, w.disc, w.disc_n, w.pK, w.prof, w.last_fail`. Boundary inputs: the attempt's locals (i, k, y, r,
  item, is_short, e, m, L, route), `w.item_dist`, `w.together`, `w.hyper`, `w.theta` (through readiness), the random
  stream, and outside writes to the stores (counted).
- Tagging note: 14 of the 22 statements the phase ledger tags to these units lie outside the slice (lines 1778-1811:
  response time and the short-item learning lines), tagged by stale `equation lines` references in mechanisms.yaml.

## Target, pass rule, null world

Targets of its own (out/ledger/subsystems-phase.json `targets_judgeable_alone`): **P10_spurt** (held-out, >= [sealed]) and
**P10_var_ratio** (held-out, >= [sealed]); **T1_dip_share** is diagnostic and reported only. Both P10 rows are provisional
(their bands carry no source magnitude; triaged harness- and target-level misses on chunking).

How the block is judged: under full replay the accuracies P10 reads are a boundary input (the live run's answers,
which the response block computes), and the chunk events come from the tunnel's own `pK` (the day it first reaches
.5, world.py's day-close rule) and `disc_n`. So the statistic asks whether the block's own formation events, with
everything else as in the run, produce the target. When byte identity holds this equals the integrated statistic by
construction; the rig can then only confirm or rule out the block, not isolate a miss elsewhere.

PASS when all hold: (1) byte identity over the year, every store and every assigned local, each seed; (2) the planted
perturbation (TAKEOVER x [sealed]) is detected; (3) seed-mean P10_spurt >= [sealed] and seed-mean P10_var_ratio >= [sealed]
(seeds 0-2, N = 1,500); (4) the null world (DISC_H0 = 0 in the tunnel: no chunk is ever discovered) is outside both
bands (no events reads as NaN, which fails). FAIL otherwise.

On PASS: chunking's `validation_levels.subsystem` becomes C2; transfer-span unchanged (partial). On FAIL: no rung.

## Prior and what was known in advance

The integrated values are known (STATUS.md: P10_spurt [sealed], P10_var_ratio [sealed], failing, out of reach), and a smoke
run (N = 500, seed 0) read .017 and 1.00 with identity holding. **Prior P(PASS) = .03.**

## Result

Runs: `windtunnel_block.py --run --seed {0,1,2}` at N = 1,500 (about 10 minutes each, 2 cores), aggregate out/windtunnel-rig1.json (`--report`). Byte identity held on every seed for all three blocks (B08 about 72,000 calls a year, B07 37,000, B48 26,000; 0 store or output mismatches); the planted 1.01 perturbation was detected on every seed for every block. Outside writes replayed: 48,000 cells a run into B08's `half` and B07's stores (1,500 learners x 32 cells, one reset event), none into B48's `discrim`.

**FAIL.** P10_spurt [sealed], [sealed], [sealed] (mean [sealed]; band >= [sealed]) and P10_var_ratio [sealed], [sealed], [sealed] (mean [sealed]; band >= [sealed]); the null (no discovery) has no chunk events (NaN), so it fails too. T1_dip_share (report only) .340, .331, .336. With identity holding, the block's own formation days equal the run's, so the values equal the integrated ones: the block, fed the run's answers, does not show a spurt or anomalous variance at its own formation events. Since the answers are a boundary input here, rig 1 cannot say whether the miss lies in the block (takeover too gradual: TAKEOVER's logistic rise is the 'smooth acceleration' the source distinguishes from a jump) or in how the response turns the chunked route into accuracy; the bands themselves carry no source magnitude (triaged harness and target misses on these rows). No rung recorded. Prior .03.
