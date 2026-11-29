# c4f design note: answers in one sitting share a procedure state (+ FRAG), calibrated on ES1, C4 held out

Date 2026-11-01. Status: **design only**. Nothing implemented. One diagnostic was run on spent seeds 0–1 (ES1, a
calibration row, only; §2); no C4, EE, KP, TK, LA, P1, H1, SL1 or RG statistic was computed. Follows PREREGISTRATION
"c4e (FRAG): calibration row unreached". Sizes pending from K44 (agent, in flight).

## 1. Problem

On near-identical trap pairs the base gives inconsistent pairs LA .10, HA .28 (S&P 2013: .21, .11), so ES1_gap is −.18
and FRAG could not make it positive. In `answer_kind` right/wrong is an independent draw per item from
q = kn(1 − SLIP) + (1 − kn)·logistic(η). A learner with q ≈ .5–.7 disagrees with themselves on two near-identical items
40–50% of the time. Real learners apply one procedure to near-identical items in a sitting (correct or buggy), varying
it mainly across occasions (overlapping waves; K41 §1).

## 2. Diagnostic (spent seeds 0–1, full size; `traces/es1_decomposition.py`)

Expected inconsistency computed from the end-of-year-2 state (no draws), seed 0 (seed 1 alike):

| by pre third | bottom | middle | top |
|---|---|---|---|
| inconsistent pairs, base | .092 | .280 | .265 |
| … with the known state drawn once per sitting | .091 | .278 | .263 |
| P(known state) on these items | .001 | .007 | .106 |
| q in the not-known state | .095 | .357 | .715 |
| both items fired (misconception, consistent) | .50 | .31 | .15 |
| exactly one fired | 0 | 0 | 0 |

Seed 1: base LA .093 / HA .304; shared known state .091 / .299. **Sharing the known state does nothing**: almost no one
is in it on misconception trap items at the end of year 2. All of the excess is the per-item coin flip in the not-known
state. The bottom third is consistent because half its pairs are double fires.

## 3. Mechanism (switch `PSTATE`, one constant ρ_P ∈ [0, 1], natural zero 0)

In a sitting with no learning between items (`answer_kind`), each learner × component has a sitting-level normal z
(`pstate_rng`, own stream keyed by seed, day and a per-harness sitting token). The right/wrong uniform for item i is
u_i = Φ(ρ_P z + √(1 − ρ_P²) e_i), e_i = Φ⁻¹(the uniform drawn now). Then P(right) = q_i exactly, for every item, and
two items' answers are tied by a Gaussian copula with latent correlation ρ_P². At ρ_P = 0 the draw is the base's
(bit-identical: the transform is skipped). This is the testlet/local-dependence form: the sitting's procedure state
is shared, the item's own noise is not. A re-answer after feedback (HC1) opens a new sitting (feedback is learning).
Out of scope, disclosed: `attempt` (learning between attempts) and `test_score` (within-component sharing raises test
reliability, a calibration input; report-only check first, §6).

## 4. Candidate c4f = PSTATE + FRAG: calibration and held-out test

FRAG's recorded verdict stands (NOT REGISTERED on the independent-draw process). c4f is a new candidate: PSTATE
changes the process FRAG acts on. Disclosed: PSTATE was found while diagnosing FRAG's failure.
Calibration (spent seeds 0–4, full size), two rows for two constants, rule fixed in the stub before any PSTATE run:
**ES1_HA** (S&P .11; band from K41 §1.1's SE, to derive in the stub) sets ρ_P, unless K44 sizes the dependence from an
independent source, in which case ρ_P is held at that size and ES1_HA becomes a calibration check; **ES1_gap** (.10,
.019–.181) sets FRAG_H by the c4e rule (smallest H on the rising branch). Counted, held out: C4 as in an earlier commit (base
null-first; the decoupled-value arm `c4f-dv`), calibration replication, no-harm on every carried pattern.
Toy expectation (derived, not run): at q ≈ .7, inconsistency .11–.15 needs latent correlation ≈ .8–.9 (ρ_P ≈ .9).
A size that large is plausible for near-identical items (same procedure) and implausible for ordinary testlets
(residual correlations ≈ .1–.3); K44 should say which applies.

## 5. Predicted moved list (statistics built from a learner's joint answers in `answer_kind` harnesses)

From `patterns.py`: ES1–ES3; **KP-b** and **KP-c** (`density` over a learner's five answers: states become purer);
**KP-g** (`KPg_gap`: within-pair agreement rises); **RF1** (`d_on` divides by the SD of per-learner accuracy, which
rises); **HC1** only through the sitting token. Unchanged in expectation (cohort means of single answers): KPa_diff,
EE1–EE3 (grouped by θ), TK, LA. C4 is unaffected by PSTATE (it reads `attempt`), so C4 moves only through FRAG.

## 6. Risks and checks

- ρ_P is the component's sitting-level dependence for all its items, not only near-identical ones; if K44 shows
  dependence falls with item dissimilarity, PSTATE needs an item-similarity factor (not proposed now).
- KP-b is carried and vetoes; PSTATE moves its densities. Its harness mismatch (K24) stays; it is not demoted (PROCESS
  §10: corrections prompted by a candidate do not serve it).
- If the gap is ≥ .10 at FRAG_H 0 once ρ_P is set, the stub's edge rule applies (FRAG not registered; c4f = PSTATE
  alone) and C4 then waits for misconception variety (K43).
- Checks: PSTATE 0 bit-identical; P(right) per item unchanged (Monte Carlo); pair agreement at ρ_P = 1 equals
  1 − |q₁ − q₂|; independence across components and sittings; mutants (z per item, z shared across components, ρ ignored).
