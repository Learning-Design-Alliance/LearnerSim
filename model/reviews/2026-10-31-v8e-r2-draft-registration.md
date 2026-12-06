# v8e r2: sources of value (draft, before any run)

Redraft of `2026-10-31-v8e-draft-registration.md` after its BLOCK (`2026-10-31-v8e-review.md`), under PROCESS §10's two
rulings (failing patterns never veto; exploration must not compute counted statistics). The counted tests below were
written into this file (as a stub, kept verbatim) **before any r2 exploration run**; `v8e_explore.py` cannot compute them
(it has no gaming rates and no class-mean change of value, and `main()` asserts no output key names them).
r2 pre-checks: `v8e_explore.py --r2` (seed 0, N = 500, OMP_NUM_THREADS=1, ≤ 2 processes), `reviews/v8e-calc/r2-*.json`.

**Review findings answered.** B (V1/V2 spent): Counted tests. φ_u: Change. w_P: Calibration. EXT_VAL: Change, A2.
P2 veto: Adoption. tsup back door: A3. Port order, adolescence, EXT-only arm, base re-run: Implementation.

## Counted tests (named before exploring; `v8e_explore.py` cannot compute either)
- **C1. G3_value** (registered, `patterns.v5b_patterns`): r(gaming rate in year 2, value at the end of year 2), maths.
  Band −.35 to −.12 (`targets.current()`). Base seeds 1–4: −.346 (SD .014), 2/4. Pass: in band on ≥ 3 of 4 seeds.
  Readout version (value read at α .89, ×≈ .94) reported beside it, not counted.
- **C2. Class-level support → class-mean value change over year 1** (Lazarides, Gaspard & Dicke 2019, via K22 5.2:
  class-level teacher support in grade 5 → class interest change to grade 6, β .46, 42 classes). Harness: across
  classes, the standardised β of class-mean perceived support P at the end of the first school week on the class-mean
  change in maths value from day 0 to the end of year 1 (day 179), controlling the class-mean value at day 0. Band
  .18–.74 (derived: .46 ± 2 SE, SE ≈ √((1 − .25)/39) ≈ .14). Pass: in band on ≥ 3 of 4 seeds. Base (value follows
  class-relative beta, so class means barely move) is predicted near 0: null fails.
- Spent by the r1 exploration and therefore reported only: r(value, pre) (r1 V1), value → achievement (r1 V2),
  within-class r(value, pre), r(effort, pre), r(beta, pre) and the order, r(P, value), r(P, pre), ICC(value).
- Calibration (fitted, not tested): ach → value .09–.14 (w_B), value stability .31–.42 (φ_I), within-class r(P, value)
  .18–.29 (w_P; Lazarides' same-age within-class r(interest, support)).
- No K27 statistic is computable (the model has no boredom state); none is counted.

**Predictions (written before any full-harness run).**
- C1: −.06 to −.20. The direct term is GOAL_SCALE × GAME_VALUE ≈ .24 logit per unit value against game_disp SD 1.2, and
  value's SD falls from 1.07 to ≈ .59, so G3_value moves toward zero and may leave the band at −.12. Uncertain.
- C2: .55–.85. Class target SD ≈ SIG0 · w_P · c_P · √ICC ≈ .583 · .45 · 1.22 · .5 ≈ .16, 84% absorbed in 36 weeks
  (1 − .95³⁶), against class-mean drift of I (≈ .1); the class mean of P measures warmth with reliability ≈ .86. Likely
  above .46 and possibly above .74 (the model's warmth is fixed for the whole year; the source's year is a transition).
- Other independent statistics were considered and rejected as tests: the order (spent, and its goal leg is G1R); interest
  vs achievement stability (achievement's leg is P8-like and passes in base); support → interest within pupils (not read).

## Problem
- `value += RHO_VALUE (beta − value)` (`world.py:1581`) is value's one steady input; value copies attainment
  (r(value, pre) .79 vs K25's .10–.25 at 7–11; stability end y1 → end y2 .91 vs .31–.42; `out/COUPLING-TRACE.md`).
- EXT_VAL (1768), −.01 per externally blamed failure, relaxes only with value; its outstanding sum is attainment-graded.

## Change: `VALUE_SRC` (default 0), one function `value_update(w)` at line 1581
- **Interest state** I_id: I(0) = value(0)/SIG0 (the day-0 draw; day 0 unchanged); weekly I ← φ_I I + √(1 − φ_I²)
  (.3 g_i + .5 e_id)/SIG0. With φ_I ≈ .93 this is a state with ≈ 14 weeks of memory, not a stable trait; value, its
  low-pass, keeps .3–.4 a year. I(0) equals beta(0)/SIG0, so interest and self-concept start identical: r(value, beta)
  is reported (r2 grid .23–.34 at start y2; base .95).
- **Perceived support** P_i = tsup_i + u_i, with u ← φ_u u + √(1 − φ_u²) N(0, SD_U²). **φ_u = .975** a school week:
  Lazarides 2019 Table 2, within-class support G5 → G6 r .41 over 36 weeks (.41^(1/36) = .9755; .979 from the
  α-corrected .46, sensitivity). **ICC(P) = .21** at day 0 (Lazarides Table 1, ICC1 at the start of grade 5); SD_U is
  set at build from tsup's realised between-class variance. That scale is *learning* support ("active support and
  patience in fostering the students' learning"), not Bureau's autonomy support; v8e's P is learning support.
- **Set point** V*_id = SIG0 [w_B z_d(beta_id) + w_P c(φ_u) z(P_i) + w_I c(φ_I) I_id], w_I = √(1 − w_B² − w_P²);
  c(f) = [α²(1 + q)/((1 − (1 − α)²)(1 − q))]^(−1/2), α = RHO_VALUE, q = (1 − α) f, per component (c .93 = 1.55,
  c .975 = 1.22; beta's part at 1, it is near-persistent). Value's SD stays at its day-0 SD (r2 grid .58–.61).
- **Weekly:** value ← value + RHO_VALUE (V* − (value + X)), X the outstanding EXT hits; P reads tsup *before*
  `weekly_belonging` updates it, as line 1581 does (the r1 script read it after: port fixed).
- **EXT_VAL.** K4 sources only its direction, and only for teacher-blamed failures (anger lowers value "slightly", K4
  design); no source gives its size or persistence. Registered: hits stay (−EXT_VAL, attribute() unchanged) but are
  transient, X shrinking by HELP_DECAY .7 a school day, **a placeholder that in effect removes EXT_VAL** (outstanding
  sum ≈ 1/30 of base). Cost of leaving it as is: at w_B = 0, ach → value .25 (r1 A1), so the first failure rule fires and
  v8e cannot be calibrated. Reported arms: EXT-only and EXT_VAL = 0 (A2).
- Streams seed + 7760 (I), + 7761 (u), created only when on. **Scope:** base runs (`w.adol` off). With adolescence on,
  TV_W·tsup would count support twice; checks.py refuses VALUE_SRC with adolescence until a registration merges them.

| Constant | Value | Source or role |
|---|---|---|
| φ_u | .975 / week | Lazarides 2019 Table 2 (support r .41, one year) |
| ICC(P) | .21 at day 0 | Lazarides 2019 Table 1 (learning support) |
| w_P | **fitted** [.2, .7] | within-class readout r(P, value) .18–.29 (Lazarides Table 2, same age) |
| w_B | **fitted** [0, .3] | K25 ach → value .09–.14 (Garon-Carrier 2016 Fig. 2; Vu 2024) |
| φ_I | **fitted** [.85, .99] | K25 stability .31–.42 (Garon-Carrier latent .31, .42) |
| HELP_DECAY .7 (for X) | placeholder | no source; in effect removes EXT_VAL |
| SIG0, .3/.5, RHO_VALUE, EXT_VAL, c, w_I | existing / closed form | unchanged / construction |

## Pre-checks (r2 grid, `--r2 --norm --extdecay --icc .21 --phiu .975`; reported statistics only)
**A1. Calibration feasibility** (ach → v and stability as in r1; r(P, v) within class, readouts α .90).

| w_P | w_B | φ_I | ach → v | stab | r(P, v) within / cohort | r(P, pre) | ICC(P) y2 | SD(v) |
|---|---|---|---|---|---|---|---|---|
| .31 | .05 | .93 | .021 | .35 | .13 / .18 | .07 | .29 | .59 |
| .45 | 0 | .93 | .054 | .39 | .22 / .31 | .16 | .28 | .58 |
| .45 | .05 | .93 | .060 | .39 | .22 / .31 | .12 | .29 | .59 |
| **.45** | **.10** | **.93** | **.120** | **.41** | **.24 / .32** | .17 | .28 | .59 |
| .45 | .10 | .95 | .100 | .48 | .23 / .31 | .17 | .29 | .60 |
| .60 | .10 | .93 | .087 | .47 | .34 / .45 | .19 | .28 | .59 |

- All three targets are met together near w_P .45, w_B .10, φ_I .93. r(P, v) moves with w_P only (.13 / .23 / .33 at
  .31 / .45 / .60 whatever w_B and φ_I); stability rises with w_P (P is steadier than I), so φ_I and w_P are fitted jointly.
  Path SE at N = 500 ≈ .045: ach → v jumps by that between neighbours (.021 vs .062 at w_B .05).
- The realised cohort r(P, value) at w_P .45 is .31, Bureau's MASEM total; .31 as an internal weight gave .18 (review).
**A2. EXT arms** (base value update): EXT-only transient: r(v, pre) .68 (base .73), ach → v .09, stability .92, mean value
  −.13 (base −.46); EXT_VAL = 0: .68, .11, .89, −.12. So EXT_VAL carries most of the level shift (+.33 of +.46) and little of
  the coupling; the set point carries the decoupling. EXT-only is run beside v8e on seeds 1–4 (Implementation).
**A3. The tsup back door.** tsup is per learner: `tsup += RHO_TS (warmth + TS_AE·ae − tsup)` (1627), and ae reads
  bel_logit (BS_REC·z) and g_map (GOAL_FAIL), both attainment. Base r(tsup, pre) .20 (EXT-only .22–.24); v8e r(P, pre)
  .12–.19 (r1's .05–.10 prediction was wrong). ICC(P) rises from .21 at day 0 to .28 at start y2 (class-mean ae: classes
  are h-sorted). This is differential treatment through engagement (Skinner & Belmont 1993, K22 6.1): sourced, small
  (≈ .03 on r(v, pre) at w_P .45), and inside the first failure rule. Disclosed, not removed.
**A4. Degrees of freedom:** 3 fitted (w_P, w_B, φ_I) on 3 targets; C1 and C2 are not among them and were never computed.
  C2 depends on w_P and ICC(P) at the class level, which the individual-level fit does not set (the prediction is algebra).

## Calibration (seed 0, N = 1,500, lean loop `v8e_explore.py --r2`, before any test; records in PREREGISTRATION)
1. w_P on a 1-D grid {.35, .40, .45, .50, .55} at w_B .10, φ_I .93: linear fit of r(P, v) within, take .235.
2. w_B {0, .05, .075, .10, .125, .15} × φ_I {.92, .93, .94, .95} at that w_P: quadratic surfaces, minimise Σ((stat − mid)/
   half-width)² (mids .115, .365). 3. Confirm r(P, v) still in band at the chosen point (else redo step 1 once).
- **Failure rules (not run if any fires):** ach → v > .14 at w_B = 0; any constant at a range edge; a target unreachable;
  SD(value) outside .50–.70. Garon-Carrier's stabilities are latent AR paths, the harness a zero-order r (≈ +.02, disclosed).

## Adoption and no-harm (PROCESS §10 as ruled 2026-10-31)
- **Adopt** iff calibration succeeds, **C1 and C2 each pass on ≥ 3 of 4 seeds**, and no carried pattern is harmed.
- **Carried** (base passes ≥ 3 of seeds 0–4): AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, IL3, KP-c, KP-g, LA, LF, N1, N2,
  NW-h, P1, P3, P11, P13, PS4, S1, SL1, TF, TG, TK. **Harm:** ≤ 2 of 5 seeds, or an edge-sitting statistic of a carried
  pattern shifted > 2 base SDs toward its edge: **G2_share** ([sealed], SD [sealed]), **G2_partial** (−[sealed], SD [sealed]), **AT5_d**
  (.012, SD .045). G2_share is predicted to fall (value's mean −.46 → 0 lowers the gaming logit): away from its edge.
- **Failing patterns are reported, never vetoes:** P2 (achievement predicted +.02 to +.05 from .797; self-concept half
  −[sealed] → into band, a calibration half), G1R and G4_skip (unchanged ±2 SD: goals keep GOAL_FAIL), P8 (P8b falls [sealed]–[sealed],
  stays > [sealed]), B1, W1, H1 (not carried), G4_wa and G4_map (G4 fails). Paired shifts in base SDs, and total passes.
- **Level panel** (value mean +.46: effort ≈ +.23, rate ≈ +15%): post mean, P13, C4S, KP-b/c, T1, LB_ratio_k, with the
  EXT-only arm separating the level shift from the decoupling. Excluded as before: M1–M3, EE2, SP1, LD, LE, P6, P9, C4m;
  KPa_diff, T1_pass_share, M4_downhill, M4_reciprocity, PS1, PS2.
- Verdict: `v8e: w_P .. w_B .. φ_I .. | C1 .. (k/4) C2 .. (k/4) | harmed: .. | P2 Δ .. SD | ADOPT / NOT ADOPT`.

## Implementation (after review; code frozen during every batch, PROCESS 8–9)
- **Base re-run first:** seeds 0–4 at full size with the new harness (C2, MA_* reported statistics: r(v, pre), v → ach,
  ach → v, stability, r(P, v), r(P, pre), ICC(P), r(v, β), the order) before any v8e test, so the null has them.
- **Exact switch-off:** L0, SLOW regression on `out/reference-n500-seed0.json` exactly, plus ndarray SHA-256 and the
  bit-generator states of rng / resp_rng at days 0, 45, 179, 180, 359; no 7760/7761 stream; attribute() and school_day()
  write nothing new. L1 inert setting (test-only V* = beta, c = 1, X off) reproduces base exactly.
- **Port:** value_update reads beta after its update and tsup before `weekly_belonging`; X is given back at the end of
  school_day, where the script does it. Restatement: the implementation reproduces `v8e_explore.py --r2`'s reported
  statistics at one grid point exactly; any mismatch is a port bug, not a tolerance.
- L2 c(f) closed form within 1% by simulation; L3 ICC(P) at day 0 = .21 ± .005; L4 one hit's X after t days =
  EXT_VAL·.7^t; L5 checks.py fails on any value relaxation outside value_update; L6 bounds, w_B² + w_P² ≤ 1;
  L7 VALUE_SRC with adolescence raises.
- Arms on seeds 1–4: null (re-run base), v8e, EXT-only. If adopted: full re-baseline, diagnosticity, history emulators.

## What would falsify it
v8e claims value copies attainment because it lacks other sources, and that an interest state, perceived learning support
and a small attainment term give K25's coupling and K22's class-level support effect. Falsified if: (1) the first failure
rule fires at full size; (2) C2 fails (class support does not move class value at the source's size); (3) r(β, pre), true
score, falls by more than [sealed] paired (seed 0 shows ≈ [sealed] through value → effort → beta); (4) G1R, G4_skip or B1_test move
more than two base SDs (an undisclosed reach of value into goals or belonging). If C2 passes and P2_achievement rises, the
maths–verbal separation rested on value copying each domain's attainment: queued for system diagnosis with P2's sources.

## Sources not used
- **Identity:** no sized identity → value path at 7–11 (I2 5.7 is undergraduate intention; Arens 2019 abstract only);
  `ident` carries ID_REC·z. Reported: r(ident, value). **Utility, cost:** no hook in the model.
- **Out-of-class (K23):** no hook (`x` never updated outside tasks; summer and activities absent); I's innovations stand
  in for those sources until K23 stage 2–3. **K26 5.5–5.9:** no number on task value. **K27:** value feeds boredom (4i);
  no boredom state, so no statistic. **Enthusiasm:** K22 stage 2 with K19 exhaustion. **Goals:** 4b, separately.

## Caveats
- Not blind: the coupling trace showed P8b, P2, G1R, G4_skip on seed 0 (reported only). The r1 and r2 explorations
  computed every "reported" statistic above; neither computed C1 or C2.
- Lazarides is a transition year in German grade 5 (age 10–11), the model's year 1 is age 8.5–9.5 with one teacher for
  both years; its learning-support scale is not autonomy support. N = 500 exploration on one seed.
