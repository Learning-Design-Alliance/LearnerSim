# v8e3: effort's constructed attainment terms removed, k_β identified (draft, before any v8e3 run)

Builds on PREREGISTRATION "v8e2: registration", "v8e2: seed-0 calibration record", "v8e2: result", "Effort trace for v8e3"
(`out/EFFORT-TRACE.md`), the closure ruling and PROCESS §5, §10 (smoke-run and looked-at-seed rules). Exploration:
`v8e3_explore.py` (monkeypatch on world.py's V8E2; seed 0 only), outputs `reviews/v8e3-calc/`.

## Counted tests (written into this file before any v8e3 exploration ran)
**None.** No sourced statistic sizes a v8e3 consequence that no calibration targets and that construction does not set:
the test-effort composition and the identity × difficulty interaction are written into the code; K25's effort row was
reported in v8e2 (spent). The verdict is labelled **"ADOPTED (calibration and no-harm; EVT wiring unsized)"**, or NOT
ADOPTED / NOT ADOPTABLE (calibration); no claim that EVT is validated enters README or the model page.

## Problem
v8e2 was NOT ADOPTABLE: k_β calibrated to its range edge (0). The effort trace found why: k_β's target, r(SC, mean logit
expectancy), is met by level alone (judged(p0) reads level; r(β, level) ≈ .42 is inside .40–.55), so it cannot identify k_β.
Separately, r(effort, pre) stayed at .456 (seeds 1–4; K25 .25–.35) through terms that tie effort to attainment by
construction: π and the class incentive sit in practice effort and in test effort, so the pre-test carries them; identity
enters as IDC·ident·(1 − yesterday's accuracy), with ident fed by class standing. v8e2 also harmed P1, SL1 and H1.

## Change (switch `V8E3`, default 0; on top of V8E2 = 1; nothing else changes)
1. **Test effort reads value only.** τ_test = b_V v̂ + item noise; v8e2's .4π + class incentive leave the test sitting.
   Sources: Penk & Richter 2017 (FULL; ninth-graders, low-stakes maths test): test-taking effort follows the test's
   importance (r .79 between intercepts); K12 2.2–2.3 (Levitt et al. 2016; Gneezy et al. 2019): the test's own stakes move it,
   ≈ .1–.2 SD for an immediate incentive. Neither has a conscientiousness or class-incentive term. b_V stays .65 (v8e2's
   value; judgement now, counted in f). Disclosed: learner-level test effort is then value alone (r 1 with v̂), not Penk's
   latent .79, and the model's value is domain value, not test importance. π keeps its practice routes (optional rate,
   quitting, practice τ; r(π, pre) .29 ≈ Credé's perseverance ρ .26, K25 3.2).
2. **Identity reads difficulty as a pure interaction.** IDC·ident·(1 − acc) becomes IDC·(ident − mean ident)·((1 − acc) −
   mean(1 − acc)), cohort means per domain, IDC .4 unchanged. Sources: Oyserman, Bybee & Terry 2006 and Oyserman & Destin 2010
   (I2 5.5, ABS: congruence sets how difficulty is read, raising effort when congruent, lowering it when not); Oyserman et al.
   2018 (K33 3.2: the form of the term, not its size). The base term was a main effect of identity and of failure, both fed
   by standing (EFFORT-TRACE §3); the interaction keeps the sign switch and drops both main effects.
3. **k_β gets an achievement-conditioned target** (chosen over a source-fixed value: no source gives k_β in the model's logit
   units, while a conditioned association exists in the source's metric). Target: partial r(self-concept readout α .85 at
   the start of year 2, the learner's mean logit expectancy over year-2 maths practice | start-of-year-2 maths test).
   Band **.32–.52**, point .42, derived from Penk & Richter 2017: self-concept explains R² ≈ .22 of initial probability of
   success (path ≈ .47 with self-concept its predictor); Table B2: self-concept with the maths grade −.59 (German grades, 1
   best), the expectancy residual with the grade .05, so r(expectancy, grade) ≈ .47 × (−.59) + .05 × √.78 ≈ −.23 and the
   partial given the grade ≈ (.47 − .23 × .59) / √((1 − .23²)(1 − .59²)) ≈ .42 (derived). The ±.10 covers the derivation
   (Figure 3's paths were not legible in the text extraction: **read the figure before calibration and re-derive, recorded
   here before any test seed**) and grade versus test. It identifies k_β because level is partialled out, so judged(p0)'s
   level content no longer meets it. Exploration (seed 0, N 500, changes 1 + 2): partial .26 at k_β 0, .59 at .5, .67 at 1.0
   → k_β ≈ .1–.3 for the band, interior (range 0–2.0, step .1). The unconditioned r (.44 / .66 / .74) is reported only.
   Not adopted: expectancy read at the cohort-mean τ (EFFORT-TRACE pF; source not re-read). It also identifies k_β (partial
   .13 at 0, .58 at .5) but is a change the conditioned target does not need.

## Why P1, SL1, H1 move under v8e2 (seed 0, full size, `--trace`; only these patterns' components printed)
| arm | P1 share / gain | SL1_err (n) / without guesses | H1 bottom / top; bottom errors per attempt; guess share of bottom errors |
|---|---|---|---|
| base (V8E2 = 0) | 1.00 / .051 | .122 (90k) / .115 | .200 / .299; .74; .47 |
| v8e2 | 1.01 / .026 | .157 (76k) / .148 | .210 / .311; .66; .28 |
| v8e2, any one part reverted (rate, motive, floor, test, choice, sc, value) | .995–1.07 / .021–.033 | .152–.157 / .144–.148 | .204–.211 / .30–.31; .66–.68; .28–.34 |
| v8e2 with value copying β, effort .5·value, base self-concept | 1.03 / .035 | .147 / .139 | .198 / .315; .70; .35 |
| the same with RATE_V restored | 1.04 / .039 | .130 (106k) / .123 | .205 / .317; .71; .33 |
- **One cause for all three:** they rested on effort and the learning rate tracking attainment (value as β's copy feeding
  practice effort and RATE_V). No single part restores them; re-coupling the whole chain recovers most of each. SL1: errors
  on known items are not guesses (6% of errors in every arm); they rise because known-item effort stops tracking level
  (ZETA·τ). P1: first attempts at a new component are less predictable from earlier ones once effort and rate stop amplifying
  level (gain .051 → .026). H1_bottom: low attainers make fewer errors per attempt (.74 → .66) because the floor stopped firing
  on them (guess share of their errors .47 → .28) and disengaged guesses carry no help request; H1_bottom (edge-sitting at
  .20) crosses its edge. This is the guess artefact behind C4's base pass (V8E-TRACE).
- **Does v8e3 address them on sourced grounds? No.** The only fix found is the re-coupling that K25 5.1 (value → ach ≈ 0),
  K21 (no fan within a curriculum: P8b) and RATE_V's lack of a source rule out; v8e3 lowers effort's attainment link further.
  **Expected: P1, SL1 and H1 harmed again, so NOT ADOPTED** unless step 0b changes their status.
- **Step 0b (before the base re-run):** an independent, blind target/harness review of SL1, H1 and P1 on target validity only
  (SL1's band is "by judgement, no empirical estimate in this programme"; whether H1's source counts disengaged guesses among
  errors; what P1's gain measures). Outcome by the correction rule (strand; prompted by v8e2's harm; earlier verdicts stand;
  prospective), appended before any run. No band moves on mechanism grounds.
- Seed 0's registered values were read here, so seed 0 is excluded from v8e3's carried list and no-harm (PROCESS §10).

## Spent (never counted; may be calibration constraints, reported)
- Everything the ruling lists (v7w3's 12 fit rows and their seeds 1–8; year-2 shadows; RE2, RE3; DV2; BETA-TRACE; v8e's C1,
  C2, V8E_* keys; V8E-TRACE).
- v8e2: every registered pattern statistic on seed 0 (smoke, calibration), seeds 1–4 and 9 (base, v8e2) and 1–4 (v8e and
  a_S = 0 arms); EVC1–EVC5 there; all 24 calibration rows; EFFORT-TRACE's arms on seed 0 (r(effort, pre), shares, k_β's r);
  this draft's trace (P1, SL1, H1 and components) and calibration statistics (r(effort, pre), RE2, both k_β targets), seed 0.
- **Seeds whose registered values were read: 0–13** (0 smoke and trace; 1–4, 9 v8e2; 5–8 v7w4; 10–13 wind-tunnel attribution).
  v8e3 uses **seeds 14–18** for the base re-run, candidate, carried list, no-harm and calibration replication, and **19–22**
  only for a re-test.

## Calibration (seed 0, full size; v8e2's ranges and steps, an edge = one step; re-fitted because v8e3 moves every test score)
Every v8e2 constant is re-fitted on its v8e2 target (SC block λ, σ, τ, S, A, C, φ, ψ on BF1, BF2, r(SC, pre), RE1, RE4, SD(β),
DC1–DC4, DV1, P2-SC; value block w_B, w_Pc, w_Pu, φ_I on ach → value, C2, within r(P, value), stability; a_S on K14 RE2;
a_V = a_S/4), and **k_β on the conditioned target only, never on EVC5 or any registered pattern**. b_V .65 and IDC .4 held.
Calibration condition (not fitted): r(effort readout α .80, pre) .25–.35 (K25 3.1). Exploration (seed 0, N 500, changes 1 + 2,
a_S .4): .34 (cohort .34, within .33); RE2 observed .075–.099. f = 20, t = 25. **Failure rule:** a target unreached, a constant
at an edge, SD(value) outside .50–.70, or DC3 near > .150 → NOT ADOPTABLE (calibration); seeds 14–18 still run as information.
Every calibration row must also hold pooled over 14–18. Carried from v8e2 and disclosed: value → ach is negative (−.06 to −.11;
K25 5.1 ≈ 0 to ≤ .05), a known failure.

## Carried patterns and adoption
- Base re-run on seeds 14–18 (V8E2 = V8E3 = 0, HARNESS_1101 = 1, after step 0b). Carried: base passes ≥ 3 of 5 under current
  `targets.py`. Harm: ≤ 2 of 5, or a paired shift toward the edge > 2 base SDs for edge-sitting ones. Also reported under
  v8e2's registered list. Failing patterns never veto.
- **Adopt iff** the seed-0 calibration holds and replicates pooled over 14–18, no falsifier fires, and no carried pattern is
  harmed on 14–18. Conditional predictions: P1, SL1, H1 carried and harmed → NOT ADOPTED; EE1 (v8e2 .281, ≤ .333) passes;
  LA and C4 not carried (0/5 in v8e2's base under HARNESS_1101).
- Reported: EVC1–EVC5 with the base null and paired shifts; r(value, pre), r(β, pre), r(effort, pre); P8b (v8e2 −.013;
  expected unchanged); the unconditioned k_β r; r(test effort, v̂).

## Falsifiers
1. ach → value > .14 with w_B = 0 (a w_B = 0 arm runs this time, seeds 14–17).
2. In the a_S = 0 arm (a_V held at .10), K14 RE2 from `explore_selfconcept.py` is not below the full model's on ≥ 3 of 4 paired
   seeds (14–17).
[sealed] G1R, G4_skip or B1_test move more than two base SDs **away from** their bands (prospective change prompted by v8e2's falsifier
   3 firing on G1R_pav moving toward its band; a failing pattern moving toward its band is no evidence against the mechanism).
4. k_β's conditioned partial is outside .32–.52 pooled over 14–18 (the identification fails out of seed).
Falsifiers 1, 3 and 4 have power; 2 is near-constructed (the route is written in).

## Re-test
One, pooled over 14–22, never with v8e2 or earlier runs, and only if it could change the verdict: the seed-0 calibration
held, no falsifier fired, no carried pattern harmed on 14–18, and the only miss is one calibration row whose pooled 14–18
mean lies within a tenth of its band's width of the band. Then 19–22 run; adopt only if that row's pooled 14–22 mean is in
band. No-harm is not re-opened by 19–22. If it fails, this setting is closed.

## Scope
School-age bands only (Penk 15; Oyserman 2006 eighth graders, 2018 sixth graders; K25/K14 7–16). λ, τ, σ, the choice links,
IDC and b_V are setting parameters with K–12 values. Higher education: Oyserman 2018 Study 1 (undergraduates) gives the
difficulty-as-importance direction only; sizes **no evidence**. TVET and workforce: **no evidence**; no K–12 default is used.
V8E3 with adolescence raises (as V8E2).

## Implementation plan (after review; world.py and patterns.py were not edited for this draft)
- `world.py`: `V8E3` (default 0; raises unless V8E2 = 1): test_score's motive without π and incentive; effort's identity term
  centred. No new stream. Switch-off reproduces v8e2 and base exactly (SLOW checks against `out/patterns-v7k-ee-wt500-*-seed0.json`
  and a stored V8E2 reference); checks per change (test effort reads no π or incentive; the interaction has no main effects:
  ∂τ/∂ident = 0 at mean difficulty, ∂τ/∂(1 − acc) = 0 at mean identity).
- `patterns.v8e2_stats`: add `V8E2_kb_partial_sc_e_given_pre` (switch-gated); every calibration row stays in the run outputs.
- `a working note not in this repository`: base re-run 14–18 first; then V8E3 on 14–18 with its K14 rows; arms a_S = 0 and w_B = 0 on 14–17;
  a RETEST gate for 19–22. Smoke and reproduction runs print only the keys they check.
- Restatement: `v8e3_explore.py` (monkeypatch) against the implementation at the final constants, every reported statistic
  identical, before any test seed.
