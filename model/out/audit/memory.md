# Equation audit: the memory core (area lead: memory, 4 Nov 2026)

Scope: `decay_to` (forgetting form and floors), `KC_HALF` and the half-life at teaching (`BETA_LAMBDA`), the v7h
spacing rule (`SP_G2`, `SP_FAIL`, `HALF_MAX`), recognition's forgetting (`FAM_HALF_X`, `ROLE_FLOOR_FAM`) and
`FLOOR_FRAC`. Code is world.py as it stands (not edited). Nothing here was committed; no seed 32–41 was run; nothing
under the programme's private research folder was opened.

## 0. What the repository already holds (repo-memory, PROCESS §13 rule 8b; done by the lead from the session's repo-memory settings (not in this repository))

- **The general factor in memory.** PREREGISTRATION "What makes achievement correlate across subjects" (31 Oct): P2
  achievement r .833 base, .765 no spacing, .697 v7f rule; SP_FAIL = 1 gives .706 / .742 (seed 0, N full). Full
  `patterns.py` on seed 0 at SP_FAIL = 1: M3 1 → 0 (M3_pairs −.372 vs −.30 to −.03), P1 1 → 0, P11 1 → 0; H1, KP-c,
  NW-i, P9, RG1 0 → 1; P13 .163. The same section names the K7 conflict.
- **General factor trace** (PREREGISTRATION, 4 Nov; `out/GENERAL-FACTOR-TRACE.txt`, r5 stack, seeds 0–1, full size):
  near-pair test r .82 / .83 → .70 / .71 at SP_FAIL = 1; practice accuracy r .86–.88 under every arm.
- **M1 stub** (PREREGISTRATION "Next mechanism: the memory core"), **review** `reviews/2026-11-02-m1-review.md`
  (PROCEED WITH CHANGES, B1–B7, N1–N8), **stage 1 not run**, **stage 2 diagnosis** (`traces/m1_g3_drivers.py`: G3 is
  about three-quarters attainment read through value; memory constants' own G3 shifts within seed noise at N 500),
  **M1 on a decoupled value** (`out/M1V-EXPLORATION.txt`: on the v8f stack G3 stops binding, −.21 to −.24; memory ×1.5
  moves LA 1.12 → .88, P2 not at all, P8 below band, C4 and N2 lost). M1 is parked behind the value coupling (QUEUE
  4c-m3; work queue 126). a working note not in this repository line 74: "Separately for P2/M1: practice feedback (K7) as the sourced route to SP_FAIL."
- **Parsimony** (`out/PARSIMONY.md` rows 9, 10, 12): spacing is *needed* (G3, P13); forgetting is *unconstrained*;
  `space_off` moves P2_achievement −9.4 SD; v7f moves P13 −23.2 SD.
- **Sensitivity.** `sensitivity.py:29` puts SP_FAIL in SKIP: it has never been mapped (review N7). HALF_MAX is inert
  at ≥ 1000 (review N5). BETA_LAMBDA is P8's best memory mover (N3).
- **Literature.** H2 3.2 (Tatel & Ackerman: gain half-life 6.5 months for accuracy); H2 2.1 (Bahrick: floor scales
  with original learning); H2 2.4 / K15 3.4 (Semb & Ellis 1994: "no evidence for differential forgetting" by ability);
  K15 table (P13r, SU1–SU6; none ever computed: grep of patterns.py, targets.py, PREREGISTRATION, QUEUE and out/
  finds no SU1–SU6, P13r or differential-forgetting statistic); K7 §2.1, §2.4, §4.4, U4 (failure followed by the answer
  is at least a study; MCM ϵr = 9); K11 lines 185, 343, 364 ("no model here halves a trace on a failed retrieval").
- **In-model precedent.** The item layer already applies K7: v7k (`world.py:280`, `update_stability` 1339–1351,
  `FB_S` 1.0) and v7l (PREREGISTRATION 605–615) floor or restudy a failed attempt followed by feedback. The component
  layer (`space`, world.py 1079–1091) does the opposite. School practice in the model always shows the answer:
  `FAIL_LEARN` (world.py 225, 540, 1542) is the gain from "feedback still teaches".
- **Gaps.** No harness reads forgetting by ability, the gain–summer-loss relation, or loss as a share of the year's
  gain. No practice route without the answer exists in the model, so the no-feedback branch of K7 cannot be exercised.

## 1. Forgetting form: `decay_to` (world.py 1174–1189)

| | |
|---|---|
| Code | each component's gain above a floor shrinks by (1 + t_prev/h)/(1 + t_now/h), t = calendar days since last practice, h the component's half-life; floor = max(θ0, FLOOR_FRAC·peak); only while unused |
| Document | page/model.html 255: a term −φ_k θ_ik in the growth equation (linear in the whole level, always on, no floor, one rate per component) |
| Agree? | **document wrong** (it describes the v0–v3 flat decay that v4 removed, world.py 104) |

- **Rules out:** loss of the floor (permastore never decays); forgetting while in use ("intermittent performance
  opportunities slow decay", H2 3.2, supports this); relearning savings (a forgotten component regains at the ordinary
  rate; H2 5.3 Walsh et al. spacing-accelerated relearning, K15 3.5 "the simulator has no relearning bonus"); a
  learner forgetting trait (H2 2.11, 5.5 ask for one per material type; K15 3.4 says loss should differ through what
  was learned, not a trait).
- **Sourced?** Form: yes (H2 1.3 power law (1+bt)^−c with c = 1; H2 1.2 hyperbolic among the acceptable shapes; H2 2.1
  floor). FLOOR_FRAC .5: the floor scaling with peak is Bahrick's direction; the number has no source.
- **Patterns:** P13 (summer loss; K15 3.5 shows the 6.5-month hyperbola gives the NWEA share without a summer
  parameter), LA, P2, P7_level_ratio (no_forgetting [sealed] SD), LB_ratio_k ([sealed] SD).
- **Can its test fail?** P13 can (v7f moved it −23 SD). Nothing tests the floor's size or relearning.
- **Class:** form **sourced**; FLOOR_FRAC **plausible-unsourced**.

## 2. Half-life at teaching: KC_HALF · exp(BETA_LAMBDA (A − ENC_MID)) (world.py 1218, 836, 2096)

| | |
|---|---|
| Code | KC_HALF 195 calendar days; at a lesson the half-life is *overwritten* with KC_HALF·exp(1.0·(A − .3)), A = anchor strength; new_cycle resets to KC_HALF |
| Document | world.py 102–103, 119–120 agree; page/model.html has no half-life at all |
| Agree? | docstring agrees; **page document incomplete** |

- **Rules out:** a half-life depending on anything but anchors at teaching (prior study of the same component is
  overwritten: any spacing growth earned before its lesson is lost); per-learner forgetting rates.
- **Sourced?** KC_HALF 195 ≈ 6.4 months is Tatel & Ackerman's accuracy value (H2 3.2), but that source measures the
  *effective* half-life of a gain under non-use, which in the model is KC_HALF·exp(BETA_LAMBDA(A−ENC_MID))·Π(spacing
  multipliers), not KC_HALF (review B5). BETA_LAMBDA = 1 and the exponential in A: no source (consolidation by prior
  knowledge, H2 4.x and K11, gives the direction only).
- **Measured here** (trace, §6): at the summer the median half-life of maths components is **19.6 days** (p10 0.4,
  p90 129; 96% below KC_HALF) on the r5 stack, seed 0, because 55% of new-day retrievals fail and each failure
  multiplies the half-life by .85. The model forgets at about a tenth of the sourced 6.5 months; P13 stays in band only
  because the floor (FLOOR_FRAC·peak) caps the loss. This is review B5's question answered: the effective half-life is
  not within H2's range, and the reason is §4.
- **Patterns:** P8_pre_post (BETA_LAMBDA ×[sealed]: −[sealed], the largest memory mover; review §3), P13, LA.
- **Class:** KC_HALF **sourced but applied to the wrong quantity**; BETA_LAMBDA **plausible-unsourced**.

## 3. Spacing gain: half ← min(HALF_MAX, half·(1 + SP_G2 (1 − R))), R = 1/(1 + gap/half) (world.py 1089–1091)

| | |
|---|---|
| Code | first retrieval of a component on a new calendar day; SP_G2 2.0; cap 2000 days |
| Document | world.py 333–335 agrees; theory.md 264 ("loss .06 SD") reports a number from before P13's correction (base now .176 ± .005 full size, review §4) |
| Agree? | docstring agrees; **theory.md out of date** |

- **Rules out:** saturation with the existing half-life (FSRS's S^−s term, H2 5.9: "saturates as S grows"; here only the
  cap, inert ≥ 1000 days); a within-day effect (by design, Cepeda 2008); a gain from a study that is not a retrieval.
- **Sourced?** Form: yes (H2 5.9 FSRS, 4.10–4.11 Pyc & Rawson: the gain grows as R falls). SP_G2 = 2: no source (FSRS
  parameters are flashcard fits; K11). HALF_MAX: none, and inert (review N5).
- **Patterns:** G3 and P13 (spacing *needed*, PARSIMONY row 10), P2 (space_off −9.4 SD), LA, P8.
- **Can its test fail?** P13 and G3 yes. SP1 is a grain mismatch (STATUS 33): no component-level spacing test exists.
- **Class:** form **sourced**; SP_G2 and HALF_MAX **plausible-unsourced**.

## 4. Failure shrink: half ← half · SP_FAIL on a failed new-day retrieval (world.py 1091; SP_FAIL .85, 565)

| | |
|---|---|
| Code | every failed first-of-day retrieval of a component multiplies its half-life by .85; the attempt still gains FAIL_LEARN·G_PRACTICE because the answer is shown (1542) |
| Document | world.py 335 states it; page documents nothing |
| Agree? | docstring agrees; **page silent** |

- **What it does.** Success probability rises with general ability and with the domain's level, so able learners'
  half-lives grow in every subject and weak learners' shrink in every subject: one memory-durability factor shared by
  all domains (PREREGISTRATION 31 Oct). It is the largest identified source of P2's excess (.82 → .70 at SP_FAIL = 1).
- **Rules out:** a failure followed by the answer acting as a study (K7 §2.4: with feedback, testing beats restudy
  *most* at ≤ 50% initial success, g .99 vs .40 above 75%; Kornell et al. 2009, +10–12 points over equal-time study;
  Pashler, Zarow & Triplett 2003, spacing helps "even for items that elicited errors"); equal proportional forgetting
  across ability (Semb & Ellis 1994, K15 3.4).
- **Sourced?** **No source, and the sources contradict it.** K11 185, 343, 364: no model halves or shortens a trace on
  a failed retrieval followed by the answer; ACT-R treats failure + study as one encoding; MCM gives it ϵ = 1 against
  ϵr = 9 for success. The model's own item layer (v7k, v7l) already follows K7; the component layer contradicts it.
- **Patterns:** P2_achievement (calibration only: read 31 Oct, 4 Nov), DC rows through the general factor, M3, P1,
  P11 (lost at SP_FAIL = 1 on seed 0), G3 through attainment spread, P13 (.163 at SP_FAIL = 1, in band).
- **Can its test fail?** Never tested: in `sensitivity.SKIP`; no harness reads forgetting by ability.
- **Class: known-wrong** (contradicted by K7 and K11, and by the model's own item layer).

## 5. Recognition forgetting: FAM_HALF_X·half, floor min(FLOOR_FRAC·ROLE_FLOOR_FAM, 1)·fam_peak (world.py 1185–1188)

| | |
|---|---|
| Code | familiarity decays on the same hyperbola with 3× the half-life; floor .5 of its peak |
| Document | world.py 220–222 agrees; page silent |

- **Rules out:** recognition decaying faster than recall for any component; a recognition floor independent of
  recall's (they share FLOOR_FRAC); a corner (FLOOR_FRAC·ROLE_FLOOR_FAM ≥ 1) where recognition never decays (N4).
- **Sourced?** Direction: Semb & Ellis ("Recognition tasks are retained at higher levels than recall tasks"). The 3
  and the shared floor: no source.
- **Patterns:** LA (FAM_HALF_X ×1.5 moved G3 +.013/+.027, m1_g3 trace), LB_ratio, H1_bottom, P8 (×1.5: −.013).
- **Class: plausible-unsourced** (direction sourced).

## 6. Trace for this audit (rule 8 feasibility; spent seeds 0–1, N 500, ≤ 6 runs, 2 processes)

Script: a working copy (scratch;
replaces `W.space` in memory, world.py untouched; the orchestrator may commit it as `traces/m1f_trace.py`). Stack: the
r5 decoupled value (V8E2, V8E4, VALUE_UNITS, V8E5, V8F, V8F_BV 0, V8F_BI .25), as the general-factor trace. Reads only
calibration and feasibility rows; **the stub's counted tests (DF1, SU5, P13r) were not computed.**

| Arm | median half-life at summer, days (s0 / s1) | p10–p90 (s0) | share below KC_HALF (s0 / s1) | failed share of new-day retrievals | P13_summer_loss | P2_achievement |
|---|---|---|---|---|---|---|
| r5 stack | 19.6 / 12.6 | 0.4–129 | .964 / .991 | .548 / .571 | .201 / .207 | .860 / .816 |
| + SP_FAIL = 1 | 329 / 317 | 212–518 | .057 / .053 | .395 / .408 | .187 / .237 | .794 / .776 |
| + M1F (EPS_F .15) | 352 / 340 | 237–534 | .013 / .017 | .389 / .406 | .193 / .199 | .790 / .806 |

- **The failure shrink collapses memory.** With 55–57% of new-day retrievals failing, ×.85 per failure drives the
  median half-life from 195 days at teaching to 13–20 days by the summer; 1 in 10 components has a half-life under a
  day. H2's 6.5 months (accuracy) is reached only without the shrink (317–352 days, ≈ 10.5–11.6 months, between H2's
  accuracy and mixed-measure values; spacing successes are meant to lengthen it).
- **P13 does not see it** (.19–.24 in every arm): summer loss is set by the floor, FLOOR_FRAC·peak. That is why an
  18-fold error in forgetting speed sat in band.
- **The cap is never reached** (share at HALF_MAX 0 in every arm): HALF_MAX is inert here too (N5).
- **P2** moves −.04 on average under either change at N 500, inside seed noise (.029); the full-size shift under
  SP_FAIL = 1 is −.12 (GENERAL-FACTOR-TRACE). Calibration only.
- **Almost all of M1F's effect is removing the shrink;** its study term adds about 7% to the half-life.
- **The trace ran the rule before the adversary's encoding mask (§8):** zero-gain failures (bottom-out hints) got
  EPS_F there. They are a small share of attempts and the EPS_F term itself is small, so the numbers stand as
  feasibility; the confirmation runs the masked rule.

## 7. STUB DRAFT (not in [PREREGISTRATION.md](../../PREREGISTRATION.md)): M1F, a failed retrieval followed by the answer acts as a study

**Status:** draft for the orchestrator; not in [PREREGISTRATION.md](../../PREREGISTRATION.md); nothing implemented; the counted tests have never
been computed. Adversary objections and responses are in §8.

**Why** (PROCESS §13 class: *known-wrong form*, with a *surplus* constant). SP_FAIL has no source and K7, K11 and the
model's own item layer contradict it (§4). It builds a memory-durability factor shared by all subjects (P2 .82 → .70
at SP_FAIL = 1, full size), and it collapses the effective half-life to a median of about 20 days against H2's 6.5
months (§6). Every school-practice attempt in the model shows the answer (FAIL_LEARN), so the case K7 describes, a
failure followed by the answer, is the only failure the component layer ever sees.

**Change** (flag `M1F`, default 0, byte-identical when off; one line in `space()`, world.py 1091; nothing new drawn):

half ← min(HALF_MAX, half · (1 + SP_G2 (1 − R)))            after a successful new-day retrieval (unchanged)
half ← min(HALF_MAX, half · (1 + SP_G2 · EPS_F · (1 − R)))   after a failed one, the answer then shown (was · SP_FAIL)

- **EPS_F = (1 + π ρ) / ϵr = 1.35 / 9 = .15, fixed, not fitted.** ϵr = 9 is MCM's success-to-study weight (Mozer et al.
  2009, K7 §4.4; hand-tuned to one experiment); π = .35, ρ = 1 are the potentiation and relatedness already adopted in
  v7l for meaningful school material (K7 U4; PREREGISTRATION 605–615). So a failure followed by the answer is a slightly
  potentiated study, a ninth of a success at most; the gain grows with what was lost since the last encoding (1 − R),
  as Pashler et al. 2003 and K7 §4.4 require ("with feedback, failures are not wasted").
- **Only an attempt that encoded something grows the half-life** (adversary §1): the failure branch applies where the
  attempt's gain was positive; where it was zero (a bottom-out hint, `gen` 0 at world.py 1538) the multiplier is 1,
  neither shrink nor growth. `space()` then takes the attempt's gain mask as an argument.
- **SP_FAIL is retired under the flag** (constant count unchanged: EPS_F in, SP_FAIL out).
- **Without the answer** (no feedback, or a verdict only) K7 §2.1/2.4 and K11 364 give ϵ = 0: the half-life is left
  unchanged. The model has no such practice route, so this branch is written but inert; stated so nobody reads it as
  tested.
- **Rule 7 (one number?).** EPS_F is a function of feedback type (answer: .15; verdict or none: 0) and relatedness ρ.
  The model has one feedback type and one kind of material (meaningful school components, ρ = 1), so one value. If an
  arbitrary-pair or no-feedback route is added, EPS_F becomes that function, not a refit.
- **Disclosed edge.** A gaming attempt (bottom-out hint, `behav == 1`) has zero gain, so under the encoding mask it
  keeps its half-life (it shrank by .85 before). That is still a change to the gaming path G3 reads.
- **Size of EPS_F: plausible-unsourced.** The direction is sourced (K7 §2.4: with feedback a failed attempt is at least
  a restudy; K11: nothing shortens the trace). The value is a translation of MCM's 9 : 1 *update weight* into a
  half-life multiplier on SP_G2's gap function, which no source establishes (adversary §2). It is fixed before any run
  and bracketed by the report-only arms below; the trace shows the bracket's ends differ little (EPS_F 0: 329 / 317
  days; .15: 352 / 340).
- **Decomposition the trace makes visible.** SP_FAIL = 1 alone (no shrink, no growth) gives a median half-life of 329
  days and P2 .794 (seed 0); M1F gives 352 and .790. Almost all of the effect is removing the shrink; EPS_F's study term
  adds about 7% to the half-life. So the sourced claim the stub rests on is K11's "no model shortens a trace on a failed
  retrieval followed by the answer"; EPS_F's size (1/9 to 1) is weakly constrained and barely matters to the statistics
  below. Report-only arms at confirmation: EPS_F = 0 (pure no-shrink), 1/9 (MCM unpotentiated) and 1 (ACT-R treats
  failure + study like success). None is selected by its result.

**Candidate stack and comparator.** The r5 decoupled value (V8E2, V8E4, VALUE_UNITS, V8E5, V8F, V8F_BV 0, V8F_BI .25),
because on base-s2 G3 reads attainment through value and cannot discriminate memory forms (M1 stage 2 diagnosis). If
r5 is not adopted, the stub is re-based on base-s2 with B2's guard and is expected to fail it; that is not run until
the beliefs lead's r5 decision. Harness flags HARNESS_1101 and HARNESS_1101B on, as in base-s2 (review B4).
Comparator for harm: the same stack without M1F, full size, spent seeds 0–4.

**Calibration (labelled so; nothing fitted, because EPS_F is fixed):** P2_achievement. Read on 31 Oct and 4 Nov, so it
is calibration only. Prediction (rule 8b, under the exact rule): N 500 shift −.070 / −.010 on seeds 0 / 1 (mean −.040; SP_FAIL = 1 alone −.066 / −.040), against an N 500 seed SD of
.029 (review §1), so the N 500 trace shows the direction and not the size;
at full size the comparator's .82 should fall to about .70–.75 (SP_FAIL = 1 gave .70 / .71). **Stop rule:** if the
full-size three-seed shift is smaller than .04, the general-factor route is not memory's and the stub stops.

**Counted tests** (PROCESS §10: none was computed in the M1 explorations, the general-factor trace, the parsimony
ablations or this audit's trace; grep of patterns.py, targets.py, PREREGISTRATION, QUEUE and out/ finds none). Each is
a new harness statistic in patterns.py behind a report flag, computed on the comparator and the candidate on unspent
seeds the orchestrator assigns (37–41 are unspent per the M1 review; this lead touched none of 32–41):
1. **DF1, forgetting does not differ by ability** (Semb & Ellis 1994, K15 3.4, H2 2.4: "while higher ability students
   learn and remember more than lower ability students, there is no evidence for differential forgetting").
   Statistic: per learner, the share of the latent maths gain above the floor retained over the summer
   (Σ_k (θ_after − floor) / Σ_k (θ_before − floor), components with θ_before > floor), correlated with the learner's
   **latent** start-of-year-1 maths level (mean θ, no test noise, so attenuation cannot help it pass; adversary §3).
   Reported beside it, not counted: the floor-inclusive share (Σ θ_after / Σ θ_before) and absolute loss by thirds of
   start level, so a pass on the above-floor ratio while absolute forgetting differs by ability is visible. **Pass:** |r| ≤ .15 for M1F, and |r| smaller than the comparator's, pooled over the five seeds.
   **Disconfirming:** |r| > .15, or not smaller than the comparator's. The .15 is a judgement, not a source (the review
   reports no correlation), so it goes to a blind target review (§13 "wrong target") before registration.
   Mechanism prediction: under SP_FAIL, able learners' half-lives grow and weak learners' shrink, so the comparator's r
   should be positive; under M1F, half-life depends on success only through the ninefold success weight.
2. **SU5, the year's gain predicts summer loss** (K15 1.6, Kuhfeld 2019: prior-year gain explains R² .22–.39; band
   −.30 to −.65 on observed scores sharing the spring sitting). Statistic: r(year-1 gain on form 1301 from day 0 to the
   summer, summer change on the same form), as the source computed it. Because the shared spring sitting makes this
   negative by measurement error alone (K15 1.6; adversary §3), the same r on expected (true) scores is computed too.
   **Pass:** observed r inside −.30 to −.65 **and** true-score r < 0, for M1F. **Disconfirming:** either fails.
   Direction under M1F: loss proportional to recent gain (H2 2.11 verdict), not shielded by ability-built durability.
3. **P13r** (K15: summer loss ÷ the year's gain, .05–.35) is a **guard, not a test**: P13 hardly moves in the trace
   (.201 → .193), so P13r cannot discriminate the change.

**Guards** (standing harm rule on the comparator; review B2 made hard filters):
- P13_summer_loss in band (.05–.35); trace .193 / .199 (comparator .201 / .207), so it can fire only if the full size differs.
- G3_value in band and its shift toward −.35 ≤ 2 comparator SDs (B2). On the r5 stack it sits mid-band under memory
  changes (M1V), so it can fire but is not expected to.
- M3_pairs, P1 and P11, lost at SP_FAIL = 1 on seed 0 (31 Oct): the likeliest harms, judged as usual and able to block.
- LA_diff, P7_level_ratio, LB_ratio_k, P8_pre_post: M1F moves toward the no-forgetting regime, which pushed P7, LB
  further out (PARSIMONY row 12) and P8 below band (M1V). Reported with N2's unsafe statistics (N2_bottom, G3_pap,
  P1_share).

**Rule 8 feasibility.** (a) No calibration row is fitted, so no grid to reach. (b) The prediction for the calibration
row is computed under the exact rule (trace, §6). The counted tests' predictions are reasoned, not computed, on
purpose: computing them on spent seeds in the exploration that shapes this stub would make them uncountable (§10).
(c) Each guard can fire on the comparator: all are carried patterns with bands; M3, P1 and P11 are carried by the
comparator family and were lost under SP_FAIL = 1.

**The M1 review's blocking items:** B1 (wind-tunnel visibility): no emulator is used; full `patterns.py` at full size.
B2: guards are hard filters, as above. B3 (log/linear): no search. B4: flags, stack, harness and comparator pinned
above. B5: the effective half-life is reported (median 19.6 → 352 days at the summer, seed 0; H2: 6.5 months for
accuracy, 13 for mixed measures); KC_HALF is untouched and has no exemption. B6: the counted tests are new and unread.
B7: no gate; the stop rule above replaces it. N3: BETA_LAMBDA is held (one mechanism at a time, §13 rule 6). N7:
SP_FAIL's first evidence is this trace.

**What this stub does not fix:** FLOOR_FRAC (sets P13; plausible-unsourced), SP_G2's missing saturation (H2 5.9),
the page document's decay term (page/model.html 255: correct it to the code), relearning savings (K15 3.5), and DC far
rows on grades (beliefs).


## 8. Cross-model adversary (`reviews/2026-11-03-adversary-memory-stub.md`, openai/gpt-6-sol) and responses

Each objection checked against world.py before acting.

| Objection | Check | Response |
|---|---|---|
| §1 `space()` uses correctness `y`, not `via_recall` (1539–1541): an MC success by recognition gets the full retrieval gain | confirmed: `yr = y[is_short][r]` (1553) | **A second defect in the same line, not fixed here** (one change at a time, §13 rule 6). K7 U7 says a recognition or guessed success followed by the answer is a study. Recorded as the next memory stub (success = recall; anything else with the answer = study), with LA and LB as its patterns. |
| §1 a bottom-out hint has `gen` 0 but would get EPS_F | confirmed (1538, 1546) | **Accepted:** the failure branch requires a positive gain; otherwise multiplier 1 (§7). |
| §2 EPS_F's translation from MCM is not established; SP_G2·EPS_F is what is identified | true | **Accepted in part:** EPS_F's size is relabelled plausible-unsourced; the stub's sourced content is "no shrink, a non-negative study term". The primary value stays .15, fixed in advance, because K7 §2.4 puts failure + answer at least at a restudy (> 0); EPS_F 0, 1/9 and 1 are report-only, never selected by result. |
| §2 success still selects the larger multiplier, so ability-linked durability remains | true by construction | Not a defect: Semb & Ellis is the test of how much remains (DF1). If DF1 fails, the success weight itself is the next question. |
| §2 the floor masks forgetting speed; P13 passing is not a match to 6.5 months | agreed; the audit says so (§2, §6) | P13 and P13r are guards only; the floor (FLOOR_FRAC) is flagged as the next audit item for summer. |
| §3 DF1 removes the floor and can pass through test noise | partly: the predictor was a noisy test | **Accepted:** predictor is latent start level; floor-inclusive share and absolute loss by thirds reported beside it. |
| §3 SU5 is negative by shared spring error alone | true (K15 1.6 says the same) | **Accepted:** the pass also needs the true-score r < 0. |
| §4 settle with item-level longitudinal retention by outcome (success / failure + answer / failure alone) | the literature has no study crossing feedback with gap at long delays (K7 §4.4); registered corpora that might approach it at skill grain, not checked here: `assist2012` / `assist-longitudinal` (answers after errors) and `duolingo-hlr` (lags and outcomes) in `data/data-sources.json` | **A data question for the orchestrator** (rule 8b first): later accuracy on a skill after a failed-with-answer vs a successful first attempt, matched on lag and prior. Until then the stub's tests are what the committed literature can size. |

## 9. DF1 blind target review (4 Nov 2026; reviews/2026-11-04-df1-blind-target-review.md): REPORT-ONLY

- **The sources do not show "no correlation".** Semb & Ellis's "no differential forgetting" rests on fast vs slow
  learners brought to equal initial learning (Underwood 1954; Shuell & Keppel 1970; Gentile 1982, 1995), where absolute
  and proportional loss coincide.
- **Unequated, faster learners retain more:** Kyllonen & Tirre, N 710, r ≈ .37; Zerr 2018. Equal absolute curves
  imply higher proportional retention for whoever learned more, and Loftus 1985 shows a scale change reverses the
  reading.
- **No two-sided bound is supported.** The sources span r ≈ 0 to +.4 and none is negative.
- **The above-floor share is not a fair analogue** (learners are not equated). The equated version is a code check of
  `decay_to`, not a test.
- **Consequence for M1F:** DF1 becomes report-only, and M1F's counted test rests on SU5, still to be checked the same
  way, and on the guards.

## 10. SU5 blind target review (4 Nov 2026; reviews/2026-11-04-su5-blind-target-review.md)

- **Sources.**
  - Kuhfeld 2019: prior fall-to-spring gain explains 22–39% of the summer change, mixing reading and maths, K–6, on
    observed MAP scores sharing the spring sitting. Its time adjustment may itself induce a negative correlation.
  - The one error-corrected estimate, von Hippel, Workman & Downey 2018 (ECLS-K): true child-level maths r −.37, −.50,
    −.39 at ages 5–7.
  - The artefacts alone could give ≈ −.2 to −.4.
- **Verdict:**
  - Observed band: REPORT-ONLY, shown beside the true r and the predicted artefact.
  - Counted: the true-score r on the latent maths level, band −.20 to −.65 (−.20 is a judgement; the lower edge comes
    from von Hippel et al.).
  - Guard: observed r more negative than true r.
- **M1F's counted test is therefore:** SU5-true, r(latent year gain, latent summer change) in −.20 to −.65, plus the
  guards. DF1 is report-only (§9).

## 11. Rule 8 on M1F's counted test (4 Nov 2026): the summer has no variation of its own

SU5_true_r is −.947 (base) and −.940 (r5) on the comparator, −.993 / −.989 under M1F, against −.65 to −.20. K15's spread
patterns on the base: SU1 .189 (.20–.35), SU2 0 (.10–.30), SU3 .716 (1.5–2.5), P13r .216 (.05–.35). Pure decay above a
floor makes summer change a near-fixed multiple of the year's gain, so the correlation is near −1 and no learner gains.
M1F lengthens half-lives and shrinks the summer spread further (SU1 .072, SU3 .281). The missing mechanism is K15's
`summer_use`; M1F is re-staged after it (PREREGISTRATION "Stub M1F", rule 8 result).

## 12. Corrected measure (4 Nov 2026): M1F makes memory too durable, not too gain-tied

On the expected score (fixed helper), r5 SU5_true_r −.762, r5 + M1F −.030 (band −.65 to −.20); SU1 .190 → .091, P13r .167
→ .063. §11's reading (near −1, a missing summer mechanism) rested on mean θ and is withdrawn. Under M1F the half-life
grows unchecked (SP_G2 has no saturation, H2 5.9; median 352 days at the summer against 6.5 months), so summer loss
nearly vanishes. SP_FAIL was offsetting that. Next memory candidate: no shrink plus a saturating success gain, one stub.

## 13. Saturation does not fix M1F; the half-life does (4 Nov 2026; traces/m1s_grid.py, traces/m1_halflife_sweep.py)

r5, spent seeds 0 / 1, N 500, expected score on form 1301. SU5 band −.65 to −.20.

| Arm | median half at summer (days) | SU5_true_r | SU1 | P13r | loss (SD) |
|---|---|---|---|---|---|
| comparator (SP_FAIL shrink) | 19.6 / 12.6 | −.762 / −.825 | .190 / .189 | .167 / .172 | .244 / .245 |
| M1F | 351 / 337 | −.030 / −.002 | .091 / .101 | .063 / .069 | .207 / .234 |
| M1F + M1S s .17 | 345 / 330 | −.050 / −.074 | .090 / .102 | .063 / .072 | |
| M1F + M1S s .5 | 331 / 318 | −.084 / −.068 | .089 / .100 | .068 / .075 | |
| M1F + M1S s 1 | 317 / 309 | −.190 / −.162 | .101 / .104 | .072 / .078 | |
| M1F + M1S s 2 | 297 / 291 | −.186 / −.234 | .107 / .106 | .079 / .084 | |
| M1F, no growth, half 20 | 15.6 / 15.6 | −.838 / −.854 | .198 / .211 | .223 / .237 | .325 / .322 |
| M1F, no growth, half 50 | 40 / 40 | −.812 / −.824 | .224 / .222 | .226 / .236 | .442 / .446 |
| M1F, no growth, half 100 | 81 / 81 | −.758 / −.747 | .215 / .202 | .202 / .205 | .489 / .483 |
| M1F, no growth, half 198 | 162 / 162 | **−.570 / −.576** | .165 / .167 | .150 / .154 | .450 / .458 |

- **Saturation is the wrong lever:** every half-life starts at KC_HALF 195 and, without the shrink, only grows, so a
  slower growth cannot bring the median below 195; even s = 2 leaves it near 300 days and SU5 at the band's edge.
- **The sourced half-life reaches SU5.** With the half-life held near 6.5 months (H2 3.2), SU5 is −.57 / −.58, inside
  the band on both seeds, and P13r is inside its band. SU1 sits just below (.165) and SU3 is the P8b fan (.58).
- **Risk for P13:** the expected-score loss is .45 SD at 162 days, above P13's .05–.35 (P13 is read on one sitting;
  to be checked in the harness).
- **So the next stub is M1F with SP_G2 calibrated** (SP_G2 is plausible-unsourced, memory.md §3) to the sourced
  effective half-life at the summer (≈ 198 calendar days, H2 3.2), keeping the spacing gain's form (sourced) at a
  smaller size; SU5_true_r counted; P13, G3, P2 and the spacing patterns as guards. Rule 8 grid on SP_G2 next.

## 14. Scale and the source's half-life (4 Nov 2026; reviews/2026-11-04-memory-ordering-pre-escalation.md; traces/m1_scale_check.py)

r5, spent seeds 0 / 1, N 500, expected scores (per-sitting streams).

| | year gain ÷ spring SD, form 1301 (5 comps) | same, all 8 comps | day-0 SD | `half` median | days until half the gain is lost (source's definition) |
|---|---|---|---|---|---|
| r5 comparator | 1.46 / 1.42 | 1.35 / 1.28 | .044 / .049 | 19.6 / 12.6 | never |
| M1G | 3.04 / 3.01 | 2.89 / 2.83 | .044 / .049 | 199 / 196 | 1,679 / 1,700 |

- **Form coverage is not the issue** (cumulative form ≈ the same). **The scale is:** every learner starts the year near
  zero on its material (day-0 SD .04), so the spring SD holds no spread from earlier years; NWEA's does. Every
  statistic in spring-SD units (P13, the year gain, SU1) is therefore not commensurable with cumulative-test sources.
  That is a blind target review of P13's denominator (the review's first check), not a model change.
- **The floor blocks the source's half-life.** With θ0 ≈ 0 and FLOOR_FRAC .5 the floor is ≈ half the peak, so the
  model can never lose half its gain (comparator: never; M1G: 4.6 years). Tatel & Ackerman's 6.5 months (lab skills,
  abstract-level read) is unreachable at any `half`; calibrating `half` to it (Stub M1G) compared different quantities.
  H2 R1 layer 3 (school knowledge: 67–75% retained at 1 year, ≈ 50% at 2) is the reachable sourced row: the retention
  trace (traces/m1_retention.py) computes it for the comparator and M1F over SP_G2.

## 15. Retention of the year's gain (4 Nov 2026; traces/m1_retention.py, spent seeds 0 / 1)

Share of the year-1 maths gain over θ0 (5 taught components) retained after t days of non-use from the summer's start.
H2 R1 layer 3 (school knowledge): 67–75% at 1 year, ≈ 50% at 2.

| Arm | 84 d | 365 d | 730 d | 1825 d | floor share |
|---|---|---|---|---|---|
| r5 comparator | .763 / .755 | .632 / .650 | .592 / .621 | .562 / .600 | .513 / .556 |
| M1F, SP_G2 2 | .897 / .894 | **.725 / .721** | .632 / .628 | .536 / .534 | .422 / .423 |
| M1F, SP_G2 .35 | .836 / .835 | .640 / .639 | .561 / .561 | .496 / .496 | .424 / .426 |
| M1F, SP_G2 .1 | .819 / .819 | .623 / .624 | .551 / .551 | .492 / .493 | .428 / .429 |
| M1F, SP_G2 0 | .811 / – | .616 / – | .546 / – | .490 / – | .429 / – |

- Only M1F at the current SP_G2 meets the 1-year row; no arm reaches ≈ 50% at 2 years (the floor holds 42–56% of the
  gain). The rows barely discriminate: the floor sets the long run.
- **SU5 is not commensurable either.** With the day-0 spread near zero (§14), the year's gain is nearly the spring
  level, so SU5 here is close to r(spring level, summer change), which K15 declined to register (sign does not
  replicate: +.37, −.03). The memory line's counted test and P13's denominator both rest on the fresh-start scale. Blind
  target review of P13, P13r, SU1, SU3, SU5 and the half-life row on this instrument: in progress.

## 16. The memory arms on the second-summer instrument (4 Nov 2026; traces/summer2_instrument.py, spent seeds 0 / 1, N 500)

Expected scores on a cumulative form (all 8 maths components); year 2's gain from its start (after summer 1) to its
end; summer 2 on a branch. Prior-to-gain variance 2.5–2.9 in every arm (sources ≈ 3.5); gain SD ÷ spring SD .40–.43
(NWEA .39–.46). The instrument is near the sources'.

| Arm | SU5_true_r (−.65 to −.20) | r(spring, change) | SU1r (.50–.80) | SU3 (1.5–2.5) | P13r (.05–.35) | P13 |
|---|---|---|---|---|---|---|
| r5 (SP_FAIL) | −.768 / −.815 | −.717 / −.753 | .253 / .265 | .824 / .863 | .232 / .235 | .141 / .139 |
| M1F | +.153 / +.140 | +.319 / +.375 | .131 / .148 | .427 / .482 | .087 / .099 | .114 / .131 |
| M1G (SP_G2 .35) | **−.258 / −.284** | −.128 / −.162 | .197 / .210 | .640 / .683 | .208 / .228 | .245 / .253 |

- **On a readable instrument only M1G is inside SU5's band** (both seeds); the comparator is too gain-tied and M1F has
  the wrong sign. M1G's P13 on this instrument (.25) is inside .05–.35, where on the first summer it was .40 / .36.
- **SU1r and SU3 fail in every arm**: summer change is too uniform relative to the year's gain. That is the missing
  summer variation (K15's summer use), not memory.
- Caveats: spent seeds; M1G's SP_G2 was calibrated to a half-life whose source definition the floor makes unreachable
  (§14); M1G's first-summer guard losses (M3, AT3, N2) are not re-read here.
- **Next for the memory line (under B):** move the summer statistics to the second summer in the harness (report-only
  keys first), re-run M1G's guards there, and re-derive SP_G2's calibration from the layer-3 retention row (§15).
