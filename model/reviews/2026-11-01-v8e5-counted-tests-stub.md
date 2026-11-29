# v8e5: counted-test stub (committed alone, before any exploration; PROCESS §10)

v8e5 = v8e4 + optional practice volume from value, task quitting from value and expectancy, an exit hazard per setting
(school, college, apprenticeship, online; K32, K37). Bands by K37's rule (K35's plus (e) design match). No v8e5 code,
exploration script or result exists at this commit.

Readouts as v8e4: value v̂ = readout(`v8["value_y2"]`, α .80), self-concept Ŝ = readout(`v8["beta_y2"]`, α .85), harness
stream seed + 7791, start of year 2; pre = year-2 maths pre-test; z = cohort-standardised. Computed in a new
`patterns.v8e5_stats()` for every run (base, v8e4 null, candidate, zero arms). Seeds: counted 23–27, full size; re-test only
28–31, one pooled test over 23–31 under §10. Read, never judge harm: 0–22 (14–18 run in v8e4; 19–22 reserved then, treated
as spent). Calibration pool {0, 1, 2, 3, 4, 9}. Null first (as v8e4): a test the base null passes counts only if the paired
candidate − null shift is in the predicted direction on ≥ 4 of 5.

## Counted tests

1. **EV1** `V8E5_EV1_sc_value_r`: zero-order r(Ŝ, v̂) over learners. Source K37 EV1 (Jiang 2020 .46, Grade 9, N 14,040;
   Esposito 2026 .60, .62, Grades 7–8). Band **.41–.67** (rule b: [.46 − .05, .62 + .05]). Pass: pooled mean over 23–27 in
   band and ≥ 4 of 5 seeds in band. Design match: setting (K–12 maths) and outcome (r of self-concept with intrinsic value
   readouts, α ≈ .8) match; **counted**. Disclosed: model ages 9.5–10.5 vs 13–15 (coupling rises with age, Denissen 2007, so
   the lower edge is the risk); the single value is read as intrinsic; EV1 tests w_B plus the other sources' links to β.
2. **CC2** `V8E5_CC2_value_choice_sign`: b_V in learner-level logit P(opts in) ~ z(v̂) + z(Ŝ) + z(pre); opts in = any
   optional maths attempt (`w.opt_wk` > 0) in ≥ 50% of year-2 weeks (threshold fixed now; a seed whose opt-in share is
   outside .05–.95 counts as wrong sign). Source K37 CC2 (Esposito 2026 OR 2.43 given achievement and IQ; sign replicated by
   K35 CH1, Wang 2015). Sign only (rule d): **OR_V > 1** on ≥ 4 of 5 seeds. Design match: K–12 setting matches; outcome is
   an elective maths choice given achievement, not an upper-secondary track, and the sources' extra controls (IQ, working
   memory, anxiety) are absent; counted as a sign only, mismatch disclosed. The learner-week form (v8e4's CH) is reported.
3. **CC3** `V8E5_CC3_sc_choice_sign`: b_S in the same model. Source K37 CC3 (Esposito OR 5.52; sign with Watt 2012). Sign
   only: **OR_S > 1** on ≥ 4 of 5. Same design judgement as CC2. **Condition:** K37 reads Watt 2012 at ABS ("confirm p");
   CC3 counts only if p < .05 for expectancy → choice is confirmed before the run (Jiang 2020's SEM β .06, p < .05, FULL, is
   the alternative replication the coordinator may accept); otherwise report-only.
t = 3 (2 if CC3 drops). Exploration scripts must not compute r(Ŝ, v̂), the opt-in logit or any belief-by-choice split.

## Report-only (and why)

- VP1 (Simpkins 2012 sign ABS only), VP2 (single), VP3 (gap); if VP1/VP2 calibrate the volume weight, CC2 is partly built in.
- CC1 (single sample), CC4 and K35 CH2 (sources disagree on which belief leads; out from now on, PREREGISTRATION "CH2 into
  doubt after K37"), K35 CH1 (distal outcome), CH3 (Δ value unsized).
- K35 PE1, PE2, PE3 (first-year university, absorbing exit; model is a repeated daily quit at age ~10), PQ1 (one MOOC;
  online hazard shape, calibration only), PQ2 (scale unknown), PQ3 (gap), EX1–EX2 (sign not replicated at p < .05),
  EX3–EX4 (outcome is dropout considerations; rule e). No setting other than school has a sized, design-matched exit row:
  per-setting hazards are calibrated to K32 rates and reported.
- EV2 (single; must be > 0), EV3 (single; must be < EV1), EV4 (unsized); K35 PF1–PF3, RG, EF as in v8e4 (PF2 a guard).

## Natural zeros (near-null rule, named now)

Zero arms on all of 23–27 for any of these fitted at or within one grid step of 0:
- value → optional practice volume weight: EVT and K37 1 give only a non-negative link (Rodríguez r .27; Simpkins sign).
- value → quit-hazard reduction and expectancy → quit-hazard reduction (parameterised as protective, ≥ 0): K35 PE1/PE2
  (OR < 1 for both), K37 2.1 and 4.1; no source has higher belief raising quitting.
- any E × V term on volume or quitting, if added (Nagengast 2013 synergy ≥ 0); carried from v8e4: e_S, a_V, w_B, w_Pc, w_Pu.
Not natural zeros (edge rule applies): per-setting base exit hazards (K32, PQ1 rates exclude 0), hazard shape, b_V.

## w_B's upper bound (stated before calibration)

Value's target is σ0(w_B z(β) + w_Pc z(Pc) + w_Pu c z(P − Pc) + w_i ε) with unit-variance terms, so w_B² is β's direct
share of value variance and r(β, value) = w_B + (non-negative links of Pc, P to β) ≥ w_B. K37 §5: highest observed
r(SC, intrinsic value) .62 (Esposito T2, ages 13–15) / √(.80 × .85) (model readout α) = .75 latent, share .56 (K37: ≤ ≈ .55).
So **w_B ≤ .75** (range 0–.75, step .05); generous at age 10, as coupling rises with age. Replaces v8e2's judgement-set .30:
a correction prompted by v8e4's edge failure, resting on K37, from v8e5 on; v8e4's NOT ADOPTABLE stands as recorded.

## Amendment 1 (2026-11-01, PISA 2022 / HSLS:09 rows; committed alone, before any v8e5 choice calibration or test run)

Source: `out/PISA-HSLS-TARGETS.md`. Nothing from v8e5's choice weights has been explored at this commit (only
the w_B / φ_I calibration rows of `v8e5_explore.py`, which compute no choice statistic).

The model has one choice channel (optional practice). Volume and opt-in both follow its logit, so a row calibrating
o_V / o_S fixes the other's sign. Rows split accordingly:

**Calibration (fits o_V, o_S; not counted):**
- VP3 `V8E5_VP3_value_volume_b`: standardised OLS β of z(v̂) on z(log(1 + year-2 optional maths attempts)) with z(pre),
  one belief. PISA 2022 median .063, band .021–.113 → o_V. Closest design (homework time given achievement, K–12).
- VP3b `V8E5_VP3b_sc_volume_b`: the same with z(Ŝ). PISA MATHEFF median .064, band .039–.088 → o_S. Disclosed: the
  source is self-efficacy, the model's belief is self-concept (PISA's self-concept item splits in sign by country).
Two targets, two weights (o_V, o_S both natural zeros; zero arms if either fits within a step of 0).

**Counted (amended):**
1. **EV1** band re-derived by rule (b) over the four sources now sized (Jiang .46, Esposito .60/.62, HSLS scales .546,
   PISA single items .681): **.41–.73** (was .41–.67). Pass rule unchanged.
t = 1. CC2 and CC3 move to report-only: their signs are fixed by the o_V / o_S calibration. Reported beside them, the
HSLS sizes (one belief + grade-9 theta: interest OR 1.27, self-efficacy 1.27, bands 1.15–1.40), as a magnitude check of
the model's choice ↔ volume mapping, not a test.

**Report-only (added):** EX1/EX2 (HSLS dropout ORs; q_V, q_S stay held from K35 PE1/PE2, .17 each; the model's daily
quit is not an exit), VP1 (PISA .056 vs K37 .18–.38: sources disagree), EV2, EV3 (no utility readout in the model).

Exploration may compute VP3 and VP3b (calibration). It must not compute EV1, the opt-in logit (CC2/CC3) or any
belief-by-choice split other than VP3/VP3b.

## Amendment 2 (2026-11-01, K38; committed alone, before any run of the re-specified choice channel)

K38 (6122207): conscientiousness → homework time r .13 (band .05–.21, Grades 5–8); C with interest .26–.50, with
self-efficacy .28–.42; within schools, student-level homework time ≈ 0 with achievement (K23: Cooper 2006 grades K–6
random r .05 [−.03, .13]; Dettmers 2009 PISA: no clear student-level relation). The old optional rate
max(0, .6π + .3) · exp(logit) made volume almost wholly π (r ≈ .86 in the wind tunnel; 31% of learners at rate 0
whatever their value). Under V8E5 the rate becomes R0 · exp(c_π π − c_π²/2 + logit), R0 = E[max(0, .6π + .3)] = .4187
(π ~ N(0, 1)), so the mean rate is kept.

**Calibration (added):** c_π (range 0–1.0, step .05; natural zero: no source has conscientiousness lowering homework
time) on `V8E5_r_volume_pi` = r(π, log(1 + year-2 optional maths attempts)) .05–.21 (K38, design: homework time, Grades
5–8, observed C; the model's π is latent: disclosed). With VP3, VP3b: three weights, three targets.

**Counted (added):**
2. **HT1** `V8E5_HT1_volume_post_r`: r(log(1 + year-2 optional maths attempts), year-2 post-test), zero-order, over
   learners. Source: Cooper 2006 grades K–6, random-effects r .05 [−.03, .13] (K23 1.1, FULL); rule (a): **−.07 to .17**;
   direction (near zero, not positive at older grades' .20) supported by Dettmers 2009 (student level, PISA) and K38.
   Pass: pooled mean in band and ≥ 4 of 5 seeds in band. Design match: K–6 and maths match (model ages 9.5–10.5);
   outcome is homework time (assigned + optional) vs the model's optional attempts only: disclosed; counted.
   Nothing fits it: c_π fits r(π, volume), o_V / o_S fit VP3 / VP3b given pre. Under the old form the wind tunnel gave
   .31–.37 (r with pre; seen before this amendment, so the old form could not have been credited with it).
t = 2 (EV1, HT1). Exploration must not compute r(volume, post) or r(volume, pre) from here on.

## Amendment 3 (2026-11-01; committed alone, before any test-seed run; HT1 never computed)

The re-specified choice channel (amendment 2) cannot meet its calibration rows at interior weights. Wind tunnel (N 500,
seeds 0–2, 27 points c_π × o_V × o_S ∈ {.1, .2, .3} × {.1, .25, .4} × {.1, .25, .4}; `reviews/v8e5-calc/*CPI*`): any
belief weight ≥ .1 gives VP3 .14–.50 (target .021–.113) and c_π .1 gives r(π, volume) .21–.41 (target .05–.21); the
fit would put all three weights within one step (.05) of 0. Diagnosis: a year of optional attempts is close to a
deterministic function of the learner's rate; the model has no per-learner time availability (competing obligations,
home and family, K23 §1.6 SES gradient, S0), so whatever enters the rate dominates volume. That is a missing mechanism,
not a calibration problem, and it is not built in v8e5.

**v8e5 is narrowed:** the choice channel keeps v8e4's form and constants (V8E5_CPI −1: max(0, .6π + .3); o_V = V8E2_OPT .12
held; o_S = 0 held, as v8e4). v8e5 = VALUE_UNITS + quitting from both beliefs (q_V = q_S = .17 held, K35) + w_B within
its sourced bound (.40, with φ_I .86; pooled calibration on {0, 1, 2, 3, 4, 9}, full size, every row in band).
**Counted: EV1 only (t = 1).** HT1, VP3, VP3b, r(π, volume) and CC2/CC3 become report-only (the channel they describe is
v8e4's, with the conscientiousness over-coupling K38 documents). The choice channel's rebuild (per-learner time
availability, π's weight, π as a source of value, K38) is v8e6, with a fourth sized target for the person-level share
of homework-time variance (e.g. HSLS homework hours at two waves) found before it is designed.

## Amendment 4 (2026-11-01, pre-run review B1; committed alone, before any test-seed run)

EV1 becomes **report-only; t = 0**. The review (reviews/2026-11-01-v8e5-review.md, B1) showed its outcome is predictable
from spent outputs (latent r(value, β) .353 at w_B .30 and .149 at w_B 0 on 14–18 → ≈ .42 at w_B .40, ≈ .35 after the
readout factor .825; the band's floor .41 needs w_B ≈ .5) and that its sources are aged 13–15 against the model's ~10,
where K37 reports weaker coupling, so a miss would not speak to the mechanism. **Recorded predictions (before any run):**
v8e5 EV1 ≈ .35 (.30–.40); v8e4 null ≈ .29; base ≈ .78. Both bands are reported (.41–.67 scales only; .41–.73 incl.
PISA's single items). An age-matched size (ages 9–12) is queued; EV1 can count in a later version once it exists.
v8e5's verdict is calibration and no-harm only.
