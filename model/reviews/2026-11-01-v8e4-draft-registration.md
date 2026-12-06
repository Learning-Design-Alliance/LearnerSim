# v8e4: effort reads value, expectancy acts on performance directly (draft, before any v8e4 run)

Inputs: K35 (`a literature note`), PROCESS §10 (near-null weights;
smoke-run and looked-at-seed rules), PREREGISTRATION v8e2 (registration, calibration record, result), "Effort trace for v8e3",
"v8e3: not adoptable before any run", HARNESS_1101 and HARNESS_1101B, L2 (wiki audit), the v8e3-r2 draft and its review.
Exploration: `v8e4_explore.py` (monkeypatch on world.py's V8E2; spent seeds only), outputs `reviews/v8e4-calc/`.

## Counted tests (the first lines of this file, written before any v8e4 exploration; K35's band rule)
Model forms follow K35's target table; readouts value α .80 and self-concept α .85 at the start of year 2 (harness stream
seed + 7790); pre and post = year-2 maths tests; year-2 maths behaviour. Seeds 14–18, full size; pass: the pooled mean over
14–18 inside the band and the sign right on ≥ 4 of 5. Null first: each is computed on the base re-run (V8E2 = 0) on 14–18 and
on the v8e2 arm before the candidate's results are read; a test the base null passes counts only if the paired
candidate − null shift is in the predicted direction on ≥ 4 of 5; if every test is dropped, the label below applies.
| # | Statistic (model form) | Band | Source (setting) | Predicted (v8e4) |
|---|---|---|---|---|
| CH1 | OR per SD of value: logit P(any optional maths attempt that week) ~ z(v̂) + z(Ŝ) + z(pre), learner-weeks | 1.17–1.99 | Wang, Degol & Ye 2015 (FULL; US Grade 12 → STEM job, distal) | 1.04–1.12: **fail** (the judgement-set choice link .12 per SD on a Poisson rate dominated by π) |
| CH2 | b_V − b_S, same model | ≥ −.07 | Wang 2015; Meece 1990; Simpkins 2006 | +.02 to +.10 (pass; can only falsify) |
| PE1 | OR per SD of value: logit P(practice day ended by quitting) ~ z(v̂) + z(pre), learner-days, one belief | .72–.98 | Benden & Lauermann 2022 (FULL; first-year university; **transfer to K–12, labelled**) | .86–.96 (pass) |
| PE2 | OR per SD of self-concept, same form | .72–.98 | as PE1 | .93–1.02 (borderline: SC reaches quitting only through ability attributions, v7j) |
| PF2 | β of value on post ~ z(Ŝ) + z(v̂) + z(pre) | −.10 to +.06 | Putwain 2019; Penk & Richter 2017; Guo 2016 | −.06 to +.04 (v8e2's value → ach was −.06 to −.11; v8e4's value → effort lifts it) |
- **Why the fit does not set them:** no constant is fitted to choice, quitting, or value's path to achievement. The choice
  and quit links keep v8e2's values (.12, .15, .15; set before K35, judgement, unchanged here so that K35's sizes test them).
  a_V is fitted to effort's composition (Guo), not to achievement. The signs of CH1 and PE1 are written in; their sizes in the
  observed, partialled, per-SD metric are not. PE2 and PF2 have no constructed route of their own.
- **Not counted:** PF1 (expectancy → post | pre, value; .09–.25) and PF3 (the contrast) are reported: PF1 measures the same
  path as K14 RE2, a calibration target. RG1, RG2, EF1, EF2 (K35 sign-only) are construction checks here (the floor and
  effort read value by construction). RG3 and PF4 are report-only in K35. CH3 needs a value manipulation not sized.
- **Label:** "ADOPTED (calibration, no-harm and K35 counted tests; effort and choice weights unsized)", or NOT ADOPTED /
  NOT ADOPTABLE (calibration).

## Problem
v8e2 wired effort to self-concept (a_S β̂) and needed k_β; both failed theory or calibration: K35 EF2 finds effort follows
value, not expectancy (Guo 2016: self-concept → effort −.02 once value is in; Penk & Richter 2017: test effort r .79 with
importance, .21 with expectancy), and expectancy's path to performance is direct (Penk: via effort β .03). k_β's target was
met by level alone (EFFORT-TRACE) and v8e3 calibrated it one step from 0. Low expectancy as a cause of rapid guessing is
contested (K35 RG3).

## Change (switch `V8E4`, default 0; on top of V8E2 = 1)
1. **Practice effort reads decoupled value:** motive = a_V v̂ (a_S = 0; K35 EF2). The low-value floor reads that τ (value is
   inside it). Trautwein et al. 2006 (K35 5.4): value's weight on homework effort grows with grade.
2. **Expectancy acts on performance directly:** e_S β̂ is added to the response logit in practice, single answers and tests
   (Penk: success expectancy predicts test performance given grade and self-concept, not via effort). e_S has a natural zero.
3. **k_β removed** (structural 0): the rapid guess reads judged success (v7h). K35 RG3: low expectancy → rapid guessing is
   contested (Soland & Kuhfeld unsized; Hofverberg: no rise in the lowest-self-efficacy profile).
4. **Test effort reads value only; identity × difficulty centred** (v8e3's two changes, carried with v8e3-r2's disclosures:
   removing .4π and the class incentive from test effort is a judgement, b_V .65 unsized; the centred interaction's easy-day
   reversal and weak negative branch are judgement). Needed: without them r(effort readout, pre) is .40 at a_V .45 (seed 0),
   above K25's .25–.35 (disclosed: chosen on that row).
5. Value's sources, choice and quit links, GAME_VALUE, the self-concept trait: as v8e2. Not added (L2 C4): reward undermining
   (Deci 1999) as a value source; the model's class incentive never touches value. Queued with a reward-removal arm.

## Pre-check exploration (seed 0, full size; only the keys below were computed or printed)
| a_V, e_S, changes | r(effort readout, pre) | effort on value / on SC (readouts) | K14 RE2 obs | r(SC readout, pre) |
|---|---|---|---|---|
| .30, 0 (no 4) | .40 | .26 / .18 | .058 | .39 |
| .45, 0 (no 4) | .40 | .36 / .19 | .050 | .39 |
| .30, .2 / .4 (no 4) | .37 / .38 | .29 / .15; .25 / .19 | .017 / .017 | .51 / .60 |
| .30, 0 (with 4) | .30 | .27 / .17 | .066 | .39 |
| **.45, 0 (with 4)** | **.35** | **.35 / .17** | **.039** | **.38** |
| .45, .1 (with 4) | .35 | .37 / .14 | .038 | .44 |
- a_V ≈ .45 meets Guo's effort composition (value .35) and K25's effort row with change 4: interior (range 0–1.0, step .05).
- **e_S is not identified by a CLPM row and fits near its natural zero.** A test-day β term enters the pre-test and the
  post-test alike, so it raises r(SC, pre) (.39 → .51 → .60 at e_S 0 / .2 / .4, against .35–.45) and lowers RE2 (.058 → .017):
  it acts as measurement, the route ruling (a) closed. Its target is r(SC readout, pre) given σ (σ, τ, λ are pinned by RE1,
  RE4 and BF); the band is met at e_S 0–.05. **Expected: e_S near-null** (PROCESS §10): the e_S = 0 arm runs on 14–18 and the
  verdict must match. PF1's source path then comes from β's level content, not a causal term (reported, as K14 RE5 warns).
- Known mismatch, reported: self-concept still predicts effort given value (.14–.19 against Guo's −.02) through effort's other
  standing-fed terms (goals, helplessness, the remaining identity term).

## Calibration (full size, pooled over the spent seeds {0, 1, 2, 3, 4, 9}; edge = one grid step)
v8e2's blocks and targets (SC: λ, σ, τ, S, A, C, φ, ψ on BF1, BF2, r(SC, pre), RE1, RE4, SD(β), DC1–DC4, DV1, P2-SC; value:
w_B, w_Pc, w_Pu, φ_I on ach → value, C2, within r(P, value), stability, SD(value)); **a_V** (0–1.0, step .05) on effort's
composition: β(effort readout on v̂ | Ŝ) .25–.45 (Guo 2016 .35; single study, a calibration row only); **e_S** (0–1.0,
step .05) on r(SC, pre) with the SC block; K14 RE2 .03–.13 reported as a condition. Condition: r(effort readout, pre)
.25–.35. b_V .65, IDC .4, the choice and quit links (.12, .15, .15) and the floor's form held (judgement, in f).
**Natural zeros, named in advance (PROCESS §10 near-null):** e_S (expectancy cannot lower performance in EVT), a_V (value
cannot lower effort), w_B, w_Pc, w_Pu (achievement and support do not lower value in v8e's sources). A natural-zero weight that
fits at or within one step of 0 runs a zero arm on 14–18 with the same verdict required. Upper bounds and other lower bounds
still block. **Risk, predicted:** v8e2's ach → value fell from .124 (seed 0) to .068 (1–4) at w_B .24; the pooled fit may put w_B
at its upper bound .30 (blocks). DC4 (.171 → .145) moves through ψ, interior.
f = 21 (8 SC, 4 value, a_V, e_S; judgement: b_V, the test-effort removal, the identity form, three choice/quit links), t = 30
(16 SC, 5 value, the effort composition, the K25 effort row, RE2, b_V's Penk row, and 5 counted). t − f = 9 ≥ 5.
**Failure rule:** a target unreached, a constant at an edge (near-null excepted), SD(value) outside .50–.70, or DC3 near > .150
→ NOT ADOPTABLE (calibration); seeds 14–18 still run as information, and the counted tests are reported, not credited.
Every calibration row must also hold pooled over 14–18.

## Harness and carried patterns
- **Both switches on for base and candidate:** HARNESS_1101 (C4S thirds, LA 20 items, EE1 Eedi M2) and HARNESS_1101B. **Deciding
  keys:** P1 by `P1_share_1101b` and `P1_gain_1101b` (nested full model); H1 by `H1_bottom_1101b`, `H1_top_1101b` and top > bottom
  (Wood & Wood, help after an engaged error, median split); C4 by `C4S_*` (thirds by leave-one-out accuracy); LA by `LA_diff`
  (20 items, band .27–.77); EE1 by `EE1_*` (Eedi M2). SL1 is in doubt: reported. The pre-review keys (`*_h0`, `P1_share`,
  `H1_bottom`/`H1_top`) are reported, never decide.
- Base re-run on 14–18 first. Carried: base passes ≥ 3 of 5 on the deciding keys under current `targets.py`. Harm: ≤ 2 of 5,
  or a paired shift toward the edge > 2 base SDs for edge-sitting patterns. Failing patterns never veto. The verdict is also
  reported under v8e2's registered list.
- Predictions, conditional on the base re-run's carried list: EE1 passes (v8e2 .281 ≤ .333); P1 expected to pass on the nested
  keys (v8e2's failure was the share > 1.05 of the un-nested model); H1 unsigned; C4 and LA not carried (0/5 in v8e2's base).
- Reported (L2 candidate checks, not counted): r(monitoring accuracy, maths) against Muncer 2021's .37 (the model's monitoring
  is a deterministic function of level, so ≈ 1 is expected: a known failure); r(maths gain, verbal gain) against .26 (Wolff &
  Möller); EVC1–EVC5; PF1, PF3; RG1, RG2; EF1, EF2; r(value, pre), r(β, pre); P8b.

## Adoption
Adopt iff the pooled calibration holds and replicates over 14–18, every counted test that survives the null passes, falsifier
3 does not fire, no carried pattern is harmed on 14–18, and any near-null zero arm gives the same verdict. **Expected: NOT
ADOPTED** on CH1 (predicted OR below 1.17), with PE2 borderline; conditional on calibration (w_B's bound) and the carried list.

## Falsifiers
1. ach → value > .14 with w_B = 0 (zero arm, 14–17); little power.
[sealed] **Two-sided specificity check (as v8e registered it):** G1R (map, pap, pav), G4_skip or B1_test move more than two base SDs in
   either direction, **except G1R_pav's predicted shift**: its route (traced in the v8e3-r2 draft, seed 0) runs through value and
   self-concept tracking class standing; v8e4 keeps both decoupled as v8e2, so the predicted shift over the base is +.04 to +.10
   (v8e2: +.047, +2.2 SD); outside that interval it fires. Any other move > 2 SD fires. **This is the falsifier with power.**

## Seeds and spent statistics
- Read (never judge harm): **0–13**. Calibration: **{0, 1, 2, 3, 4, 9} pooled**. Counted tests, carried list, no-harm,
  replication: **14–18**. Re-test only: **19–22**. Exploration scripts assert seeds ∈ {0–4, 9}.
- Spent (never counted; may be calibration rows): the ruling's list; v8e/v8e2 statistics (V8E_*, V8E2_*, EVC1–5, all
  calibration rows, every registered pattern on 0–4 and 9); EFFORT-TRACE; the v8e3 drafts' traces and curves (P1, SL1, H1
  components; G1R_pav; k_β partials; r(effort, pre)); this draft's pre-check rows. v8e2's value → ach (V8E_value_to_ach,
  −.06 to −.11) is PF2's relative: disclosed, and PF2's prediction is made knowing it.

## Re-test
One, pooled over 14–22, never with earlier runs, only if it could change the verdict: calibration held and replicated, falsifier
2 silent, no carried harm on 14–18, and the only miss is one counted test whose pooled 14–18 mean lies within a tenth of its
band's width of the band. Then 19–22 run; adopt only if that test's pooled 14–22 mean is in band. No-harm is not re-opened.

## Scope
K–12 sizes: PF (ages 10–15), RG, EF. CH1 is a distal adult outcome of Grade-12 value (wide band). PE1 and PE2 are first-year
university dropout, used at ages 9.5–10.5 as **transfer** (labelled; a pass or fail there is weaker evidence). TVET: direction
only (Powers & Watt 2021); workforce: prevalence only (PIAAC). Higher education, TVET and workforce otherwise **no evidence**;
no K–12 default is used. V8E4 with adolescence raises.

## Implementation plan (after review)
- `world.py`: `V8E4` (default 0; raises unless V8E2 = 1): motive a_V v̂; floor on τ; e_S β̂ in the response logit (attempt,
  answer_short, answer_kind, test_score); k_β absent; v8e3's two effort changes. No new stream. Switch-off reproduces v8e2 and
  base exactly (SLOW); checks: effort reads no β; rate and test effort read no π, incentive or β; the identity term has no main
  effects; e_S = 0 reproduces the V8E4 path without the term.
- `patterns.py`: `v8e4_stats()` computes CH1, CH2, PE1, PE2, PF2 (counted) and the reported rows, switch-independent so the base
  null has them; a weekly optional-attempt counter and per-day quit flags (bookkeeping, no draws).
- `a working note not in this repository`: base re-run 14–18 (both harness switches); V8E4 on 14–18 with its K14 rows; v8e2 arm on 14–18 (the
  second null); zero arms e_S = 0 (14–18) and any other near-null weight, w_B = 0 (14–17); RETEST gate for 19–22.
- Restatement: `v8e4_explore.py` against the implementation at the final constants, every reported row identical.
