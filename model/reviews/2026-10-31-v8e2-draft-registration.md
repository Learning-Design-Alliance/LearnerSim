# v8e2: expectancy and value rewired by theory, with a drifting self-concept (draft, before any v8e2 run)

Binding brief: `reviews/2026-10-31-v8e2-closure-ruling.md` (the ruling). Inputs: `out/BETA-TRACE.md`, `out/V8E-TRACE.md`,
`out/COUPLING-TRACE.md`, PREREGISTRATION (v7w3, v7w4, v8e, range-edge ruling, v8e result and trace), QUEUE 4c-m4, K14, K25,
K22, F3, K9, K27. Counted tests and their sources were written here (§Tests) before `v8e2_explore.py` existed.

## Problem
- Value copies attainment through `value += RHO_VALUE (beta − value)` (world.py 1648): r(value, pre) .79, r(effort, pre)
  .65 against K25's .10–.32 and .25–.35. v8e decoupled value (r .27) but sat at a range edge (φ_I; stability floor ≈ .38)
  and lost C4, LA, EE1 (0/5), which rode on value's reach into effort, the guess floor and RATE_V (V8E-TRACE §2).
- Beta (self-concept) is a 10-week mean of class-z accuracy: r(β, pre) .75 latent / .69 observed against K25's .35–.45;
  BFLPE ratio ≈ −.93 against −.25 to −.70; base CLPM reversed (ach → SC −.09, SC → ach .21 via value; BETA-TRACE).
- The model has value doing expectancy's work (effort, guessing, learning rate) and nothing of value's own (choice,
  persistence); beta drives only attribution confidence (V8E-TRACE §3). EVT says the reverse (F3 3.2; Meece et al. 1990).

## Why this is one change of the model (ruling §1)
- The trait half needs decoupled value: on base the trait reaches attainment through value → effort/RATE_V (BETA-TRACE
  caution a: r(trait, test) .35, SC → ach .31). The rewiring needs a less coupled beta: routes reading beta at r .75
  re-import v8e's removed coupling (V8E-TRACE §4.5). Neither half is testable alone; they are one switch.
- (a) value no longer relaxes toward beta (V*, below). (b) effort, the guess floor and test τ read β and value as separate
  terms; RATE_V's value term is removed. (c) every SC constant is re-fitted (none from m01). (d) below, §Closure failures.

## Change (switch `V8E2`, default 0; sub-switches `V8E2_SC`, `V8E2_VAL`, `V8E2_EVT` for diagnostic arms only)
Notation: ṽ = value / SIG0 and β̃ = β / SIG0 (SIG0 = .583, day-0 SD), so every weight is per day-0 SD, as base's .5·value.
1. **Self-concept** (weekly_beliefs, per taught d; ρ_S = RHO_SELF .10 kept, AB_BETA kept):
   zs = λ z_class + (1 − λ) z_cohort; R_d = √φ g + √ψ b_group(d) + √(1 − φ − ψ) u_d, each AR(1) at exp(−1/τ) a week (SC_V7W's
   own code path and stream, seed + 7720, called, not restated); β_d += ρ_S [S (zs_d + σ R_d) − β_d] − S A ρ_S (zs_far − zs_d) + S C ρ_S (zs_near − zs_d).
   Fixed point S[(1 + A − C) zs_d − A zs_far + C zs_near + σ R_d]. Structure of SC_V7W (K14 proposals 2, 4; BETA-TRACE 1+2);
   all eight constants (λ, σ, τ, S, A, C, φ, ψ) fitted anew in this model.
2. **Value** (value_update, the one place value relaxes): value += RHO_VALUE (V* − value),
   V* = SIG0 [w_B z(β) + w_Pc c(1) z(P̄_class) + w_Pu c(φ_u) z(P − P̄_class) + w_I c(φ_I) I], w_I = √(1 − w_B² − w_Pc² − w_Pu²).
   I, P = tsup + u, φ_u .975, ICC(P) .21 and c(·) as v8e (streams seed + 7760/7761). **Support's share re-derived:** v8e's one
   w_P is split into a class part (fitted to C2's between-class β, Lazarides 2019 Table 5: .46) and a within-class part
   (fitted to within-class r(P, value) .18–.29, as v8e). Reason (algebra): the class part of P is permanent (warmth is fixed
   per class), so it carries value's yearly stability; v8e's C2 came out .70 against the source's .46, i.e. the class part
   was ≈ 1.5× too large, and that excess is the stability floor (≈ .38) that pushed φ_I to its edge. EXT_VAL's value hit
   is off under V8E2 (no source; v8e's transient version left ≈ 1/30 of it), which retires the EXT_RETAIN placeholder.
3. **EVT rewiring** (effort, attempt, test_score, rate, school_day, quit_chance; nothing else):
   - practice τ = a_S β̃_d + a_V ṽ_d + [base terms without .5·value]; a_V = a_S / 4 (judgement inside K25 5.1–5.2: value
     → ach ≈ 0–.05 against SC → ach .08–.16, ratio ≤ ≈ .3–.5; unsourced, counted in f).
   - **Two disengagement routes** (control-value theory, K9 4.1, K27 1.1; Wise & Kong 2005). Low value: the base floor
     τ_V < −1.8 with τ_V = [base terms without .5·value] + .5·SIG0·ṽ_d (the v0 floor, now reading decoupled value only;
     K27 1.1: value is boredom's strongest antecedent, −.4 to −.7). Low expectancy: v7h's rapid guess
     sigmoid(RG0 + RG_K (.4 − e)) with logit e = logit judged(p0) + k_β β̃_d (self-concept colours item expectancy; k_β
     fitted to Penk & Richter 2017: self-concept explains R² .22 of initial probability of success, i.e. r .47).
   - test τ = .5·SIG0 (.966 ṽ_d + .257 β̃_d) + .4π + incentive + noise: base's motivational spread, composed .79 : .21 as
     test-taking effort's r with importance and with probability of success (Penk & Richter 2017, Table 3; FULL). Floor
     unchanged (τ < −1.8).
   - rate = exp(RATE_B b + engage + drift): **RATE_V's value term removed** (v1, unsourced; K25 5.1).
   - **Value into choice and persistence** (EVT: value predicts choice; F3 3.2; Meece et al. 1990): optional rate ×
     exp(.12 ṽ_d); skip logit − .15 ṽ_d; quit logit − .15 ṽ_d. Each equals the mastery-goal link already there
     (GOAL_SCALE × .4, × SKIP_MAP, × Q_MAP; goals' SD ≈ ṽ's): judgement by analogy, not fitted, counted in f.
     GAME_VALUE kept (sourced, Baker 2004/2008). Attribution keeps sigmoid(β) (v7j).

## Closure failures (ruling §1d; algebra and stored outputs only, neither computed on the candidate)
- **DC3 near (.154, at its edge).** Acting equations: (i) `rate()` loses RATE_V × mean value, the all-domain gain the
  general/broad residual reached learning by in v7w3 (residual → value → rate lifts maths and science tests together:
  a spurious positive near path); (ii) the residual reaches its own domain's test only through a_S β̃ in effort, sized to
  SC → ach .08–.16 (v7w3's RE2 was .137–.153 through .5·value and RATE_V). Direction: near/matching falls. Size: small; v7w3's
  RATE_V = 0 exploration moved RE2 only .153 → .125, and v7w4 put most of the bias on test intercorrelations (.80–.87 against
  .42–.57), which v8e2 does not touch. **Expected: the edge persists unless C fits negative**; C's range [−.12, +.12] admits
  contrast between near pairs (K14 1.3: verbal–verbal still contrast). C at an edge → not adoptable.
- **LA harm.** V8E-TRACE located it: LA_diff rises when the pooled SD falls (practice-effort fan and test-τ spread; MC − CR
  unchanged). Acting equations: practice τ's a_S β̃ (r(β, pre) ≈ .4, half the shadow's .79) brings back part of the fan;
  test τ's .257 β̃ share keeps less attainment-linked spread than base's [sealed]·value. Direction vs base: up. Expected LA_diff
  ≈ .93–1.03 (between v7w3 .912, effprac+test .843 and v8e 1.08): **LA expected harmed**; not chased (V8E-TRACE §4.6).

## Sources for the counted tests (searched and read before exploring)
- Meece, Wigfield & Eccles 1990, *JEP* 82(1), 60–70, doi 10.1037/0022-0663.82.1.60 (ABS): grades 7–9, N 250; "performance
  expectancies predicted subsequent math grades, whereas their value perceptions predicted course enrollment intentions".
- Durik, Vida & Eccles 2006, *JEP* 98(2), 382–393, doi 10.1037/0022-0663.98.2.382 (ABS): grade 4 → 10/12; intrinsic value
  predicted leisure reading time and courses, beside ability beliefs and performance (ability beliefs predicted all three).
- Simpkins, Davis-Kean & Eccles 2006, *Dev Psych* 42(1), 70–83, doi 10.1037/0012-1649.42.1.70 (ABS): N 227; expectancies-
  values predicted high-school maths/science courses "above the predictive power of grades".
- Musu-Gillette, Wigfield, Harring & Eccles 2015, *ERE* 21(4), 343–370, doi 10.1080/13803611.2015.1057161 (ABS): grade 4 →
  college, N 421; high-interest and high-importance trajectories, with initial achievement controlled, chose maths majors.
- Guo, Parker, Marsh & Morin 2015, *Dev Psych* 51(8), 1163–1176, doi 10.1037/a0039440 (ABS): N 10,370 Australians aged 15;
  self-concept × intrinsic value interact in predicting advanced maths course choice, university entry and STEM field.
- Nagengast et al. 2011, *Psych Sci* 22(8), 1058–1066, doi 10.1177/0956797611415540 (ABS): PISA 2006, N 398,750; self-concept,
  enjoyment and E × V each predict engagement in (voluntary) science activities and career intentions.
- Trautwein et al. 2012, *JEP* 104(3), 763–777, doi 10.1037/a0027470 (ABS): N 2,508, end of secondary; with expectancy and
  value together, expectancy and E × V predict achievement; EVT's components "predict performance, persistence, and task choice".
- Penk & Richter 2017, *Educ Assess Eval Account* 29(1), 55–79 (FULL, pedocs 17428): German ninth-graders, N ≈ 42,000,
  low-stakes maths test: effort intercept r .79 with importance, .21 with probability of success (Table 3); importance acts
  on performance only through effort (β .13); self-concept → probability of success R² .22. Penk & Schipolowski 2015, *LID*
  42, 27–35 (REC).
- Lindner, Lüdtke & Nagy 2019, *Front Psychol* 10, 1533 (FULL via fetch summary): grades 5–6, mean age 10.7, N 401: initial
  task enjoyment lowers the odds of rapid-guessing classes (multinomial weights −.72 to −1.39 per scale point, Tables 1, 3),
  with cognitive resources in the model. Wise & Kong 2005; Wise 2017 (C-task 2.4–2.6, ABS).
- **Design match (5.4), disclosed:** choice sources measure course enrolment or intentions over years, ages 12–18; the
  harness reads optional practice and quitting within a school year at ages 9.5–10.5. Penk is test importance at 15, not
  domain value. So every band is a direction with a margin; no source size is transplanted.

## Tests (counted; computed only by `patterns.v8e2_stats()` in the registered runs, never in exploration)
Readouts: value at α .80, SC at α .85 (own stream seed + 7790); pre = start-y2 maths test; year-2 maths behaviour from the
log. "β" = standardised coefficient in OLS with all named predictors. Seeds 1–4, full size. Pass: mean over seeds inside
the band and the sign right on ≥ 3 of 4. **Null first:** each is computed on the base re-run (V8E2 = 0, same harness,
seeds 1–4) before any candidate run; a test the null passes is dropped, recorded before candidate results are read.
| # | Statistic | Band | Source | Null (predicted) | v8e2 (predicted) |
|---|---|---|---|---|---|
| EV1 | β(value → log(1 + optional maths attempts, y2) given pre, SC) | ≥ +.03 | Durik 2006; Simpkins 2006; Nagengast 2011 | −.02 to +.03 (value ≈ β copy; collinear) | +.04 to +.12 |
| EV2 | (β_V − β_S) on EV1's outcome minus (β_V − β_S) on the y2 post test given pre | ≥ +.10 | Meece 1990; Trautwein 2012 | −.15 to .00 (base SC → ach via value) | +.10 to +.25 |
| EV3 | β(value → quit rate: share of y2 maths practice days ended by quitting after an error, given pre, SC) | ≤ −.03 | Trautwein 2012; Eccles & Wigfield 2024 (F3 3.2) | −.02 to +.02 | −.04 to −.12 |
| EV4 | β(value → disengaged-guess share of y2 maths practice attempts: floor + rapid, given pre, SC) | ≤ −.05 | Lindner 2019; Penk & Richter 2017; K27 1.1 | −.10 to .00 (base floor reads value) | −.10 to −.25 |
| EV5 | β(SC → rapid-guess share, given pre, value) | ≤ −.03 | Penk & Richter 2017 (r .21); K9 4.1; K27 1.1 (control −.24 to −.30) | −.02 to +.02 (rapid reads judged level only) | −.04 to −.12 |
- **Why the fit does not set them (pre-check 2):** no constant is fitted to choice, quitting or guessing statistics. The
  signs of EV1, EV3, EV4 follow from construction; their sizes in the observed, partialled metric do not: they depend on
  judgement-set links (.12, .15, .5) attenuated by readout noise, collinearity of value with pre and SC, and the share of
  learners with zero optional rate (max(0, .6π + .3)). EV2 and EV5 are relative statistics no calibration targets.
- **Not counted (implied or built in):** (β_S − β_V) on the post test alone is implied by spent RE2 and V8E_value_to_ach;
  test-sitting guess rates by value are built in by Penk's .79 : .21; E × V on choice (Guo 2015; Nagengast 2011) is ≈ 0 by
  construction (no product term): reported as a known bias. DC1–DC4 are **not counted**: A and φ both set r(SC_m, SC_v) and
  no source or non-DC target separates them without deriving weights from the update rule (v7w's blocked error), so the
  ruling's condition (A, C, φ, ψ from sources or non-DC targets) fails; the self-concept half is calibration only.

## Calibration (seed 0, full size, before any test seed; `v8e2_explore.py` restated against the implementation)
| Constant | Range (registered now) | Target (spent statistics as calibration; observed unless stated) |
|---|---|---|
| λ | .2–.8 | BF2 ratio −.25 to −.70; BF1 −.10 to −.35 (K14 3.2) |
| σ, τ | 0.5–3.0; 12–80 weeks | r(SC, pre) .35–.45 cohort and within (K25 2.1–2.3); RE1 .08–.20, RE4 coef .35–.65, r .55–.80 (latent) |
| S | .3–1.5 | SD(β) at start y2 within ±10% of base's |
| A, C | .05–.60; −.12–+.12 | DC2 far −.03 to −.15, DC3 far −.25 to −.05; DC1 −.03 to +.10, **DC3 near ≤ .150** (binding) |
| φ, ψ | .05–.60; 0–.50 | P2-SC (−.05, .25) and DV1 .15–.35 (φ; ruling §3); DC4 +.15 to +.55 (ψ) |
| w_B | 0–.30 | ach → value .09–.14 (K25 1.2, 5.1) |
| w_Pc, w_Pu | 0–.50; .15–.60 | C2 β .46 (band .16–.76, Lazarides Table 5); within r(P, value) .18–.29 at α .90/.70 |
| φ_I | .80–.98 | value stability .31–.42 (K25 1.2); range moved up before calibration: the split lowers the floor (pre-check) |
| a_S | .05–.80 | SC → ach (latent CLPM) .08–.16 (K25 5.2; Wu 2021, Marsh 2024) |
| k_β | 0–2 | r(β̃, logit e) over y2 practice attempts .40–.55 (Penk & Richter: R² .22) |
Procedure: grids per block in the order SC → value → effort (each block's targets move little with the next; checked by one
joint confirmation run), linear or quadratic surfaces, the setting nearest every band's centre. **Failure rule:** a target
unreached, a fitted constant within one grid step of its range edge, SD(value) outside .50–.70, or DC3 near > .150 on seed 0
→ v8e2 is reported as not adoptable and no test seed is run. Ranges exclude degenerate regimes (τ → ∞; τ < 12 gives
RE4 stability below its band, BETA-TRACE 1c; λ = 1 is the BF ≈ −1 base; A or S ≤ 0 removes comparison).
**Degrees of freedom:** f = 18 (8 SC, 4 value, a_S, k_β, plus 4 unsourced EVT weights: a_V/a_S, .12, .15, .15). t = 29
(16 SC rows, 5 value, 2 effort paths, k_β's r, 5 counted). t − f = 11 ≥ 5 counted. Implied by the fit, so reported only:
year-2 shadows of every calibration row, RE2, RE3, r(value, pre), r(effort, pre), the K25 order.

## Carried patterns, adoption (PROCESS §10 as ruled)
- **Carried:** from the base re-run (seeds 0–4) with v8e2's harness, base passing ≥ 3 of 5 (v8e's list: AT3, AT4, AT5, B2r,
  C4, EE1, EE3, G2, IL3, KP-c, KP-g, LA, LF, N1, N2, NW-h, P1, P3, P11, P13, PS4, S1, SL1, TF, TG, TK, re-derived). Harm: ≤ 2
  of 5, or for edge-sitting ones a paired shift toward the edge > 2 base SDs. **C4, LA and EE1 stay carried.** Disclosure:
  C4's base pass rested on guessing (25.6% of bottom-third errors were floor guesses, which skip the misconception; the
  misconception share of the rest is flat, .775 against .805). v8e2's two guess routes will bring part of that gradient back
  through low expectancy, i.e. for the same artefactual reason: a C4 pass is reported with its error mix (`--record`) and is
  not read as knowledge. Motivation is not tuned to C4, LA or EE1 (V8E-TRACE §4.6).
- **Adopt iff** the calibration record holds (failure rule above), DC3 near's pooled mean over seeds 1–4 ≤ .150, every
  counted test that survives the null passes, and no carried pattern is harmed. Failing patterns never veto (P2, G1R, G4,
  P8, B1, W1, H1 reported). **Expected result: not adopted**, on harm to LA and EE1 (and C4 unless guessing restores it):
  V8E-TRACE found no motivational route that keeps P8b's band with any of them. The run is still informative: the counted
  EV tests and the range-edge resolution decide whether the EVT wiring is right, separate from the carried-pattern clash,
  which goes to system diagnosis (LA's fan-free spread; EE1's knowledge-side correction) as prospective target strands.
- **P8b not computed in exploration.** Expectation from V8E-TRACE: re-coupling practice effort to attainment returns the fan
  in proportion (effprac at r [sealed]: P8_pre_gain [sealed] against [sealed]); a_S β̃ at r(β, pre) ≈ [sealed] with a_S sized to SC → ach
  .08–.16 should leave it ≈ .08–.15, near the band's edge (.10). P8 fails in base, so it is reported, never a veto.

## Falsifiers (v8e's falsifier 3 is retired: v8e2 lowers r(β, pre) on purpose)
1. At full size, ach → value > .14 with w_B = 0 (kept from v8e).
2. **Replacement for 3:** the route into learning is not through beta as registered: the full model's latent SC → ach
   CLPM path (pooled seeds 1–4) is outside .05–.20, or the a_S = 0 arm's path is not below it (paired sign test, ≥ 3 of 4).
   K14 RE5's stricter form (fall ≥ 50%, interval reaching 0) is reported: the pre-check keeps .053 of .081 with a_S = 0,
   a non-causal CLPM share (Sorjonen 2024) that RE5 would flag, decided on the model's known path, not on the CLPM.
[sealed] G1R, G4_skip or B1_test move more than two base SDs (kept).
4. EV1 and EV3 both pass while EV2 fails: value then acts as general motivation, not as EVT's choice term.

## Scope (ruling §3; PROCESS scope rule)
Every band is school-age (choice sources 9–18; Penk 15; Lindner 10–11; K25/K14 7–16). λ (reference group), τ, σ and the
choice links are setting parameters with K–12 values. Higher education: Musu-Gillette (major choice at entry) and
Talsma 2018 (reciprocal in adults) give direction only; BFLPE −.23 rests on k = 2: **no evidence** for sizes. TVET and
workforce: **no evidence** (K32 carries self-concept over without data); no K–12 default is used. V8E2 with adolescence
raises (TV_W would count support twice; stage-environment terms unsized against the new value).

## Implementation plan
- `world.py`: `V8E2` plus sub-switches; new state only when on; streams seed + 7720 (SC residual, SC_V7W's), 7760/7761
  (value, as v8e), 7790 (harness readouts). Each changed equation sits in the function that
  owns it (one rule in one place): `weekly_beliefs`, `value_update`, `effort` (returns τ and τ_V), `attempt`, `test_score`,
  `rate`, `school_day`, `quit_chance`.
- `patterns.py`: `v8e2_stats()` (EV1–EV5, V8E2_* reported keys incl. a_S = 0 arm); log a floor-guess flag beside `rapid_n`.
- `checks.py` class V8E2: switches off add no state and reproduce base bit for bit (**SLOW:** `patterns.py` N = 500 seed 0
  reproduces `out/patterns-*-wt500-base-seed0.json` on every key but seconds, version and V8E2_*); value relaxes only in
  value_update; RATE_V absent from `rate()` when on; no fitted constant within one grid step of its range (lemma); c(f) by
  simulation within 2%; ICC(P) .21 at day 0; streams untouched through the first weekly update; V8E2 + adolescence raises;
  `v8e2_explore.py --impl` against the monkeypatch at the final constants: every reported statistic identical.
- Exploration (`v8e2_explore.py`): seed 0 only (asserted), OMP_NUM_THREADS=1, N 500 unless full size is needed, ≤ 3
  processes; asserts that no output key names a counted or registered pattern statistic.

## Run order (one pooled test; never pooled with v7w3/v7w4 runs)
0. Review (blind, ruling in the brief) → implement → checks → calibration on seed 0 at full size, recorded here first.
1. Base re-run seeds 0–4 (V8E2 = 0, frozen harness; old files `*-prev8e2`); EV nulls on seeds 1–4 written here; tests the
   null passes struck before step 2.
2. v8e2 seeds 0–4 (seed 0 for no-harm only); v8e arm (V8E = EXT_TRANSIENT = 1) seeds 1–4 for reference; a_S = 0 arm seeds 1–4.
3. Verdict `v8e2: λ .. σ .. τ .. A .. C .. w_Pc .. w_Pu .. φ_I .. a_S .. | DC3n .. | EV1..EV5 (k/4) | harmed: .. | ADOPT / NOT
   ADOPTED`, written here before anything else. If DC3 near or a counted test misses narrowly, one final re-test pooled over
   v8e2's own seeds 1–8 (5–8 new), declared now; if it fails, this setting is closed.

## Pre-check exploration (seed 0, N = 500, wind tunnel only; `v8e2_explore.py`, `reviews/v8e2-calc/`; nothing counted)
Monkeypatch (functions re-defined from their own source by asserted one-time substitutions); the script asserts its keys
name no counted or registered statistic and that it never reads skip, quit, rapid, optional, gaming or log state. N = 500
BF and CLPM are noisy (BETA-TRACE caution e): feasibility only; calibration is at full size after review.
| setting (λ .5, A .3, C 0, φ .3, ψ .2, w_B .13, w_Pc .13, w_Pu .39) | r(SC,pre) / within | BF1, BF2 | RE1; RE4 coef, r | SC→ach; a_S=0 | stab(value) | ach→value | SD β |
|---|---|---|---|---|---|---|---|
| base | .72 / .74 | −.61, −.80 | −.12; .86, .89 | .26 (via value) | .91 | .08 | 1.31 |
| σ 1.5, τ 36, S .72, a_S .2, φ_I .86 | .47 / .47 | −.12, −.25 | .19; .52, .66 | .10 | .28 | .09 | 1.31 |
| σ 2, τ 52, S .72, a_S .2, φ_I .92 | .42 / .43 | −.24, −.54 | .11; .60, .70 | .13 | .34 | .12 | 1.67 |
| σ 2, τ 52, S .57, a_S .2, φ_I .95 | .42 / .43 | −.19, −.44 | .12; .61, .70 | .08; .05 | .43 | .08 | 1.31 |
- **Joint feasibility:** one setting puts r(SC, pre), BF1, BF2, RE1, RE4, SC → ach, ach → value and SD(β) in band with every
  constant interior (σ 2 of .5–3, τ 52 of 12–80, S .57 of .3–1.5, a_S .2–.3 of .05–.8).
- **Range edge resolved in direction:** with w_Pc at ≈ 2/3 of v8e's implied class weight (.44 √.21 ≈ .20 → .13, the C2
  ratio .46/.70), stability is .28 at φ_I .86 (below band, v8e .38), .34 at .92, .43 at .95, .67 at .98; the band's centre
  needs φ_I ≈ .93, inside .80–.98. w_Pc itself is fitted to C2 at full size (not computed here: K22, outside the ruling's
  exploration targets); if C2 wants w_Pc ≥ .20, the floor returns and the edge rule decides.
- **Known failures, reported:** r(effort, pre) is .43–.58 for a_S .1–.3 and .39 at a_S = 0 (K25 .25–.35): effort's other
  attainment terms (ident·(1 − acc), helpless, incentive, goals; COUPLING-TRACE candidate 5) keep it above band, so K25's
  order fails on effort (effort > SC). r(value, pre) observed is .08–.13 (K25 .10–.25 at 7–11): at the band's lower edge.
- Not explored: k_β (needs attempt-level expectancy; full-size calibration), A, C, φ, ψ (their targets are DC/DV/P2 rows).
