# G6 diagnosis: why E3's systematic part is negative on the varying-slope null worlds (10 Nov 2026, after)

**Verdict: `SLOPES OFFSET: CAUSE NOT FOUND`**

The verdict is the registered rule's, read literally. "Mechanical" needed a shared-slope oracle to reproduce E3's offset,
and it does not. "Misfit (fixable)" needed an E3 variant that removed it, and none was tried. The diagnosis still
localised the offset:

- **On spent half A, about two-thirds of the slopes family's −.0032 is not slope heterogeneity.** The same seeds' draws
  fitted with one shared slope ("none" controls) read −.0022 ± .0011.
- **On spent assist17, all of it is.** The paired heterogeneity effect is −.0032 ± .0010, against +.0006 for the controls.
- **The heterogeneity effect depends on corpus structure.** It is larger where gap rows sit at much lower opportunities
  than same-session rows. On half A, by Lu-only and Mc-only refits (2 seeds each), it comes from combination slopes, not
  learner slopes.
- **Scaled to real heterogeneity, it is not shown to be small.**

- Prior, committed before anything was opened or run: `out/ledger/prior-g6-slopes-diagnosis.json`. It was
  written knowing the brief's family means (−.0032, −.0026) and the item-frequency diagnosis.
- Script: `diag/g6_slopes_offset.py`. It imports pinned code read-only and edits no pinned file.
- Aggregates: `out/audit/g6-slopes-diagnosis-2026-11-10.json`. Per-row arrays stay in `<working copy>/g6slopes`.
- **Read:**
  - The cached G6 E3 null fits of spent half A (`flight2/g6-A`) and spent assist17 (`flight2/g6-assist17`), plain and
    slopes.
  - The planted worlds, recomputed.
  - Real outcomes of spent half A and assist17, for the heterogeneity measure only.
  - Half B's structure-only cache, through `flight2_floor.structure_frame` (its outcome guard asserted; planted outcomes
    only).
- **Never opened:** any half-B outcome or sealed output.
- **Compute:**
  - 73 E3 fold fits, all run as `flight2.job_e3` calls `preflight2.run_e3` for a null job: 48 on half A (about 5.7 min
    each) and 25 on assist17 (about 2 min each).
  - At most 2 fit processes at nice 19, except a stray third fit killed at 26 s and three 10-30 s analysis passes run
    beside the fits.
  - One container restart (about 01:07) cost one fit, which was redone.
  - Wall time 00:50-04:20 UTC.

## 0. Checks before any number was read

| check | result |
|---|---|
| my world builder in `full` mode against `reflight_floor_v3_rehearsal.truth`, seed 2001 | bit-equal |
| my split of the statistic against `flight1_bridge06.stat(2, ctx_judged, ·)` | max abs difference 1e-16 |
| base refits (full s2001 f0, plain s1001 f0) against the sealed null fits | max abs dP 0.0 |
| family means re-computed from the cached fits | half A: plain −.0003, slopes −.0032; assist17: plain +.0018, slopes −.0026 (the brief's numbers) |

## 1. Is it learner or combination heterogeneity? Paired controls

Each Lu-only (slope .3 Lu), Mc-only (slope .3 Mc) and **none** (one shared .3 slope) world shares alpha, delta, the kept
multiplier and the outcome uniforms with the full slopes world of the same seed. The none world is a plain world, so
world-minus-none is a paired heterogeneity effect.

T(p_true − E3), the systematic part, judged context, all rows:

| seed | full (cached) | none | full − none | Lu-only − none | Mc-only − none |
|---|---|---|---|---|---|
| half A 2001 | −.0057 | −.0055 | −.0002 | −.0005 | −.0006 |
| half A 2002 | −.0017 | −.0030 | +.0013 | +.0008 | −.0008 |
| half A 2003 | −.0025 | +.0013 | −.0038 | | |
| half A 2004 | −.0047 | −.0027 | −.0020 | | |
| half A 2005 | −.0015 | −.0008 (f3 clipped .106: C7-invalid) | −.0006 | | |
| **half A mean (SE)** | **−.0032 (.0008)** | **−.0022 (.0011)** | **−.0011 (.0009)**; without 2005 −.0012 (.0011) | +.0001 (.0007), n 2 | **−.0007 (.0001), n 2** |
| assist17 2001-2005 | −.0042, −.0023, −.0040, −.0028, +.0002 | −.0000, +.0026, +.0015, −.0029, +.0018 | −.0041, −.0049, −.0055, +.0000, −.0016 | | |
| **assist17 mean (SE)** | **−.0026 (.0008)** | **+.0006 (.0010)** | **−.0032 (.0010)** | not fitted | not fitted |

- **Half A: mostly world scatter.** The none controls carry −.0022 of the −.0032.
  - The plain worlds' world-to-world SD is .0025, so a 5-world family mean has an SE of .0011 with no effect at all.
    The ±.0025 limit is about 2.3 of those SEs.
  - The heterogeneity part is −.0011 ± .0009, 4 of 5 seeds negative.
- **Assist17: heterogeneity, at about three times half A's size.**
- **Lu or Mc (Q1), half A only:** Mc-only reproduces the paired effect (−.0007 on both seeds); Lu-only does not (+.0001).
  This is on 2 seeds each and is weak.
  - Lu-only and Mc-only are not additive to the full world on seed 2002 (+.0013). At n = 2 that is within noise.

## 2. Where it sits, and whether it is the link's convexity (Q2)

- **Not the convexity of a heterogeneous slope through the logistic link.** A shared-slope oracle with the true alpha and
  delta, and the best common slope fitted by likelihood, reads through the same statistic as:

  | world | half A | assist17 | half B structure |
  |---|---|---|---|
  | Lu-only | +.0001 ± .0001 | +.0002 | −.0000 |
  | Mc-only | +.0009 ± .0020 | | |
  | full | +.0010 ± .0019 | +.0017 | −.0019 |

  It has the wrong sign or is noise. So the offset is not what any common-slope predictor would carry.
- **By learner:** in E3's cached fits, D is negative in the top Lu quintile on every world of both corpora (half A
  −.006 to −.009).
  - E3 under-predicts same-session rows more than gap rows for fast learners.
  - E3's effective slope shortfall runs from −.12 (slowest quintile) to +.20 (fastest) against planted .17-.70. Its
    per-learner state recovers about 40% of the heterogeneity.
  - An oracle given exactly that smooth shortfall reads +.0002. So the offset is not a smooth slope lag either.
- **The gap term moves:**
  - Plain fits: dose about +.016 at 28 days, last increment 0, beta .16.
  - Slopes-type fits: about +.034 at 28 days, a 365-3000 d increment of .45-.76, beta .20-.26.
  - Forgetting lowers gap-row predictions, which pushes D up, not down. The no-gap-term refits that would have isolated
    the term were dropped for the paired controls: 1 fold of 5 was done.
- **By stratum and structure:** both corpora's negative contributions sit in first-try rows at low opportunity bins.
  - Same-session rows sit later than gap rows within the opportunity bins. The difference in log(1 + opp) is .39 on half
    A, .76 on assist17 and .41 on half B's structure.
  - The effect is larger where that difference is larger. That fits a slope-dependent error that grows with practice,
    which the opportunity strata (0-2, 3-9, 10-29, 30+) only partly absorb.

Read with these caveats: E3's per-combination practice handling is the likely seat, but it is not proven, and no variant
was fitted.

## 3. Real slope heterogeneity (Q3)

The estimator is the same everywhere:
- a common-slope fixed-effects logistic fit (learner and item one-hot plus log(1 + opp), C = 1);
- then a one-step (intercept, slope) deviation per learner and per KC combination (at least 30 rows);
- then a DerSimonian-Laird between-group variance, bootstrapped over groups.

The plain world is the measure's floor. The Lu-only and Mc-only worlds calibrate it: the measure recovers 49-80% of the
planted learner variance and 21-35% of the planted combination variance.

| | learner tau² (real) | planted-measured | R (real / planted) | combination tau² (real) | planted-measured | R |
|---|---|---|---|---|---|---|
| half A | .0090 ± .0009 | .0191, .0164 | **.51 ± .07** | .0185 ± .0031 | .0077, .0077 | **2.25 ± .46** |
| assist17 | .0088 ± .0006 | .0215, .0242 | **.39 ± .04** | .0239 ± .0040 | .0105, .0095 | **2.32 ± .45** |

- Real learners vary about half as much as planted.
- Real KC combinations vary more than twice as much. This measure may also pick up item composition drifting along
  opportunity, so treat R_combo as a ceiling.

## 4. Scaled to real data, and half B (Q4)

The offset is assumed linear in slope variance; this was not tested on E3.

| corpus | scaling | real-scaled offset | 95% interval | inside ±.0025? |
|---|---|---|---|---|
| half A | components: (Lu − none) R_L + (Mc − none) R_C | **−.0015** | [−.0025, −.0006] | no (by .00004) |
| half A | full − none, times max R | −.0024 | [−.0062, +.0014] | no |
| assist17 | full − none, times R_learner (floor) | −.0013 | [−.0021, −.0004] | yes |
| assist17 | full − none, times R_combo (ceiling) | **−.0075** | [−.0131, −.0019] | no |

**Half B, structure only.**
- Half B's same-minus-gap log(1 + opp) difference (.41) is close to half A's (.39), so it is the same tutor, items and KC
  model in structure.
- Interpolating the paired effect linearly between half A and assist17 gives −.0012 planted on half B's structure. That
  is a two-point assumption, not a fit.
- Scaled like half A, about −.0015 on real half B, with an interval reaching the ±.0025 limit.
- This is not Best-LR's +.0008 on half B (G9): that is another model's null, and the oracle shows the offset is not common
  to shared-slope predictors.

"Small" (defined before running: the real-scaled 95% interval inside ±.0025) is not met on half A, and not on assist17
under its combination scaling.

## 5. Priors against outcomes

| prior | p | outcome |
|---|---|---|
| verdict MECHANICAL, SMALL | .35 | no |
| MECHANICAL, MATERIAL | .15 | no (oracle refutes "mechanical") |
| E3 MISFIT (fixable) | .12 | not tested |
| CAUSE NOT FOUND | .38 | **yes**, with the localisation above |
| Lu dominates / Mc dominates / both | .35 / .30 / .35 | Mc on half A (2 seeds each) |
| Lu-only + Mc-only reproduce full | .60 | not additive at n 2; within noise |
| oracle reproduces sign | .60 | no |
| real-scaled offset, half A (80% interval [−.003, 0]) | −.0012 | −.0015 [−.0025, −.0006] |
| real learner ratio .3-.8; combination ratio .2-.7 | | .51 (in); 2.25 (well above) |
| half B estimate smaller than half A (p .5) | | about equal by structure |
| not foreseen | | two-thirds of half A's −.0032 is world scatter that the none controls also carry |

## 6. What this means for the G6 decision (David's)

- **The family clause cannot resolve ±.0025 with 5 worlds.** World scatter alone gives a family mean an SE of .0011.
  Half A's slopes "failure" is mostly that.
- **A real E3-specific heterogeneity effect exists.** It is −.0011 ± .0009 on half A's structure and −.0032 ± .0010 on
  assist17's.
- **Under half B's real T it would plausibly sit at about −.001 to −.002**, more if real combination heterogeneity is as
  large as the measure says.
- **Judging E3 by its bias-corrected T subtracts the pooled null mean**, which includes the slopes worlds. That removes
  some of this offset, but only at the planted heterogeneity, not the real one.
- **Before G6 is judged on slopes,** the family clause would need either paired controls (world minus its none world,
  as here) or more worlds per family.
