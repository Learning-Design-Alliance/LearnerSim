# v8e3 r2: effort's constructed attainment terms removed, k_β targeted (draft, before any v8e3 run)

r1: `reviews/2026-11-01-v8e3-draft-registration.md` (kept). Review: `reviews/2026-11-01-v8e3-review.md` (PASS WITH CHANGES;
items answered as **[Rn]**). Blind target review: `reviews/2026-11-01-p1-sl1-h1-target-review.md` (applied before any run).
Exploration: `v8e3_explore.py` (monkeypatch on world.py's V8E2; spent seeds only), outputs `reviews/v8e3-calc/`.

## Counted tests and label [R7]
**None** (stated in r1 before any exploration). Verdict label: **"ADOPTED (calibration and no-harm; EVT wiring and effort
terms unsized)"**, or NOT ADOPTED / NOT ADOPTABLE (calibration). r(effort, pre) chose the effort structure (below), so it
is a spent calibration condition, not evidence. v8e2 and v8e3 are two registrations in a row with no counted test (PROCESS
log, 2026-11-01); no README or model-page claim cites either change as validated until the sizing strand **K35**
(commissioned) supplies counted tests for a later registration.

## Expected verdict, declared now: NOT ADOPTABLE (calibration) — k_β at its range edge [R3]
Full-size curve, seed 0 (changes 1 + 2 below, a_S .4): the class-centred partial (the registered target) is .278 / .377 /
.468 / .520 at k_β 0 / .1 / .2 / .3. The attenuation-corrected centre .39 maps to k_β ≈ .11; the nearest grid point (.1) is
one step from the bound 0, so **the edge rule fires**. Under the identity-only variant the centre is ≈ .09 (curve .284 / .399
/ .421 / .516 / .566 / .596 at 0–.5). The run still goes ahead as information (failure rule). Disclosed alternative, not
adopted: expectancy read at the cohort-mean τ (EFFORT-TRACE pF) removes a_S β̂'s share of the target and would move the centre
up; choosing it now would pick a structure to escape the edge, and its source (EVT's order) was not re-read.

## Problem (as r1)
v8e2 NOT ADOPTABLE (k_β at 0: its target is met by level alone). r(effort, pre) .456 (K25 .25–.35) through π and the class
incentive in both practice and test effort, and identity entered as IDC·ident·(1 − acc) with ident fed by standing.

## Change (switch `V8E3`, default 0; requires V8E2 = 1)
1. **Test effort reads value only** [R1]. τ_test = b_V v̂ + item noise; .4π and the class incentive leave the test sitting.
   What Penk & Richter 2017 (FULL) supports: importance is test effort's dominant driver (r .79 between intercepts). What it
   does not: importance and success together explain **"over 60%"** of the effort factors, not all; the effort intercept
   correlates **.14 with school track, .10 with SES, −.08 with migration** (Table B2), so test effort has background and
   between-school parts; Penk models no conscientiousness term, which is no evidence of a zero effect. K12 2.2–2.3 (Levitt
   2016; Gneezy 2019) concern the test's own stakes, closer to adding an incentive term than to removing one. **Removing π
   and the incentive is a modelling judgement (counted in f).** **b_V is unsized:** with value the only term, r(test effort,
   v̂) = 1 whatever b_V, so Penk's .79 no longer constrains it; b_V is held at v8e2's .65 (judgement, counted in f). This
   structure was selected in EFFORT-TRACE because it brought r(effort, pre) toward band (disclosed).
2. **Identity reads difficulty as an interaction, both centred** [R2]: IDC·(ident − mean)·((1 − acc) − mean(1 − acc)), cohort
   means per domain, IDC .4. Sourced at theory level only: Oyserman, Bybee & Terry 2006 and Oyserman & Destin 2010 (I2 5.5,
   ABS) state that congruence makes difficulty read as importance (more effort) and incongruence as "not for people like me".
   **Disclosed as judgement:** (a) the negative branch is weakly supported (Oyserman et al. 2018, K33 3.2 FULL: the
   impossibility reading did not differ from control, b −.09 ns, and raised self-rated effort; replication mixed); (b)
   centring difficulty adds an **unsourced easy-day reversal** (on below-average-difficulty days high identity lowers effort);
   the theory says identity's effect should vanish without difficulty, not reverse. Why this form over identity-only
   centring: identity-only keeps identity's link to standing and gave r(effort readout, pre) .38–.42 at full size against
   .35–.36 for both-centred; **the choice was made on r(effort, pre)** (disclosed). Why effort and not value (K33 reads the
   term as difficulty → value): the theory's statement is about action and disengagement, and the existing v5d term sits in
   effort; moving it to value would be a new mechanism (queued with K35).
3. **k_β's target conditioned on class-relative standing** [R3]: partial r(self-concept readout α .85 at the start of year 2,
   the learner's mean logit expectancy over year-2 maths practice | **class-centred** start-of-year-2 maths test), as Penk's
   grade was "standardized and centered at their class mean" (p. 15). Cohort-conditioned version reported. Derivation:
   self-concept explains R² ≈ .22 of initial success (path ≈ .47 with SC its predictor); SC with grade −.59, expectancy
   residual with grade .05 (B2), importance with success −.02 (B1) → latent partial ≈ .42; **readout correction ×√.85 →
   centre .39, band .29–.49**. Figure check: the figure's text layer (no page rendering available here) carries three
   labelled paths near self-concept, 0.43 (.05) .14, 0.95 (.16) .14 and 0.38 (.05) .17; by position and the text ("after
   controlling for self-concept, the probability of success intercept and slope significantly predicted test performance")
   these are the paths into test performance, not SC → initial success, whose coefficient is not in the text layer. **The
   rendered figure must be read before calibration; if SC → success is not ≈ .47, the band is re-derived and recorded here
   first.** The a_S = 0 arm's partial at k_β .1 is .283 against .377: a_S β̂ in τ supplies ≈ .09 of the target.

## P1, SL1, H1 (v8e2's harms): diagnosis and the target review [R7]
- Seed-0 trace (r1; components only): all three rested on effort and the learning rate tracking attainment (value as β's
  copy feeding effort and RATE_V); no single v8e2 part restores them; re-coupling the whole chain recovers most. v8e3 does
  not address them on sourced grounds (K25 5.1, K21 and RATE_V's lack of a source rule the re-coupling out).
- The blind review (target validity only; it received neither r1's trace nor its questions) found: **P1 band stands, harness
  corrected** (the full model must nest the general one, as C2 nests C2g; a share > 1.05 can be estimator inefficiency);
  **SL1 IN DOUBT** (no sourced target; reported as a check); **H1 bands stand, harness corrected** (per learner P(next attempt
  on the same component asks for help | error), median split of prior, Wood & Wood 1999). These go in behind a harness switch
  before the base re-run; every prediction below is conditional on them.
- Conditional predictions: SL1 is not carried (in doubt). P1: v8e2 failed through share > 1.05 (1.03–1.20; gain .023–.029 in
  band); a nested full model bounds the share near ≤ 1, so P1 is expected to pass under the corrected harness, gain
  permitting. H1: v8e2's shift came through disengaged guesses in the denominator and help asked before answering; the
  corrected statistic conditions on an error and the next attempt, so the direction under v8e3 is unsigned.

## Spent [R4 seeds]
- Everything listed in r1 (the ruling's list; v8e/v8e2 statistics; EFFORT-TRACE; r1's trace and cal statistics), plus this
  draft's full-size curves (r(effort, pre), RE2, both k_β partials, seed 0) and G1R_pav with its parts (seed 0).
- Seeds read: **0–13**. Calibration uses the spent seeds **{0, 1, 2, 3, 4, 9} pooled** [R4] (PROCESS allows another seed use
  with a reason: v8e2's seed-0 fit failed out of seed on two rows). No-harm, carried list and replication: **14–18**; re-test
  **19–22** only. No v8e3 exploration touches 14–22 (asserted in `v8e3_explore.py`).

## Calibration (full size, pooled over {0, 1, 2, 3, 4, 9}; v8e2's ranges and steps; an edge = one step)
Every v8e2 constant re-fitted on its v8e2 target (SC block on BF1, BF2, r(SC, pre), RE1, RE4, SD(β), DC1–DC4, DV1, P2-SC; value
block on ach → value, C2, within r(P, value), stability; a_S on K14 RE2 .03–.13; a_V = a_S/4; k_β on the class-centred partial
only, never on EVC5 or a registered pattern). Held (judgement, in f): b_V .65, IDC .4, the removal of π and incentive.
Calibration condition, not fitted: r(effort readout α .80, pre) .25–.35 (K25 3.1; seed 0, a_S .4: .353–.359, at the top edge;
a_S is set by RE2, whose band admits a lower a_S). f = 21, t = 25.
**v8e2's out-of-seed misses, predicted [R4]:** ach → value .124 on seed 0 but .068 pooled 1–4 at w_B .24 (0/4): seed 0 was high;
the pooled fit needs w_B ≈ .30–.35 (seed-0 slope ≈ .65 per unit), at or past w_B's upper bound .30, **so the edge rule may fire
on w_B as well**. DC4 .171 → .145 (1/4): ψ (DC4's constant) moves from .20 toward .25–.30, interior.
**Failure rule:** a target unreached, a constant at an edge, SD(value) outside .50–.70, or DC3 near > .150 → NOT ADOPTABLE
(calibration); seeds 14–18 still run as information. Every calibration row must also hold pooled over 14–18.
Known failure carried from v8e2: value → ach negative (−.06 to −.11; K25 5.1 ≈ 0 to ≤ .05).

## Carried patterns and adoption
- After the target review's harness switch: base re-run on 14–18 (V8E2 = V8E3 = 0, HARNESS_1101 = 1). Carried: base passes
  ≥ 3 of 5 under current `targets.py` (SL1 in doubt, not carried); harm ≤ 2 of 5, or a paired shift toward the edge > 2 base
  SDs for edge-sitting ones. Also reported under v8e2's registered list. Failing patterns never veto.
- **Adopt iff** the pooled calibration holds and replicates over 14–18, falsifier 3 does not fire, and no carried pattern is
  harmed on 14–18. Expected: NOT ADOPTABLE (k_β edge, above); beyond that, conditional on the review's harnesses: EE1
  (v8e2 .281 ≤ .333) passes; P1 expected to pass; H1 unsigned; LA, C4 not carried (0/5 in v8e2's base).
- Reported: EVC1–EVC5 with the base null and paired shifts; r(value, pre), r(β, pre), r(effort, pre); P8b (v8e2 −.013);
  the cohort-conditioned and unconditioned k_β statistics; r(test effort, β̂).

## Falsifiers [R5, R6]
1. ach → value > .14 with w_B = 0 (w_B = 0 arm, 14–17). Little power: v8e2 gave .068 at w_B .24.
2. In the a_S = 0 arm (a_V held at .10), K14 RE2 (its `explore_selfconcept.py` rows run in the job) is not below the full
   model's on ≥ 3 of 4 paired seeds (14–17). Near-constructed.
3. **Two-sided, as v8e registered it (a specificity check):** G1R (map, pap, pav), G4_skip or B1_test move more than two base
   SDs in either direction, **except G1R_pav's predicted shift**. Its route, traced (seed 0, full size; G1R_pav and its parts
   only): base −.363; v8e2 −.271; v8e2 with value copying β −.310; with base self-concept −.302; with base test effort −.279;
   v8e3 (changes 1 + 2, k_β .1) −.270. Performance-avoidance is fed by class standing (GOAL_FAIL) and ability attributions;
   its correlation with the post-test ran through value and self-concept tracking standing (each about half), not through
   test effort. **Predicted v8e3 shift: +.04 to +.10 over the base (v8e2 pooled 1–4: +.047, +2.2 SD); a shift outside that
   interval fires.** Any other move > 2 SD fires.
4. (r1's k_β replication falsifier) dropped: it duplicates the calibration-replication condition.
**Only falsifier 3 has power.**

## Re-test (as r1)
One, pooled over 14–22, never with earlier runs; only if it could change the verdict (pooled calibration held, falsifier 3
silent, no carried harm on 14–18, the only miss one calibration row within a tenth of its band's width). Adopt only if that
row's pooled 14–22 mean is in band; no-harm is not re-opened. Given the declared k_β edge, no re-test is expected.

## Scope (as r1)
School-age bands only (Penk 15; Oyserman 2006 eighth graders, 2018 sixth graders; Wood & Wood 14–15; K25/K14 7–16). λ, τ, σ,
the choice links, IDC and b_V are setting parameters with K–12 values. Higher education: Oyserman 2018 Study 1 gives direction
only; sizes **no evidence**. TVET and workforce: **no evidence**; no K–12 default. V8E3 with adolescence raises.

## Implementation plan (after review; protected files untouched by this draft)
- `world.py`: `V8E3` (default 0; raises unless V8E2 = 1): test_score's motive without π and incentive; effort's identity term
  centred both ways. No new stream. Switch-off reproduces v8e2 and base exactly (SLOW checks); per-change checks (test effort
  reads no π or incentive; the interaction's effect is 0 at mean identity and at mean difficulty).
- `patterns.v8e2_stats`: add `V8E2_kb_partial_classcentred` and the cohort version (switch-gated); every calibration row in
  the outputs. The target review's harness switch (P1 nested model; H1 per Wood & Wood; SL1 window) lands first.
- `a working note not in this repository`: base re-run 14–18 first; V8E3 on 14–18 with its K14 rows; arms a_S = 0 **with its K14 rows** and
  w_B = 0 on 14–17; a RETEST gate for 19–22; `checks.py` lints that every arm a falsifier reads has the rows it needs.
- Restatement: `v8e3_explore.py` against the implementation at the final constants, every reported statistic identical.
