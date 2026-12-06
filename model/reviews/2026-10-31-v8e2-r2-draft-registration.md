# v8e2 r2: expectancy and value rewired by theory, with a drifting self-concept (draft, before any v8e2 run)

r1: `reviews/2026-10-31-v8e2-draft-registration.md` (kept). Review: `reviews/2026-10-31-v8e2-review.md` (PASS WITH CHANGES;
seven items, each answered under **[Rn]**). Binding brief: `reviews/2026-10-31-v8e2-closure-ruling.md`. Inputs as r1.
Process note on r1 (review §2): its claim that the Tests section preceded exploration cannot be verified from history (one
commit). r2 has no counted tests, so nothing rests on it; future registrations commit Tests alone first.

## Problem (as r1)
- Value copies attainment (world.py 1648): r(value, pre) .79, r(effort, pre) .65 against K25's .10–.32 and .25–.35. v8e
  decoupled value but sat at a range edge (φ_I; stability floor ≈ .38) and lost C4, LA, EE1 (V8E-TRACE §2).
- Beta is a 10-week mean of class-z accuracy: r(β, pre) .75 latent / .69 observed (K25 .35–.45); BFLPE ratio ≈ −.93
  (−.25 to −.70); base CLPM reversed (BETA-TRACE). Value does expectancy's work and none of its own (V8E-TRACE §3).

## Why this is one change (ruling §1, as r1)
The trait half needs decoupled value (BETA-TRACE caution a); the rewiring needs a less coupled beta (V8E-TRACE §4.5). One
switch `V8E2` (default 0); sub-switches `V8E2_SC`, `V8E2_VAL`, `V8E2_EVT` exist for diagnostic arms only.
(a) value no longer relaxes toward beta. (b) effort, the floor and the rapid guess read β and value as separate terms;
RATE_V's value term is gone; test effort reads value only (below). (c) all SC constants re-fitted. (d) §Closure failures.

## Change [R1: weights per actual SD; mixes recomputed against the sources as correlations]
Notation: x̂_d = x_d / SD_t(x_d), the cohort SD at that moment, for x = β, value. Every weight below is per actual SD.
1. **Self-concept** (weekly_beliefs, SC_V7W's own code path and stream seed + 7720, called, not restated):
   zs = λ z_class + (1 − λ) z_cohort; R_d = √φ g + √ψ b_group(d) + √(1 − φ − ψ) u_d, AR(1) at exp(−1/τ) a week;
   β_d += ρ_S [S (zs_d + σ R_d) − β_d] − S A ρ_S (zs_far − zs_d) + S C ρ_S (zs_near − zs_d); ρ_S .10, AB_BETA kept.
2. **Value** (value_update only): value += RHO_VALUE (V* − value),
   V* = SIG0 [w_B z(β) + w_Pc z(P̄_class) + w_Pu c(φ_u) z(P − P̄_class) + w_I c(φ_I) I], w_I² = 1 − w_B² − w_Pc² − w_Pu².
   Support's share is split: the class part (permanent warmth, the source of v8e's stability floor) is fitted to C2 (.46,
   Lazarides 2019 Table 5), the within-class part to within r(P, value) .18–.29. EXT_VAL's value hit is off (no source).
3. **EVT rewiring** (effort, attempt, test_score, rate, school_day, quit_chance only):
   - practice τ = a_S β̂_d + a_V v̂_d + [base terms without .5·value], a_V = a_S / 4 per SD (judgement inside K25 5.1–5.2:
     value → ach ≈ 0–.05 against SC → ach .08–.16; unsourced, counted in f). Here expectancy acts on performance directly:
     practice accuracy and gain read τ (ZETA τ, sigmoid(1.5 + τ)).
   - Low-value disengagement: the v0 floor τ_V < −1.8, τ_V = [base terms without .5·value] + .29 v̂_d (.29 = base's .5 per
     value unit × SIG0, its day-0 SD). Low-expectancy disengagement: v7h's rapid guess sigmoid(RG0 + RG_K (.4 − e)),
     logit e = logit judged(p0) + k_β β̂_d.
   - **Test effort reads value only:** τ_test = b_V v̂_d + .4π + incentive + noise, b_V solved so r(test effort, v̂) = .79
     (Penk & Richter 2017, Table 3). Penk finds expectancy acts on test performance directly and not through effort
     (indirect β .03; r(importance, success) .00), so b_S = 0. Check, not fit: r(test effort, β̂) then comes out .205 at full
     size against Penk's .21 (value's and π's correlation with β carry it). No causal direct β term in test scores: Penk's
     direct path is one wave of a test-specific expectancy given a prior grade, and β already carries attainment; a causal
     term would re-import β into test scores, against ruling (a). Reported: β(SC readout → post | pre, test effort) vs .14.
   - rate = exp(RATE_B b + engage + drift) (RATE_V's value term removed).
   - Value into choice and persistence: optional rate × exp(.12 v̂_d); skip logit − .15 v̂_d; quit logit − .15 v̂_d (each the
     mastery-goal link already there; judgement by analogy, counted in f). GAME_VALUE kept (sourced). Attribution keeps σ(β).

## Closure failures (ruling §1d; algebra and stored outputs only) [R2]
- **DC3 near (.154, at its edge): net direction unsigned.** Down: `rate()` loses RATE_V × mean value, the all-domain gain
  through which v7w3's general/broad residual lifted near-domain tests with its own (a spurious positive near path). Up:
  (i) the same residual now reaches the near domain's test through a_S β̂_near in that domain's practice effort, the
  per-domain form of the same spurious path, sized by a_S's calibration (RE2); (ii) test effort carries w_B z(β) through
  value (small: w_B ≈ .1; b_S = 0 removes r1's direct .257 β term). Neither touches the test intercorrelations (.80–.87 against
  .42–.57) that v7w4 put most of the bias on. **Expected: the edge persists**; C ∈ [−.12, .12] may fit negative; C at an
  edge or the pooled mean > .150 → not adoptable.
- **LA:** LA_diff = (MC − CR) / pooled SD; it rises as the pooled SD falls (V8E-TRACE). Practice effort's a_S β̂ restores
  part of the attainment-linked fan (up the SD); test effort's spread is larger than v8e's (b_V .65 per SD against .29) but
  barely attainment-linked (r(value, pre) ≈ .27), which raises the pooled SD by noise. Direction vs base: unsigned; expected
  .85–1.00 around the .90 edge. Not chased (V8E-TRACE §4.6).

## Sources [R5] (read before exploring; numbers checked against the text where marked FULL)
- Penk & Richter 2017, *Educ Assess Eval Account* 29(1), 55–79 (FULL): German ninth-graders, N 44,584 before exclusions,
  low-stakes maths test. Table 3 gives **bivariate factor correlations of intercepts**, not weights: effort with importance
  .79, with probability of success .21; importance with success .00. Importance acts on performance only through effort
  (β .13); success acts directly (indirect via effort β .03); self-concept explains "almost a quarter" of initial success.
- Lindner, Lüdtke & Nagy 2019, *Front Psychol* 10, 1533 (FULL via fetch summary): grades 5–6, M age 10.7, N 401; enjoyment
  and rapid-guessing classes: **omnibus significant; class weights −.20 to −1.39** per scale point (Tables 1, 3; the late-onset
  class and one class in Table 3 n.s.). RGB is response-time guessing in a test, not practice.
- Meece, Wigfield & Eccles 1990, *JEP* 82(1), 60–70 (ABS; quoted sentence from the abstract): expectancies predicted later
  grades, value predicted enrolment intentions. Durik, Vida & Eccles 2006 (ABS); Simpkins, Davis-Kean & Eccles 2006 (ABS);
  Musu-Gillette et al. 2015 (ABS); Guo et al. 2015 (ABS, E × V on course choice); Nagengast et al. 2011 (ABS, E × V on
  voluntary science activities). Trautwein et al. 2012 (ABS) **measures achievement only**: it supports nothing about
  quitting. Quitting by value rests on theory alone (Eccles & Wigfield 2024, F3 3.2). No source gives a size for any EV
  statistic at ages 9–11 (design match 5.4: course choice over years at 12–18; test importance at 15).

## EV statistics: reclassified as construction checks, not counted [R3]
Their signs are written into the code (.12, .15, .29, k_β) and no source bounds their size, so two-sided bands would be
invented. They are **reported checks of the wiring** (a sign wrong, or |β| > .40, flags a coding error and stops the run
until fixed). Computed only by `patterns.v8e2_stats()` in the registered runs; readouts value α .80, SC α .85 (stream seed +
7790); pre = start-y2 maths test; year-2 maths behaviour; β = standardised OLS coefficient.
| # | Statistic | Direction (basis) | Null (base) predicted | v8e2 predicted |
|---|---|---|---|---|
| EVC1 | β(value → log(1 + optional attempts) | pre, SC) | + (Durik; Simpkins; Nagengast) | −.02 to +.03 | +.04 to +.12 |
| EVC2 | (β_V − β_S) on EVC1's outcome (choice half only) | + (Meece 1990) | −.05 to +.03 | +.04 to +.15 |
| EVC3 | β(value → quit-day share | pre, SC) | − (theory: F3 3.2) | −.02 to +.02 | −.04 to −.12 |
| EVC4 | β(value → floor + rapid share | pre, SC) | − (Lindner; Penk; K27 1.1) | −.10 to .00 | −.10 to −.25 |
| EVC5 | β(SC → rapid share | pre, value) | − (theory: K9 4.1, K27 1.1) | −.02 to +.02 | −.04 to −.12 |
- Reported for each: the base null on seeds 1–4 and the **paired candidate − null shift** (sign on ≥ 3 of 4). Not reported
  as checks: E × V on choice (≈ 0 by construction; Guo, Nagengast find it positive: a known bias); the post-test half of
  r1's EV2 (spent: it is RE2 and V8E_value_to_ach, and exploration computed its latent form, −.06 to −.18).
- **Consequence, stated:** v8e2 has no counted test. Adoption rests on the calibration record, DC3 near, the falsifiers and
  no-harm. A drop rule and an all-dropped rule are moot. Counted EVT tests need sized sources: a strand (full texts of
  Nagengast 2011, Durik 2006, Simpkins 2006, Guo 2015; value → voluntary practice at 9–12) is queued, for a later registration.

## Calibration (seed 0, full size; ranges, steps and bounds registered now) [R4]
"At an edge" = within one grid step of a bound. Bounds bracket each target and exclude degenerate regimes.
| Constant | Range, step | Bound basis | Target (one band per statistic; spent, calibration only) |
|---|---|---|---|
| λ | .20–.80, .05 | 0: no class frame (BF ≈ 0); 1: base's BF ≈ −1 | BF2 −.25 to −.70; BF1 −.10 to −.35 (K14 3.2) |
| σ | .50–3.00, .25 | 0: no trait; > 3: SD(β) unbounded at any S | r(SC, pre) .35–.45, cohort and within (K25 2.1–2.3) |
| τ (weeks) | 12–72, 4 | < 12: RE4 below band (BETA-TRACE 1c); > 72 (two school years): permanent in the run, the τ → ∞ regime | RE1 .08–.20; RE4 coef .35–.65, r .55–.80 (latent) |
| S | .30–1.20, .03 | SD(β) brackets base's | SD(β) at start y2 within ±10% of base's |
| A; C | .05–.60, .05; −.12–+.12, .02 | A ≤ 0 removes contrast; base's attractor A = 1.5 | DC2 far, DC3 far; DC1, **DC3 near ≤ .150** (binding) |
| φ; ψ | .05–.60, .05; 0–.50, .05 | φ + ψ ≤ 1 | P2-SC and DV1 (φ; ruling §3); DC4 (ψ) |
| w_B | 0–.30, .02 | ach → value brackets .09–.14 | ach → value .09–.14 (K25 1.2, 5.1) |
| w_Pc | 0–.22, .01 | Bureau 2022 ρ .48 (upper bound, K22 1.1) × √ICC(P) .21 | C2 .46 (band .16–.76) |
| w_Pu | .10–.55, .03 | within r .05 to .30 (v8e step 1 slope) | within r(P, value) .18–.29 at α .90/.70 |
| φ_I | .707–.976, .01 | lower: half-life ≥ 2 weeks; **upper: .42^(1/36), I's own yearly AR ≤ the stability band's top** | value stability .31–.42 (K25 1.2) |
| a_S | .10–1.00, .05 | RE2 brackets .03–.13 | **K14 RE2 .03–.13** (test₂ ~ test₁ + SC₁ readout; named, replaces K25's .08–.16) |
| k_β | 0–2.0, .1 | 0: no expectancy route | r(β̂, logit e) over y2 attempts .40–.55 (Penk: R² ≈ .22) |
| b_V | closed form | — | r(test effort, v̂) .79 ± .03 (Penk Table 3) |
Order SC → value → effort, then one joint confirmation run. **Degrees of freedom:** f = 20 (8 SC; 4 value; a_S, k_β, b_V;
five unsourced EVT weights: a_V/a_S, .12, .15, .15 and the floor's .29). t = 24 (16 SC rows, 5 value incl. C2 and SD(value),
RE2, k_β's r, b_V's r). t − f = 4 ≥ 0 counted tests; every calibration row's year-2 shadow, RE3 and the K25 order are implied.
**Failure rule [R6]:** a target unreached, a constant at an edge, SD(value) outside .50–.70, or DC3 near > .150 on seed 0
→ "NOT ADOPTABLE (calibration)"; **seeds 1–4 still run as information**, as under v8e's range-edge ruling (the EV checks,
the falsifiers and the no-harm table are informative about the wiring whatever the calibration does).

## Pre-checks on seed 0 (`v8e2_explore.py`, `reviews/v8e2-calc/`; nothing counted or registered computed)
Monkeypatch only (functions re-defined from their own source by asserted one-time substitutions; asserts on output keys and
on never reading skip, quit, rapid, optional, gaming or log state). C2 and within r(P, value) are now computed (spent,
calibration). r1's N = 500 rows used β/SIG0 (the scale error); r2 rows use per-SD weights, full size (N 1,500).
| N 1,500 (λ .5, σ 2, τ 52, S .57, A .3, C 0, φ .3, ψ .2, w_B .13, w_Pu .39, a_S .4, b_V .65, b_S 0) | w_Pc .08, φ_I .90 | w_Pc .12, φ_I .90 | w_Pc .12, φ_I .93 |
|---|---|---|---|
| C2 (.46) / stability (.31–.42) | .32 / .36 | .42 / .37 | .46 / .43 |
| within r(P, value) / ach → value / **value → ach** | .25 / .10 / **−.09** | .25 / .12 / **−.09** | .24 / .08 / **−.07** |
| r(SC, pre) / BF2 / RE1 / RE4 coef, r / RE2 obs | .40 / −.54 / .07 / .60, .66 / .08 | .39 / −.52 / .06 / .60, .66 / .06 | .40 / −.50 / .08 / .61, .67 / .07 |
| r(test effort, v̂ / β̂) / SD β / r(value, pre) obs / r(effort, pre) | .81 / .21 / 1.32 / .27 / .51 | .81 / .20 / 1.31 / .27 / .48 | .81 / .21 / 1.31 / .29 / .51 |
- **φ_I interior [R4]:** C2 .46 and stability .37 meet near w_Pc ≈ .13, φ_I ≈ .90–.91 (C2 rises with φ_I as well as w_Pc),
  six to seven steps below the principled upper bound .976 and nineteen above the lower. The reviewer's saturation concern holds in
  part (C2 .32 → .42 for w_Pc .08 → .12) but the solution is interior. RE1 sits at its band's lower edge (.06–.08): σ, τ, λ
  are re-fitted in the registered grid; at N 500, r1 rows had RE1 .11–.19.
- **Disclosed [R6]: value → ach is negative on every setting explored** (r1, N 500: −.01 to −.06; r2, N 1,500: −.07 to
  −.09; K25 5.1: ≈ 0 to ≤ .05). Likely measurement: test effort reads value (b_V .65) and value keeps only .37 a year, so
  the pre-test overstates high-value learners relative to the post-test (a CLPM artefact of the Sorjonen kind). Reported;
  it is not a calibration target and no constant is moved to fix it.
- **Known failures, reported:** r(effort, pre) .48–.51 (K25 .25–.35; .39 with a_S = 0 in r1): effort's other attainment
  terms (COUPLING-TRACE candidate 5) keep it high, so K25's order fails on effort. r1's a_S = 0 row kept .053 of .081 on the
  latent SC → ach path (a non-causal CLPM share).

## Carried patterns, step 0b review, adoption [R7, R6]
- **Step 0b (before the base re-run):** an independent, blind target/harness review of C4, LA and EE1 only (measurement
  lens; commissioned separately; it sees no v8e2 output). Grounds: target validity only (estimator, denominator,
  population, format, whether guesses sit in the source's errors), never mechanism validity. Outcome per pattern: stands,
  harness corrected, or target in doubt, each by the correction rule (strand, prompted by v8e's failure, v8e's verdict
  left as recorded, prospective). **Its outcome is appended here before any run.** Then strands → `targets.py`/
  `patterns.py` → `checks.py` → harness frozen.
- **Carried list** from the base re-run (seeds 0–4) with the frozen harness, base passing ≥ 3 of 5; harm ≤ 2 of 5, or for
  edge-sitting patterns a paired shift toward the edge > 2 base SDs. **The verdict is reported under both the registered
  (post-0b) list and the pre-review list** (v8e's: AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, IL3, KP-c, KP-g, LA, LF, N1, N2,
  NW-h, P1, P3, P11, P13, PS4, S1, SL1, TF, TG, TK); it decides under the registered one. C4's base pass rested on guessing
  (25.6% of bottom-third errors were floor guesses); a C4 pass under v8e2 is reported with its error mix, and the
  asymmetry (a pass not read as knowledge, a loss vetoing) is put to step 0b.
- **Adopt iff** the calibration record holds, DC3 near's pooled mean over seeds 1–4 ≤ .150, no falsifier fires, and no
  carried pattern is harmed. Failing patterns never veto (P2, G1R, G4, P8, B1, W1, H1 reported). P8b is not computed in
  exploration; from V8E-TRACE (effprac: .238 at r .79) expect ≈ .08–.15. **Expected: not adopted** on LA/EE1 harm unless
  step 0b corrects them.

## Falsifiers (v8e's falsifier 3 retired: v8e2 lowers r(β, pre) on purpose)
1. At full size, ach → value > .14 with w_B = 0 (kept from v8e).
2. **Replacement for 3:** in the a_S = 0 arm (seeds 1–4), RE2 is not below the full model's on ≥ 3 of 4 paired seeds (the
   route into learning is not through beta). The r1 band .05–.20 is dropped (implied by a_S's calibration); K14 RE5's
   form (fall ≥ 50%, interval to 0) is reported.
[sealed] G1R, G4_skip or B1_test move more than two base SDs (kept).
4. An EVC check has the wrong sign on ≥ 3 of 4 seeds after its wiring is verified (value is then not acting as EVT's
   choice term, or the expectancy route is not separable).

## Scope (ruling §3, as r1)
School-age bands only (sources 9–18; Penk 15; Lindner 10–11; K25/K14 7–16). λ, τ, σ and the choice links are setting
parameters with K–12 values. Higher education: direction only (Musu-Gillette; Talsma 2018), sizes **no evidence**; TVET and
workforce **no evidence**; no K–12 default is used. V8E2 with adolescence raises.

## Implementation plan
- `world.py`: `V8E2` and sub-switches; state only when on; streams seed + 7720 (SC residual), 7760/7761 (value), 7790
  (harness readouts). Each equation in the function that owns it: `weekly_beliefs`, `value_update`, `effort` (τ and τ_V),
  `attempt`, `test_score`, `rate`, `school_day`, `quit_chance`; x̂ in one helper.
- `patterns.py`: `v8e2_stats()` (EVC1–5, V8E2_* reported keys, the a_S = 0 arm); a floor-guess count beside `rapid_n`.
- `checks.py` class V8E2: switches off reproduce base bit for bit (SLOW: N 500 seed 0 against the stored base on every key
  but seconds, version and V8E2_*); value relaxes only in value_update; RATE_V absent when on; per-SD weights (x̂ has unit
  SD); no fitted constant at an edge (lemma over the registered table); c(f) within 2%; ICC(P) .21 at day 0; streams
  untouched through the first weekly update; V8E2 + adolescence raises; `v8e2_explore.py --impl` matches the implementation.

## Run order (one pooled test; never pooled with v7w3/v7w4 runs)
0. Review of r2 → implement → checks → calibration on seed 0 at full size, recorded here.
0b. C4/LA/EE1 target/harness review (above); outcome appended; harness frozen.
1. Base re-run seeds 0–4 (V8E2 = 0; old files `*-prev8e2`); carried lists both ways; EVC nulls.
2. v8e2 seeds 0–4 (also if calibration failed, as information); v8e arm and a_S = 0 arm on seeds 1–4.
3. Verdict `v8e2: <constants> | DC3n .. | EVC1..5 signs (k/4) | falsifiers .. | harmed (registered / pre-0b): .. | ADOPT /
   NOT ADOPTED / NOT ADOPTABLE (calibration)`, written here first.
4. **Re-test [R6]:** one final test pooled over v8e2's own seeds 1–8 (5–8 new), allowed only if it could change the
   verdict: calibration held, no falsifier fired, no carried pattern harmed, and the only miss is DC3 near with a pooled
   1–4 mean ≤ .160. Declared now; if it fails, this setting is closed.
