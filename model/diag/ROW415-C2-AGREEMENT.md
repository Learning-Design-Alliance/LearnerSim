# Row 415: the targets readout and the advice readout read the same model (25 Nov 2026)

**Asked.** Row 400 found that the targets readout's C2 configuration runs V8F and V8E2 and the advice base does not.
Decide which is right and make them agree, so that the targets and the advice read the same model.

**Design.** `diag/row415_c2_agreement.py`; its docstring is the pre-registration, committed alone before any run.
Amendment 1 is plumbing made before any result was read: the clone also carries the targets files, which the targets
readout imports. Spent seed 0 only. No held-out target and no corpus was read. No model file or constant changed.
Output: `diag/out/row415/report.json`. Compute: 9 jobs on 4 local workers, about 2 minutes wall.

## Which side is right: the targets side, and D0027 has already made the base agree

The targets readout (`clone_lab.readout_targets`) always adds `emulator_v2.R5`, the motivation stack with V8F and V8E2
on, and the measurement flags `H`. The advice readout (`row403b_open_cells.rb_readout`) sets `release_base.REL` on
every design world. Row 400 ran on REL as it stood before D0027, and that REL left R5 out. D0027 (David, 24 Nov: "put
R5 in the release base") then moved R5's nine settings into REL and into world.py's defaults, because every V1 target
is read with R5 on. Row 400's runs were made before that decision. So the targets side was right, and the advice
readout, which imports REL, now runs R5.

## Result

```
ROW 415: FLOOR PASS
ROW 415: TARGETS AND ADVICE READ THE SAME MODEL (576 world constants identical; H cannot reach the advice: patterns not imported)
ROW 415 BESIDE: R5 reaches the advice readout at seed 0 (E1 +0.013, E2 +0.060, E3 -0.082, E6 +0.017, E7 +0.007, E8 +0.033, E9 +0.038)
```

- **Floors.** S1: R5's nine settings are all in REL with equal values, and world.py's defaults are REL. FM: an
  advice-side capture with R5 set off differs from the targets capture on exactly R5's nine keys. FD: the advice plant
  (R188_NOHALF 0) changes the advice digest. FH and FN passed.
- **Module state.** The world module as each readout's own code path leaves it at its first statistic (targets) or at
  its first design-world install (advice) is identical: all 576 public constants are the same, with no allowed
  difference needed.
- **H.** The three flags live in patterns.py and change how target statistics are computed. The advice readout never
  imports patterns. Its whole job with H set gives the same digest and the same E1-E9 as without H.
- **Beside (one seed, a reach check, not a size).** R5 does reach the advice comparisons. Every advice number row 400
  printed was read with R5 off, so those numbers are numbers on the old base.

## What changed, and what follows

- **No code change.** Neither readout needed one: D0027 made REL the targets' configuration, and the advice readout
  takes REL. No pinned file or model change is proposed.
- **Row 400's TGT-ONLY class no longer holds.** Row 400 classed value/R1-slow-consolidation, value/R3-realism-rises,
  self-concept/general-factor-noise and self-concept/suppression-artefact as "(a) by construction" because V8F and V8E2
  were off in the advice. On the current base those mechanisms run in the advice, so their advice has to be read by
  run. Row 417 does this.
- **Row 400's advice sizes are on the old base.** That includes the four (b) rivals that row 416 discloses and the (c)
  rival. Row 417 re-reads them on the current base.
