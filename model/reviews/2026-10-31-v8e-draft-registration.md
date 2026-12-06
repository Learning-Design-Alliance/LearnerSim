# v8e: sources of value (draft, before any run)

QUEUE 4c-m step 3. Pre-checks: `v8e_explore.py` (monkeypatched, world.py not edited; seed 0, N = 500,
OMP_NUM_THREADS=1, ≤ 2 processes), outputs in `reviews/v8e-calc/`. **These runs compute only K25/K22-type
statistics** (value, self-concept, effort against the maths test; value's stability; the year-2 cross-lagged
paths without their autoregressions; inputs' ICCs). No registered pattern statistic was computed, printed or read.

**Pre-check outcome, stated first.**
- **K25's targets are jointly reachable** with two fitted constants (w_B, φ): at w_B .05, φ .93, r(value, pre) .23,
  ach → value .11, value → ach .02, stability .36 (A1). Base: .73 / .08 / .22 / .91.
- **EXT_VAL, not beta, is the larger attainment feed once beta's pull is cut** (A2): with no beta term and EXT_VAL
  as now, r(value, pre) .40 and ach → value .25 (out of reach). Its hits must be transient, not only "decay".
- **Expected verdict: K25 tests pass, adoption blocked by P2_achievement** (edge-sitting; predicted rise past .80,
  from the trace's trait arms). G1R, G4 and P8b do not move into band (known from the trace; not counted).
- Goals are left to a separate registration (4b). Identity, utility, cost, out-of-class activities and K26's
  sources have no sized path into value or no hook in the model; they are not inputs (Sources not used).

## Problem
- `value` has one steady input: `value += RHO_VALUE (beta − value)` (`world.py:1581`), beta being a 10-week moving
  average of class-relative practice accuracy. Value copies attainment: r(value, pre) .79 at the start of year 2,
  against K25's .10–.25 at ages 7–11 (`out/COUPLING-TRACE.md`). Order value ≥ beta > effort breaks K25's
  self-concept > effort ≈ value > goals. Value's y1 → y2 stability .91 (end y1 → end y2; K25 .3–.4).
- Second feed: EXT_VAL (`world.py:1768`), −.01 per failure blamed on an outside cause, undone only by the beta pull.
- Value reaches learning through effort (.5 value, 1052), rate (RATE_V, 988) and test τ (1825); v8e leaves the
  reach as is, so the reverse path (value → achievement) is a test, not a knob.

## Sources and design match
- **K25 targets** (observed r with maths achievement unless stated; model ages 8.5–10.5, so the primary rows):
  - r(value/interest, achievement) **.10–.25** at 7–11 (Garon-Carrier 2016 Table 2: .11, .13, .22; TIMSS 2019 G4
    liking .19–.24, derived; Lepper 2005 .27 at grades 3–8). Harness: noisy readout α .80 (K25 6.3), cohort.
  - Cross-lagged, latent: ach → value **.09–.14**, value → ach **−.01, .02** (ns) (Garon-Carrier Fig. 2; Vu 2024
    "other constructs" .091 / ns). Harness: one school year (start → end of year 2), true value, observed test.
    Mismatch: the source adjusts achievement for general ability; the model's test is not adjusted.
  - Stability **.31–.42** (Garon-Carrier latent: .31 over one year, .42 over two). Harness: r(value at end y1,
    value at end y2), true value, same time of year.
  - Effort self-report .25–.35 (Lei 2018); self-concept .35–.45 at 9–11 (K25 2.1–2.2).
- **K22.** Perceived autonomy support → intrinsic value: MASEM total ≈ .31 (Bureau 2022 Table 4, .07 direct + .24
  through needs, derived); ρ .48 (Table 1) is a same-reporter upper bound. Perceived support is mostly individual:
  between-class share ≈ .2 (K22 stage 1, citing Lazarides 2019; **the .21 is not in K22 5.2's read summary: verify
  before review**). Enjoyment ICC(1) .08–.09 (Frenzel 2009). Perceptions move faster than beliefs (Bong 2005).
- **Eccles' components** (F3 3.1–3.3): values are domain-specific from age 7 and separate from competence beliefs.
  Interest/intrinsic value = the trait I below. Attainment, utility and cost: see "Sources not used".

## Change: `VALUE_SRC` (default 0)
One function `value_update(w)` replaces line 1581 (one rule in one place); every reader of `w.value` is unchanged.
- **Interest** I_id (learner × domain): I(0) = value(0)/SIG0 (the existing day-0 draw, so day 0 is unchanged);
  weekly I ← φ I + √(1 − φ²)·(.3 g_i + .5 e_id)/SIG0, the day-0 draw's general/domain split; SIG0 = √(.3² + .5²).
- **Perceived need support** P_i = tsup_i (class warmth, as now) + u_i; u ← φ u + √(1 − φ²)·N(0, SD_U²).
- **Set point** V*_id = c(φ)·SIG0·[w_B z_d(beta_id) + w_P z(P_i) + w_I I_id], w_I = √(1 − w_B² − w_P²); z over the
  cohort each week. c(φ) = [α²(1 + q)/((1 − (1 − α)²)(1 − q))]^(−1/2), α = RHO_VALUE, q = (1 − α)φ: value's
  stationary SD stays at its day-0 SD (otherwise the low-pass shrinks it to ≈ .40; base grows it to 1.07).
- **Weekly** value ← value + RHO_VALUE·(V* − (value + X)) on the hit-free value, X the outstanding EXT hits.
- **EXT_VAL transient.** A hit still lowers value by EXT_VAL (attribute(), unchanged) and adds EXT_VAL to X; each
  school day (1 − HELP_DECAY)·X is given back and X shrinks by it, the decay v6b gives helplessness.
- Summer: no weekly update, so I and u do not drift over the break.

| Constant | Value | Source or role |
|---|---|---|
| w_P | .31 | K22 1.1, Bureau 2022 MASEM total (sensitivity .45) |
| ICC(P) | .20 | K22 stage 1 (verify); SD_U set at build from tsup's realised between-class variance |
| φ_u | = φ | one persistence for both non-attainment inputs; value, their low-pass, is steadier (Bong) |
| SIG0, .3/.5, RHO_VALUE .05, EXT_VAL .01, HELP_DECAY .7 | existing | unchanged |
| c(φ), w_I | closed form | construction (unit variance, day-0 SD) |
| w_B | **fitted**, [0, .30] | K25 ach → value .09–.14 |
| φ (weekly) | **fitted**, [.85, .99] | K25 stability .31–.42 |

Streams: seed + 7760 (interest innovations), + 7761 (u). Created only when VALUE_SRC = 1 (v8a uses 7750–7755).

## checks.py (at implementation)
- **L0** switch off: the SLOW regression reproduces `out/reference-n500-seed0.json` exactly; no 7760/7761 stream,
  v8e fields None, attribute() and school_day() write nothing new.
- **L1** inert setting: VALUE_SRC = 1 with a test-only RAW_B (V* = beta, c = 1) and the EXT transient off gives the
  base world exactly: the change replaced line 1581 and nothing else.
- **L2** c(φ): a unit AR(1) relaxed at α for 10⁵ weeks has SD within 1% of 1/c. **L3** ICC(P) at day 0 = .20 ± .005.
- **L4** one hit's outstanding amount after t days is EXT_VAL·HELP_DECAY^t. **L5** checks.py fails on a second
  `RHO_VALUE *` in world.py. **L6** bounds; w_B² + w_P² ≤ 1.
- **Restatement**: the implemented VALUE_SRC reproduces `v8e_explore.py`'s K25 statistics at one grid point exactly.

## Null and pre-checks (`reviews/v8e-calc/*.json`; seed 0, N = 500; "noisy" = readout α .80)
**A1. Joint feasibility** (r with the start-of-y2 pre-test; paths over year 2; stability end y1 → end y2).

| arm | r(v, pre) noisy / within | ach → v | v → ach | stab | r(v, post) | r(eff, pre) | r(β, pre) |
|---|---|---|---|---|---|---|---|
| base | .73 / .75 | .079 | .218 | .91 | .76 | .59 | .70 |
| w_B 0, φ .93, EXT as now, no c | .40 / .42 | .253 | −.015 | .46 | .45 | .43 | .67 |
| w_B 0, φ .93, EXT_VAL 0, no c | .12 / .11 | .084 | −.031 | .34 | .18 | .34 | .69 |
| w_B 0, φ .93 | .16 / .15 | .057 | .017 | .34 | .23 | .37 | .65 |
| w_B .05, φ .90 | .23 / .24 | .127 | −.026 | .31 | .32 | .37 | .67 |
| **w_B .05, φ .93** | **.23 / .22** | **.111** | **.023** | **.36** | .30 | .36 | .68 |
| w_B .05, φ .95 | .24 / .24 | .081 | .007 | .44 | .26 | .36 | .67 |
| w_B .10, φ .93 | .28 / .29 | .131 | −.068 | .38 | .30 | .36 | .65 |
| w_B .05, φ .93, ICC(P) .22 realised | .24 / .25 | .081 | −.017 | .35 | .26 | .40 | .68 |
| w_B .05, φ .93, w_P .45 | .23 / .22 | .120 | .002 | .40 | .30 | .38 | .67 |

Rows without "no c" use c(φ) and the EXT transient. Sampling SE of a path at N = 500 ≈ .045 (rows jump by that).
- The band region is w_B ≈ .03–.08, φ ≈ .92–.95. r(v, pre) sits at .16 with no attainment term (the reverse path
  and the transient) and reaches .25 near w_B .08, so the cross-sectional band is met but near its top.
- **A2. EXT_VAL.** As now, its hits relax only at RHO_VALUE (.05 a week), so a learner's outstanding sum ≈ EXT_VAL ×
  weekly external failures / .05: an attainment-graded offset (value mean −.46 at y2 in base, ≈ 0 with the
  transient). Even at w_B = 0 it sets ach → value at .25. With HELP_DECAY the offset is ≈ 1/30 as large.
- **A3. Null on the tests.** Base fails V1 (.73), V2 (.22) and V4 (value ≥ beta). The age rise (+.03) and ach →
  value (.08, latent) are already near band in base, so neither is a test. G3_value base fails its pass rule (2/4).
- **A4. Algebra.** V1 is not set by the fit: the fit reads lagged change (ach → v) and stability; at w_B = 0 V1 is
  already .16, carried by value → learning, which v8e does not touch. V2 is value's reach, unchanged by v8e: it
  falls from .22 to ≈ 0 only because value no longer tracks the gains it would be credited with.
- **A5. Degrees of freedom:** 2 fitted (w_B, φ) on 2 K25 targets; w_P, ICC(P) from K22; the rest existing or
  construction. Tests below are not among the two targets.

## Calibration (seed 0, N = 1,500, before any test)
- Lean loop (`v8e_explore.py` restated in world.py; no harness, so no registered statistic is seen).
- Grid w_B ∈ {0, .025, .05, .075, .10, .15} × φ ∈ {.90, .92, .93, .94, .95, .96}; fit a quadratic surface to each
  target over the grid and take the minimum of Σ((stat − mid)/half-width)², mids .115 (ach → v) and .365 (stab).
  Record w_B, φ and the K25 values in PREREGISTRATION before the test runs.
- **Failure rules (not run if any fires):** ach → value > .14 at w_B = 0 (attainment enters value elsewhere: next
  is value's reach, trace candidate 3); w_B at its cap; no φ in range reaches .31–.42; value's SD outside .50–.70.

## Tests (counted; seeds 1–4, full size, the patterns.py harness gains MA_* statistics for every run, base too)
| # | Statistic (as the source computes it) | Band | Pass rule | Why the fit does not set it |
|---|---|---|---|---|
| V1 | r(value, pre), α .80 readout, cohort, start y2 | .10–.25 | ≥ 3 of 4 | A4: reverse path, not the lagged term |
| V2 | value → post, std. β given pre (year 2) | −.05 to .10 | ≥ 3 of 4 | value's reach is unchanged |
| V6 | G3_value, r(gaming, value) (targets.py) | −.35 to −.12 | paired shift toward 0 on 4/4 and in band ≥ 3/4 | gaming's value term is unchanged |
Prediction: V1 .19–.25, V2 −.04 to .05, V6 −.06 to −.20 (its direct value term alone gives ≈ −.1: GOAL_SCALE ×
GAME_VALUE ≈ .24 logit per unit value against game_disp SD 1.2), so V6 may pass through the band and leave it at −.12.

## Held-out registered statistics: predictions (base: seeds 1–4 mean (SD), passes; bands from `targets.current()`)
| Statistic | Band | Base | Predicted under v8e | Role |
|---|---|---|---|---|
| G1R_map / pap / pav | .05–.21 / .02–.18 / −.22 to −.06 | .266 / .002 / −.361, 0/4 | each within ±2 SD (GOAL_FAIL untouched) | reported; known from trace |
| G4_skip | −[sealed] to −[sealed] | −[sealed] ([sealed]), 0/4 | within ±[sealed] | reported; known from trace |
| G4_wa, G4_map | [sealed]–[sealed]; −[sealed] to −[sealed] | [sealed] ([sealed]) 3/4 edge; −[sealed] 4/4 | unchanged | carried |
| P8_pre_gain | −[sealed] to [sealed] | [sealed] ([sealed]), 0/4 | falls [sealed]–[sealed], stays > [sealed] | reported; trace trait arms .17–.20 |
| P8_pre_post | [sealed]–[sealed] | [sealed] ([sealed]), 0/4 | falls ≤ [sealed] | reported (P8 counted once, fails) |
| P2_achievement | .55–.80 | .797 (.010), 2/4, edge | **rises .02–.05 (harm)** | no-harm, blocks |
| P2_self_concept | −.05 to .25 | −.189 (.043), 0/4 | rises .3–.5 (trace −.26 → +.14 to +.33) | reported (calibration half) |
| G3_pap | −[sealed] to [sealed] | −[sealed], 4/4 | unchanged | carried |
| G2_share; G2_heavy | .01–.06; .05–.20 | .059 (.001) edge; .178 | both fall (value mean −.46 → 0) | carried |
| G2_partial | ≤ −[sealed] | −[sealed] ([sealed]), edge | sign unknown | watch |
| AT3, AT4 | as registered | 4/4 | unchanged | carried |
| AT5_d; AT2_r | −[sealed] to [sealed]; ≤ [sealed] | [sealed] ([sealed]) edge; [sealed] 1/4 | unchanged | carried; watch |
| B1_test | [sealed]–[sealed] | [sealed] ([sealed]), 0/4 | within ±[sealed] (belonging untouched) | reported |
| W1; PS1, PS2 | signs; in doubt | fail; excluded | unchanged; small fall with mean effort | reported; excluded (PS4 carried) |
| H1_bottom | .05–.20 | .202 (.006), edge | unchanged | watch |

## Adoption and no-harm (seeds 0–4 paired with the batched base)
- **Adopt** only if calibration succeeds, V1 and V2 pass, V6 passes, and nothing is harmed. No "structure" route.
- **Carried:** AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, G3_pap, G4_wa/G4_map, IL3, KP-c, KP-g, LA, LF, N1, N2, NW-h,
  P1, P3, P11, P13, PS4, S1, SL1, TF, TG, TK. **Harm:** a carried pattern passing on ≤ 2 of 5 seeds, or an
  edge-sitting statistic (P2_achievement, G2_share, G2_partial, G4_wa, AT5_d, H1_bottom) shifted more than two base
  SDs toward its edge. P2 fails in base through its self-concept half; P2_achievement is treated as edge-sitting as
  in v8a r2 unless the review rules otherwise before any run.
- **Level panel** (value's mean rises ≈ .46, so mean effort ≈ +.23 and rate ≈ +15%): post mean, P13, C4S, KP-b/c,
  T1, LB_ratio_k reported with paired shifts. **Excluded** as before: M1, M2, M3, EE2, SP1, LD, LE, P6, P9, C4m;
  KPa_diff, T1_pass_share, M4_downhill, M4_reciprocity, PS1, PS2.
- Verdict string: `v8e: w_B .. φ .. | V1 .. V2 .. V6 .. (k/4) | P2_ach Δ .. SD | harmed: .. | ADOPT / NOT ADOPT`.

## What would falsify it
v8e claims that value copies attainment because it has no other sources, and that K25's coupling follows from a
stable-but-drifting interest, perceived support and a small attainment term. It is falsified if:
1. the calibration's first failure rule fires at full size (attainment reaches value by another route);
2. V1 or V2 fails on seeds 1–4, or r(beta, pre) moves by more than .05 (v8e must not touch self-concept);
3. G3_value does not move toward zero on all four seeds;
[sealed] a statistic predicted unchanged (G1R, G4_skip, B1_test) moves more than two base SDs: value would then have a
   reach into goals or belonging that the trace did not find.
If V1–V2 pass and P2_achievement is harmed, the model's maths–verbal separation rests on value copying each
domain's attainment (the I/E loop through beta, value, effort): a constraint for system diagnosis, queued with
P2's own sources (domain-specific interest from F3, APT_S), not a reason to keep the coupling.

## Sources not used, and why
- **Identity (attainment value):** no sized identity → value path at 7–11 (I2 5.7 is identity → intention in
  undergraduates; Arens 2019 abstract only). The model's `ident` carries ID_REC·z, an attainment feed. Reported:
  r(ident, value). A later registration once Arens 2019's coefficients are read.
- **Utility and cost:** no hook (no futures or careers; effort cost is not a value component).
- **Out-of-class (K23):** no hook: `x` is never updated outside tasks, summer has no activity, no organised
  activities. K23 stage 2–3 builds it; OC6 (+.1 SD per exposure, 2–3× for low exposure) would then enter I.
  Until then I's innovations stand in for unmodelled out-of-school sources (disclosed).
- **K26 5.5–5.9:** hope r .19 with achievement (secondary; a correlation, not a path into value); awe and nature
  connection have no number on task value; mindfulness ≈ 0 at one year. Nothing enters.
- **K27:** value is boredom's antecedent (−.38 to −.70); the reverse path waits for 4i, which will read this value.
- **Enthusiasm:** K22 stage 2, tied to K19 exhaustion (v8b). **Goals:** 4b, which can reuse u's per-learner
  perception machinery with its own ICC (.05–.11, Lam 2015).

## Reported, not counted; caveats
- **Reported:** V3 age rise r(v, post) − r(v, pre) (null passes); V4 order r(β) > r(effort) ≥ r(value) (predicted
  .65–.70 > .33–.42 > .19–.25: "effort ≈ value" fails, trace candidates 4–5); V5 r(effort, pre) vs .25–.35
  (predicted fail at .33–.42); within-class V1; ach → value; stability; K22: r(P, value) vs TM1 .40–.52 (upper
  bound; predicted .13–.17), r(P, pre) vs .15–.28 (predicted .05–.10), ICC(value) vs .08–.09 (predicted .04–.05).
- **Not blind:** the coupling trace (seed 0) showed P8b, P2, G1R and G4_skip under related arms; those are not
  counted. The trace's JSONs also hold G3_value; the author has not read it.
- N = 500 pre-checks on one seed; paths move by ≈ .045 between grid neighbours. Calibration and tests at full size.
- The calibration's lean loop omits the harnesses that draw on the main world's stream; tests use the harness
  (restatement checked by statistic code, not by draws).
- w_P's MASEM total includes the competence route; the model's competence route is w_B, fitted separately.
- The ICC(P) source number is unverified (above); φ_u = φ is a design choice without a source.
