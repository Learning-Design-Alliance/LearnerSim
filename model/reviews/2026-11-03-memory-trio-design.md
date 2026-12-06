# Memory trio: floor, half-life and the failure rule as one design (design note, PROCESS 21; QUEUE "Retention floor", "Re-derivation round 1")

Draft, 3 Nov 2026 (America/Denver; claude/unspecified). Design only: no world.py, scoring or harness code was changed,
no run was made, nothing is registered, nothing committed. The rivals and their discriminating predictions are in
`mechanisms.yaml` (entry `memory-forgetting`). The one computation here is arithmetic on published table values (K57
1.2, 1.3), done in a scratch script; it is not a model run. Nothing under the programme's private research folder or
`a separate study` was opened.

"The trio" means the three memory constants that compensate for each other and cannot be fixed one at a time:
`FLOOR_FRAC` (floor), `KC_HALF` with `SP_G2` (base half-life and its growth), and `SP_FAIL` (the failure rule). M1F
(failure only) and M1G (failure plus SP_G2) each failed rule 8 because the untouched parts kept doing the missing
part's job (memory.md §11–16).

## 0. Memory read (PROCESS 13 rule 8b)

The repository's holdings, as read. The design rests on them, and nothing they cover was searched again.

- **out/audit/memory.md §1–16.**
  - `decay_to` (world.py 1244–1265): the gain above a floor shrinks by (1 + t_prev/h)/(1 + t_now/h). The floor is
    max(θ0, FLOOR_FRAC·peak), a share of the *level*. Familiarity uses 3·h and a floor of
    min(FLOOR_FRAC·ROLE_FLOOR_FAM, 1)·fam_peak.
  - At a lesson h is overwritten with KC_HALF·exp(BETA_LAMBDA(A − ENC_MID)) (1294).
  - `space()` (1108–1125): a new-day success multiplies h by 1 + SP_G2(1 − R). A new-day failure multiplies it by
    SP_FAIL .85, although the answer is always shown.
  - Measured effect: a median h of 19.6 / 12.6 days at the summer, against KC_HALF 195 (§6). P13 stays in band only
    because the floor caps the loss.
  - KC_HALF is Tatel & Ackerman's *effective* half-life used as a *base* value (§2; rederivation-1 §1: the source
    regressed SD-unit loss linearly on months of non-use).
  - With θ0 ≈ 0 and FLOOR_FRAC .5, the model can never lose half a gain (§14). For peak < 0 the floor lies above the
    peak, so the component cannot decay (traces/floor_scale.py).
- **K57.**
  - The floor is a share of the **gain**: floor = θ0 + f(peak − θ0).
  - f rises with the number of sessions and with their spacing, independently (Bahrick et al. 1993 Table 4). After 8
    years it is .05 / .07 / .14 on recall for 0 / 1 / 30-day spacing and .27 / .51 / .62 on recognition (Bahrick &
    Phelps 1987 Table 2).
  - f does not depend on ability beyond the gain. The floor is reached over about 2–6 years. 67–75% of the gain is kept
    at 1 year (Custers 2010, abstract).
  - Use inside later work is the largest effect: algebra kept for 50 years when calculus followed, near chance when it
    did not (Bahrick & Hall). The model already represents this, because composite items refresh their components
    (world.py 1655).
  - Retrieval-induced forgetting lasts minutes to hours and is absent for integrated material. It is not modelled at
    day grain.
  - Age: 8-year-olds forget about 1.1–1.2 times as much as 12-year-olds over a week. No long-term floor by age has a
    source.
- **H2.**
  - 1.1–1.9: the form (power, hyperbolic or a sum of exponentials, with an asymptote).
  - 3.1–3.2: skill decay, abstract only. Speed measures decay at 13 months, mixed at 11 and accuracy at 6.5; physical
    and speed tasks decay less than cognitive and accuracy tasks.
  - 4 "Knowledge type": names and facts decay fastest, then procedures, then concepts, then schema facts. Ordinal; no
    number transferable to components.
  - 5.3: spacing-accelerated relearning (Walsh et al. 2018), abstract only, direction only.
  - 6.2: Bjork's storage and retrieval strength.
  - R1–R3: one recommendation per layer.
- **H1:** the simulator's earlier flat decay, superseded in v4.
- **K15:**
  - P13, P13r, SU1–SU6. The literature's decay rate reproduces NWEA's summer share without a summer parameter.
  - The simulator has no relearning bonus. Faster growth from fall to winter fits savings but cannot be told apart from
    deceleration.
- **K10, K11:**
  - No spacing model shortens a trace on a failure followed by the answer (K11 185, 343, 364). In ACT-R a failure plus
    study is one encoding.
  - PPE: the forgetting rate is a function of the history of lags. K11 SP8 (Bahrick 1993) and SP10 (savings,
    direction only).
  - K10 covers learners' stopping rules, not the trace itself.
- **I3b 2.1 / 7.2 (Rickard et al. 2008, abstract):** a retrieval chunk has its own forgetting, depends on spacing, and
  falls back to step-by-step use. Sizes are not in the abstract. It is the chunk layer's own clock, outside this design.
- **constants.yaml.**
  - KC_HALF: fitted, match no; flagged wrong-quantity, abstract-only, off-population.
  - SP_FAIL: unsourced, contradicted by sources, compensating, load-bearing, never mapped.
  - FLOOR_FRAC: unsourced, wrong form, load-bearing.
  - SP_G2: unsourced, load-bearing.
  - HALF_MAX: inert.
  - MS_S: FSRS w9, off-population, off-stack.
- **out/audit/c2-ablations.txt.** Pass counts are over 5 seeds.
  - floor 0: harms P13.
  - floor .25: harms nothing, but moves KP-b 4→5, KP-c 0→5, M2 3→5, M3 5→0, EE1 5→0 and N2 3→4.
  - SP_FAIL = 1: moves KP-b 4→0, M2 3→0, M3 5→0, KP-c 0→5 and P2 0→4. SU5_true_r goes from −.778 to +.032.
  - floor .25 with SP_FAIL = 1: KP-b 4→0, M2 3→0, M3 5→0; SU5_true_r −.186.
  - Value calibration rows that leave their bands: V8E_ach_to_value and V8E_r_effort_pre (floor arms);
    V8E_r_value_pre and V8E_r_effort_pre (SP_FAIL arms).
- **Second-summer instrument** (memory.md §16; reviews/2026-11-04-summer-targets-instrument-blind-review.md).
  - On the first summer, SU5 cannot be read and P13 is report-only.
  - On the second summer, only M1G is inside SU5's band. SU1r and SU3 fail in every arm, because the summer lacks
    variation of its own (summer-use.md), not because of memory.
  - The two half-life rows conflict: layer 2, per component from its last use, implies 28–35% kept at 1 year; layer 3,
    unrehearsed course content, keeps 67–75%. As rows the two "cannot both hold".
- **QUEUE.**
  - M1F (flag, default off; EPS_F .15), M1G (a configuration: M1F plus SP_G2 .35), M1S (flag; MS_S .17) and
    SUMMER_USE (flag; parked).
  - David's questions: forgetting by knowledge type, psychomotor included; relearning savings; sleep; short-
    versus long-term memory.

## 1. Target form, each piece sourced

**(a) Floor on the gain, with f set by sessions and spacing.** Switch `MEM_FLOOR`, default 0.

    floor_k = θ0_k + f_k · (peak_k − θ0_k)
    logit f_k = MF_B0 + MF_BN · ln n_eff,k ,   n_eff,k = Σ_sessions (1 + gap_j)^(MF_BG / MF_BN)

- **What counts as a session.** A session is a calendar day on which the component was taught or retrieved, whether
  the retrieval succeeded or failed. In Bahrick's sessions failed words were re-presented, and K57 says f does not
  depend on ability beyond the gain. gap_j is the number of days since the previous session.
- **Why a sum.** With uniform gaps, ln n_eff = ln n + (MF_BG/MF_BN) ln(1 + g), which reproduces the additive,
  no-interaction structure of Table 4. Unlike a mean gap, the sum can only grow, so the floor never falls when a massed
  block follows spaced practice.
- **The floor stays above θ0** for any peak, which removes the corner where a component with peak < 0 cannot decay.
- **Arithmetic known in advance**, a logit least-squares fit to table values:
  - Table 4 alone gives b0 −4.51, bn 1.03, bg .55. That reproduces the authors' "13 at 56 days ≈ 26 at 14 days"
    (57^.53 ≈ 8.7 against 2·15^.53 ≈ 8.5).
  - The same fit over-predicts the 30-day cell of Bahrick & Phelps 1987 (.35 against .14 at 8 years).
  - Fitting all nine cells gives b0 −6.20, bn 1.67, bg .48. It misses Table 4's 14-day cells by about .07 and loses the
    authors' equivalence.
  - These are values at the asymptote. The real calibration is through the probe in §3, where the part above the floor
    is still decaying at 1–5 years, so the 1987 gap may narrow. Whether it does is not known.
- **Recognition floor.** `fam` gets f_fam = 1 − (1 − f)^MF_KAPPA, which replaces FLOOR_FRAC·ROLE_FLOOR_FAM.
  - The three 1987 pairs give κ ≈ 6.1, 9.8 and 6.4 (derived).
  - A fixed ratio of 4–5 cannot work, because it exceeds 1 once the recall f is above about .2.
  - The guessing correction (control at 63%) is the unverified step (K57 "Unverified").
  - ROLE_FLOOR_FAM also serves the identity test (world.py 397–401). It is retired only under the flag, and that use is
    checked first.

**(b) Base half-life and its growth.** KC_HALF (h0) and SP_G2 are re-fitted jointly with the floor.
- **The Tatel probe.** The effective half-life under non-use is computed the way Tatel & Ackerman computed theirs:
  - train a component as a training study does (a short block of sessions);
  - leave it unused;
  - regress SD-unit loss linearly on months of non-use over 0–24 months;
  - read the month at which the fitted loss reaches half the acquisition gain.
  
  The target is 6.5 months (198 days), accuracy-scored.
- **Closed form for the curve alone:** t½ = h/(1 − 2f). It is reachable only when f < .5, and the floor's job is
  exactly that. Training-study f is about .05–.15, which needs h ≈ 140–180 days. Today's FLOOR_FRAC .5 makes t½
  infinite (§14).
- **The source is weak here.** It is read at abstract level, the population is adults with motor-procedural skills,
  and rederivation-1 recommends it only as an off-population check. It enters the fit with that flag (§3). The spacing
  gain's form, FSRS and Pyc & Rawson (H2 5.9, 4.10–4.11), is unchanged. BETA_LAMBDA is held (review N3).

**(c) What replaces SP_FAIL: the natural zero.** The switch is M1F = 1 with EPS_F = 0, so a failure followed by the
answer leaves h unchanged. No new code is needed.
- The sourced statement is "nothing shortens the trace" (K11). The size of any study gain on a failure is not sourced
  (adversary §2), and the trace shows .15 adds about 7% to h (memory.md §6).
- EPS_F .15 and 1 are report-only arms.
- Under (a), a failed session still raises f through n_eff. That is K7's "a failure with the answer is a study", now
  carried by the floor, where the sources put it.

**(d) Not in the form, and why.**
- **Relearning savings.** The direction is sourced (Walsh et al. 2018, abstract) and the size is not. The model has
  none. SP10 is reported with its direction only, and savings are tested as rival R2.
- **Knowledge type.** The only numbers are the measure-type ratios (speed 13 months, accuracy 6.5) and Conway's
  asymptotes (names 27 months, concepts 39). The model scores no component by speed and has no psychomotor domain. It
  stays a function waiting on a domain (rule 7), not a constant.
- **Sleep.** No number in the repository (Walker 2002 is named in QUEUE, unread). At a day step, consolidation is
  carried by spacing.
- **Short- and long-term memory.** One continuum: the item layer's fast trace (half-life 0.83 days) and the
  component's h. R2 is the two-variable alternative.
- **Age.** A half-life about 10–20% shorter at 8 than at 12 (K57 2.1, one week). It is not needed for a year at ages
  9–10, and it is noted for.

## 2. What the existing flags already do

| Flag | Implements | Lacks |
|---|---|---|
| M1F (+EPS_F) | no shrink on failure; study term only where gain > 0 (encoding mask) | floor, base h, growth size; the recognition-success defect (`space()` reads y, not via_recall; next stub) |
| M1G (config: M1F + SP_G2 .35) | growth sized to a *median component h* of 198 d | wrong quantity (h above a level floor ≠ the source's gain half-life, §14); floor untouched, so t½ unreachable; lost P13, M3, AT3, N2 on spent seeds |
| M1S (+MS_S) | FSRS saturation | wrong lever: h starts at 195 and only grows (§13); kept as a report-only growth-form arm |
| SUMMER_USE | summer refresh and gain | orthogonal; held at 0 (SU2 waits on expected-score calibration and the P8b fan) |

None implements a floor on the gain, session or spacing counters, a separate recognition floor, or either probe.

## 3. Calibration plan (PROCESS 19b; rules written before any result)

**Deterministic probes, no seeds.** A synthetic learner-component with a fixed schedule runs `decay_to` and `space()`
with every draw replaced by its expected value.
- **Bahrick probe:** the nine schedules of Tables 2 and 4.
- **Tatel probe:** training-study blocks of 1–5 sessions, retention intervals 0–24 months.

**Fitted together:** MF_B0, MF_BN, MF_BG, h0 and SP_G2. MF_KAPPA is fitted separately on the 1987 recognition cells.

**Rows, and the centre each aims at** (constants rule 2):

| Row | Centre | Flag |
|---|---|---|
| Table 4, mean of 1, 2, 3 and 5 years, six cells | each cell value; least squares on logit residuals | off-age-band, off-population: adults, vocabulary pairs |
| Tatel t½ | 198 days | off-population, abstract-only |
| Recognition, 8 years | 1987 Table 2 | |

- **Held out and reported:** the 1987 recall cells (the gap is known in advance, above).
- **Selection rule:** minimum weighted squared distance to the centres. The Tatel row's weight is 1/3 of a Bahrick
  cell's, because it is off-population. Seed means are not involved, because nothing is drawn.

**Age-indexed targets (target-ages.json).**
- The probe rows are not in the file. All are adult, so every fitted constant carries `off-age-band`.
- Age-matched rows serve as guards and tests:
  - P13_summer_loss: ON, ages 9–10. Report-only on the first summer (blind review).
  - P13r and SU5_true on the second summer: K15, grades 3–5.
  - P8_pre_post: ON, grade [sealed]
  - V8E_r_value_pre: ON, ages 6–14.
- Off-age guard rows: KP-b and KP-c (university physics, OFF); V8E_r_effort_pre and V8E_ach_to_value (PART). M2 and
  M3 have no entry in the file; their age is unrecorded.

**Guards (standing harm rule).** The ablations show these rows move with the memory constants: P13, SU5 (second
summer), KP-b, KP-c, M2, M3, EE1, N2, P2, AT3 and G3_value, plus the value calibration rows V8E_r_value_pre,
V8E_r_effort_pre and V8E_ach_to_value.

**Pre-stated response if a value row leaves its band:** re-fit the value constants by their registered rule on spent
seeds, log it with `roles.py`, then go to the counted run. A pattern lost after that counts as harm.

## 4. Rivals (full predictions in mechanisms.yaml)

| Rival | Separating prediction |
|---|---|
| R1. Single power law, no floor (c free; Wixted & Ebbesen) | Retention keeps falling log-linearly past 6 years, where the target form plateaus (Bahrick 1984; Conway levels off at 36–48 months). Inside the school horizon only the probe separates them. Custers' 1- and 2-year pair (.67–.75, then < .5) is out of reach of the c = 1 hyperbola for any f ≥ 0 (best case .504 at the band edge), so it favours a steeper tail (c > 1 or an exponential) over the current curve |
| R2. Storage and retrieval strength (Bjork) | Savings: relearning is faster for a forgotten component with a spaced history than for a massed one or a new one at equal θ (SP10; Walsh). The target form relearns at the ordinary rate |
| R3. Interference, not time | Per-day loss of an unpractised component is slower over the summer (little new learning) than during term; time decay predicts equal rates. Needs component-level tests around a summer (data gap). Retrieval-induced forgetting predicts nothing at day grain |
| R4. Learner forgetting trait (Sense et al.) and today's ability-linked SP_FAIL | Among learners with equal session histories, the retained share has a non-zero slope on ability (RF-2 / DF1). Report-only, because no two-sided bound is sourced (DF1 review) |

## 5. Staged plan

1. **Adversary.** This note and the entry go to `adversary.py` (rule 8c), with a ledger entry for this design, before
   any code.
2. **Switches.**
   - Add `MEM_FLOOR`, the counters, MF_* and the probes as a trace script. Defaults off.
   - Check flag-off byte-identity at N 500, seed 0: every statistic identical, as M1F's 352/352 was.
   - Add the constants.yaml entries in the same commit.
3. **Probes.** Fit by §3. Stop if any Table 4 cell misses by more than .05: that would be a form failure, so look at R1
   or R2 first.
4. **Diagnose before screening.** On spent seed 0, trace which link carries M3, KP-b, M2 and KP-c under SP_FAIL = 1
   (rule 1). They are misconception and peer patterns at university age, and they may pass now for the wrong reason.
5. **Screens.** Wind-tunnel-safe statistics at N 500 on spent seeds 0–1, then full size on spent seeds 0–4.
   - Arms: comparator, trio, and the trio without each part (attribution).
   - Rivals: R1 (MEM_FLOOR 2: f = 0, c free) and R4 (a trait arm).
   - Report RF-1–RF-4, P13r and SU on the second summer, layer-3 retention, and the guards.
6. **Blind target review** of RF-3 (later use maintains) and RF-4 (.6–.8 at 1 year).
7. **Registration on unspent seeds the orchestrator assigns.**
   - Counted: RF-4, RF-3, and P13r on the second summer.
   - Report-only: SU5_true on the second summer, because M1G's read shaped the design (disclosed).
   - Stated as limits: R1 cannot be separated within the school horizon, and R3 needs data.

## 6. Known in advance (PROCESS 13 rule 8)

- The 1987 30-day cell is over-predicted by a fit to the 1993 table at asymptote (.35 against .14).
- A c = 1 hyperbola cannot meet both of Custers' points, so the 2-year row is report-only.
- t½ requires f < .5.
- under SP_FAIL = 1 the ablations took M3, KP-b and M2 to 0 of 5 seeds (from 5, 4 and 3): the likeliest harms.
- SU1r and SU3 fail in every memory arm (summer variation, not memory).
- A floor set by sessions reconciles the layer-2 and layer-3 half-life rows. Training studies have few sessions and a
  low f; a school course has many and a high f. A constant floor cannot reconcile them. This is a prediction, not yet
  computed.

## 7. Revision after the adversary review (3 Nov 2026)

Revised 3 Nov 2026 (America/Denver; claude/unspecified), after `reviews/2026-11-04-adversary-memory-trio-design.md`
and decision (`the earlier decision log (not in this repository)`). Design only: no code, no run, nothing registered or committed.
accepted the review: **no fit of the trio until an independent, held-out, longitudinal, component-level test is
specified.** §7.1 fixes the five errors names. §7.2 specifies the test. §7.3 lists the review's other
objections and what happens to each. Where §7 and §§1–6 disagree, §7 governs.

### 7.1 The five errors, each with its fix and the reason

**E1. Floor above the peak when peak < θ0.** §1(a)'s claim that the floor "stays above θ0 for any peak" is false. If
peak < θ0, then θ0 + f(peak − θ0) lies between the peak and θ0, which is above the peak, so decay would *raise* the
level. Clipping the gain alone, floor = θ0 + f·max(0, peak − θ0), does not fix this: it gives floor = θ0, which is
still above a peak below θ0.
- **Fix:** floor_k = min(peak_k, θ0_k + f_k · max(0, peak_k − θ0_k)). `decay_to` also moves θ only downward: if θ is
  already below the floor, it leaves θ where it is.
- **Reason:** K57 defines the floor as a share of a **gain**. A component with no gain has nothing to forget. Decay is
  loss, and nothing in the sources lets forgetting raise a level. When peak ≥ θ0 the min is inactive, because f < 1
  gives θ0 + f·gain < peak, so the sourced form is unchanged where it applies. θ0_k is the component's level before its
  first lesson, recorded once and never updated.
- Two further gaps in the same formula, raised in the same review item (§2), are fixed here too:
  - **The first session's gap is undefined.** Set gap_1 = 0, so the first session contributes weight 1.
  - **One very long gap carries a large weight.** Each gap is capped at 56 days, the largest spacing in Bahrick et al.
    1993 Table 4. At the fitted exponent (.55/1.03 ≈ .53), a 56-day gap weighs 8.7 sessions and an uncapped 365-day gap
    would weigh 23.4. No source covers gaps beyond 56 days, so the weight is not extrapolated past them.

**E2. The recognition transform forces the recognition floor above recall.** f_fam = 1 − (1 − f)^κ gives f_fam > f for
every κ > 1, ties the two floors together everywhere with one number, and leaves guessing nowhere to go. The three
derived κ (6.1, 9.8, 6.4) already disagree.
- **Fix:** give recognition its own intercept with the slope shared:
  logit f_fam,k = MF_B0 + MF_DFAM + MF_BN · ln n_eff,k.
  - MF_DFAM is estimated with its sign free. Nothing constrains it to be positive.
  - Guessing is taken out before the floor, in the observation layer, which already scores multiple-choice guessing
    (`response.observed`): observed recognition = g + (1 − g)·p_true. The floor is fitted only on gain shares above
    the control or chance baseline (K57: control at 63%).
- **Reason:**
  - The sign is sourced for those cells. Bahrick & Phelps 1987 Table 2 has recognition above recall at all three
    spacings. That supports a positive estimate there, not a positive constraint everywhere.
  - The shared slope is the restriction the cells can carry: three cells cannot identify a second slope.
  - On logits, the three cells give offsets of 1.95, 2.63 and 2.30 (arithmetic on table values). Their spread
    (ratio 1.35) is smaller than κ's (1.6), but it is not zero, and it is reported as a residual, not fitted away.
  - The guessing correction is still the unverified step (K57 "Unverified"), so MF_DFAM carries `abstract-or-derived`.
    Its first test is the held-out recognition contrast in §7.2.

**E3. t½ = h/(1 − 2f) is not Tatel's estimand.** That expression is where the **curve** crosses half the gain:
solving f + (1 − f)/(1 + t/h) = ½ gives t = h/(1 − 2f). Tatel & Ackerman (2025) instead **regressed SD-unit loss
linearly on months of non-use** across studies and read where the fitted line reaches half the acquisition gain. A
concave curve and a straight line fitted to it cross ½ at different months.
- **Fix:** keep the two quantities apart.
  - **t½_curve** = h/(1 − 2f), defined only when f < .5. It is reported as a description of the model and is never
    fitted or compared with any source.
  - **t½_Tatel** is computed from the Tatel probe the source's way:
    - simulate SD-unit loss at retention intervals from 0 to 24 months;
    - fit a straight line with an intercept, by ordinary least squares;
    - take the month at which the fitted loss equals half the acquisition gain.
- **The model is compared with the source on t½_Tatel only** (target 198 days, off-population, abstract-only, weight
  1/3 of a Bahrick cell, as in §3).
- **One assumption is not sourced:** how the source's retention intervals were spread over 0–24 months. The abstract
  does not say. Use one interval per month, equally weighted. As a sensitivity check, report t½_Tatel with intervals
  weighted 2:1 towards the first 6 months. If the two disagree by more than 30 days, the Tatel row becomes report-only.
- **Reason:** a model compared with a source on a different estimand can match or miss the source for reasons that
  have nothing to do with memory. The same rule governs §7.2: the model is scored on the corpus's estimand, computed
  the corpus's way.

**E4. Sessions were counted whether or not encoding happened.** §1(a) counted every calendar day with a success or
failure. A learner shown an answer they did not attend to would still have built a permanent floor.
- **Fix (the session rule).** A calendar day counts once towards n_eff,k if it contains at least one of the following:
  - **(i)** a lesson that taught k, attended at an effort above the guess threshold;
  - **(ii)** a success on an item tagged k that was not a rapid response;
  - **(iii)** a failure on an item tagged k, followed by the answer, where the response was not rapid. The answer counts
    as given when the model or the platform showed it: a bottom-out hint, a completed scaffold or a displayed solution.
  - A composite item counts for each of its components only on a non-rapid success.
- **What does not count:**
  - A rapid response, whether right or wrong, never counts. A correct rapid response is a guess.
  - A failed composite does not count, because it does not show which component was retrieved. This answers the review's
    shortcut objection only in part (§7.3).
- **The guess threshold:**
  - In data, a response is rapid when its time is below 10% of the item's median response time. This is the
    normative-threshold rule RG1 already uses (Wise & Kong).
  - In the model, it is the attempt's own rapid-response state, read from the existing effort draw. No new behaviour is
    added.
- **Reason:** K11 and ACT-R treat a failure *plus study* as one encoding, which presupposes the study happened. A rapid
  response is the one observable sign that it did not, and the same rule can be applied to model and data.
  - Day grain is kept because Bahrick's sessions were days. A day with many effective uses still counts as one. That is
    a stated restriction, not a finding.
  - The rule changes h nowhere: under M1F with EPS_F = 0, a failure leaves h unchanged whichever way it is counted.

**E5. The fitted cells were used to validate.** The Bahrick 1993 Table 4 cells and the 1987 recognition cells are
fitted (§3), so how well the model fits them shows nothing about the form.
- **Fix:**
  - §5 step 3's ".05 stop rule" is renamed a **form-adequacy check**. If the model cannot fit its own cells, the form has
    failed. Passing it validates nothing.
  - The 1987 recall cells and Custers' pair are **report-only**: their disagreement with the fit is already known (§6),
    so they cannot count for or against the form.
  - The Tatel row is fitted, so it does not validate either.
  - **The only validation is the held-out corpus test in §7.2**, read once, after the predictions are frozen.
  - No corpus statistic of that test enters any fit, including the guard-row re-fits in §3.

### 7.2 The held-out test (specified before any fit, per)

**Corpora**, each read at component level, with each corpus's licence:

| Role | Corpus (registry id) | Why it is chosen | Limits | Licence |
|---|---|---|---|---|
| **Primary: recall** | Junyi Academy 2018–19 (`junyi2020`) | School ages (elementary to senior stage), maths, constructed responses. 72,630 learners with 16.2M attempts over a full school year, so many learner-components are revisited after gaps of weeks to months. Per-attempt time, hint use and proficiency-level changes give the matched acquisition criterion, the rapid filter and failed-with-answer. **Its retention has never been read in this repository**: the only studies to use it are the core-vs-culture structure studies. | The year starts at the end of the Taiwanese summer, so no summer gap is observable. Practice is self-selected. The column dictionary is unverified (`data-sources.json`, codebook partial): `used_hint_cnt`, `total_sec_taken`, `level` and `is_upgrade`, and whether a final hint shows the answer, are checked against the owner's description before positivity. A contrast whose field cannot be verified is UNANSWERABLE, never proxied silently. | CC BY 4.0 |
| **Replication, recall and recognition in the same learners; later use** | ASSISTments Longitudinal (`assist-longitudinal`) | Middle school, 2004-09 to 2007-05, so two summers are inside the data. Original and scaffolding rows (`original`) let a scaffold step tagged k inside a later original problem count as later use. A failed original followed by scaffolding or a bottom-out hint is a failure with the answer. Problem type would separate multiple-choice (recognition) from fill-in (recall). | Only 1,709 learners. Problem type, hint, time and skill columns are on the column-label sheet but are not in the registry's codebook, so they are verified first. | Research use, no redistribution |
| **Recognition, age-matched** | Eedi NeurIPS 2020 (`eedi-neurips2020`) | UK school ages, multiple choice, 118,971 learners. The lag-forgetting v2 floor passed on it, with 2,692 readable pairs at gaps of 7 days or more. | One row per (learner, question), the latest only, so repetition is at the construct level (SubjectId, level 3). Times are to the minute only, so the rapid filter cannot be applied, and the feedback shown after an error is not established. P3 is therefore unreadable, and only P1, P2 and P5 are tested here. | Research use (confirmed with Eedi), no redistribution |

- **Excluded, and why:**
  - **Duolingo HLR:** adults, and only about two weeks of lags, with the last lag only (DATASETS Q5).
  - **EDM Cup 2023:** the unit test follows the unit's own practice within days to weeks, which is too short for months
    of non-use.
  - **DataShop exports:** mostly one course or semester, small and heterogeneous.
  - **EdNet KT1:** adults preparing for TOEIC. It may serve as an off-population, report-only recognition check, because
    every answer gets feedback and `elapsed_time` exists (at bundle grain). This is prediction, not training on EdNet.
- **Already read, disclosed** (PROCESS 13 rule 8): lag-forgetting v2 found that Eedi's past masters' current A
  accuracy did not fall over ≥ 7 days (+0.006 [−0.000, +0.012]), and that EdNet's re-attempt subset showed no decay
  (−0.005 [−0.025, +0.014]). So Eedi's overall recognition level over weeks is known in advance. Its session and
  spacing contrasts have never been computed. Raw exports stay in the working copy, and only aggregates are committed.

**Unit and estimand.** The unit is a **learner-component episode**:
- **Acquisition:** the episode starts when the component reaches the corpus's own mastery criterion. On Junyi that is a
  proficiency-level upgrade. On ASSISTments it is three consecutive non-rapid correct originals. Eedi uses its
  construct-level analogue.
- **Retention gap:** at least 14 days with no item tagged *only* k.
- **Return:** the first-attempt correctness on the first item tagged k after the gap, on an item the learner has not
  seen before.
- **Matched acquisition gain** is defined by strata of:
  - the mastery criterion;
  - pre-gap accuracy on k over the last 5 attempts;
  - learner ability (accuracy on other components, pre-gap only);
  - the pre-gap difficulty of the return item.
- The history variables are each episode's real days:
  - the session count by the §7.1 E4 rule;
  - the mean capped gap;
  - the number of non-rapid failed-with-answer days;
  - the number of rapid-failure days;
  - the number of later-use days in the gap (multi-component or scaffold use of k);
  - the final gap.
- Learners are split by sha256(id) into halves:
  - The **development half** is used only for positivity counts and for estimating the measurement mapping (item
    difficulty and the latent-to-probability link) on **pre-gap attempts**.
  - The **scored half** is used only for the verdict.
  - **No return attempt enters any fit.**
- Whole schedules and whole learners are thereby reserved, as the review asks.

**Predictions, written now, before any fit.** The quantitative values come from the trio fitted on the probes
(§3, as revised) and frozen. The predictions are produced by running the model, the rivals and the current form on
each scored episode's real schedule, through the corpus-mapped observation layer. They are then committed with their
hash **before any return outcome is read**. Directions, from the target form:

| # | Contrast at matched gain and final gap | Target form | Current form (SP_FAIL .85, FLOOR_FRAC .5) or the rival that differs |
|---|---|---|---|
| P1 | more sessions | return accuracy higher | same sign (does not separate) |
| P2 | longer mean gap, sessions fixed | higher | same sign in the current form, through SP_G2's growth of h. It differs at long gaps, where the target's floor rises and the current level floor does not |
| P3 | an added non-rapid failed-with-answer day | higher (raises n_eff, leaves h unchanged) | **current form: lower** (SP_FAIL shrinks h) |
| P3r | an added rapid-failure day | about 0 (equivalence bound ± half the P1 coefficient per session) | current form: lower |
| P4 | later use of k during the gap | higher | same sign (does not separate) |
| P5 | return accuracy against final gap | decelerating towards a level above 0 | R1 (power law, no floor): indistinguishable within one year (stated limit) |
| P6 | recognition against recall (ASSISTments) | recognition keeps a larger share of the gain, at the size MF_DFAM implies | a recognition floor tied to the recall floor: the κ transform's share |
| R2 | relearning speed after the return (attempts 2–3) | equal across histories at equal θ | storage-retrieval rival: faster after a spaced history (report-only) |
| R4 | slope of retained share on ability, history matched | about 0 | trait rival: positive (report-only, no two-sided bound) |

**Statistics.**
- **Primary: held-out log-loss.**
  - For each corpus, compute the mean per-episode log-loss on return correctness for the target form, for R1, for R2
    (with SAV_K set as its arm), for the current form and for M1G.
  - Each difference is a rival's log-loss minus the target's.
  - The 95% interval comes from 2,000 bootstrap draws that **resample learners**. Histories belong to learners, so the
    learner is the unit the "treatment" is attached to.
- **Directional contrasts P1–P4.**
  - A logistic regression of return correctness on the history variables.
  - **Each stratum has its own slope.** A stratum is a component family × the calendar month of the return. Gaps
    cluster at holidays, and the H-MOVE lesson is that a concentrated treatment otherwise borrows those strata's slope.
  - The model's prediction for each coefficient is the **same regression run on the model's predicted probabilities**
    for the same episodes. The model is compared on the corpus's estimand, as in E3.
- **Control.** Histories are deranged within component family × gain stratum: each episode receives another episode's
  full history. The control must move the history variables as much as the real spread does (`shared/controls.py`
  assertion). Its coefficients must be centred on 0. A null not centred on 0 is the tell, and the corpus is then
  UNANSWERABLE-FLOOR.
- **Direction.** Every contrast is judged on its **sign**, never on |β|.

**Verdict strings, per corpus, with thresholds:**
- `HELD-OUT-PREDICTS`: the target form beats R1, R2 and the current form, each with the log-loss interval above 0 and
  a point estimate ≥ 0.001 nats per episode. In addition, P1 and P3 (P1 and P2 on Eedi) each have a 95% interval on the
  predicted side of 0.
- `HELD-OUT-RIVAL-BETTER:<rival>`: some rival's log-loss interval lies below the target's.
- `HELD-OUT-WRONG-DIRECTION:<P#>`: a primary contrast's interval lies wholly on the side opposite the prediction.
- `HELD-OUT-NOT-SEPARATED`: none of the above.
- `UNANSWERABLE-FLOOR` or `UNANSWERABLE-POSITIVITY`, from the two gates below.

**Programme verdicts:**
- `MEMORY-TRIO-SUPPORTED`: Junyi returns HELD-OUT-PREDICTS, and no readable corpus returns RIVAL-BETTER or
  WRONG-DIRECTION.
- `MEMORY-TRIO-REFUTED`: Junyi returns RIVAL-BETTER, or WRONG-DIRECTION on P1–P3.
- `MEMORY-TRIO-UNRESOLVED`: anything else.

The P4, P6 and recognition rows count only where they are readable. RF-3 and RF-4 are registered (§5 step 7) only
after MEMORY-TRIO-SUPPORTED.

**Detection floor (CLAUDE.md), run before any return outcome is read.**
- **Synthetic copies shaped like each corpus:**
  - each corpus's real scored episodes, keeping their counts per cell and their real schedules (days, gaps,
    rapid flags, hint/answer events);
  - their pre-gap item difficulties, from the development half;
  - learner ability drawn to match the pre-gap spread;
  - return outcomes simulated.
- **Five planted worlds:**
  - TARGET, at the frozen fit;
  - R1, power law with no floor;
  - R2, storage-retrieval;
  - CURRENT, SP_FAIL .85 and FLOOR_FRAC .5;
  - NULL, where retention does not depend on history.
  - In addition, the smallest frozen-fit contrast, the P3 failure term, is planted at its predicted size.
- **Pass rule, 40 seeds per world** (the lag-forgetting v2 rule):
  - each world returns its own verdict in ≥ 32 of 40 seeds;
  - TARGET is called in any other world in ≤ 2 of 40;
  - NULL returns a directional verdict in ≤ 4 of 40;
  - the planted P3 contrast is recovered with the correct sign in ≥ 32 of 40.
- A corpus that fails is UNANSWERABLE-FLOOR, and corpora are not pooled.

**Positivity, counted without reading any return outcome.**
- The count is made on the development half and the scored half separately.
- A cell is gain stratum × session bin {1, 2–3, 4–7, 8+} × mean-gap bin {< 1, 1–6, 7–29, 30–56 days} ×
  failed-with-answer {0, ≥ 1} × later use {0, ≥ 1} × final-gap bin {14–29, 30–89, 90+ days}.
- A primary contrast is readable only where each of the cells it compares, within the same gain stratum, holds ≥ 30
  episodes from ≥ 20 learners. At least 10 gain strata must be readable for the log-loss comparison.
- Otherwise the contrast or corpus is `UNANSWERABLE-POSITIVITY`, never "null".

**Order of work.**
1. Re-review this section with `adversary.py`.
2. Verify each corpus's fields.
3. Count positivity.
4. Run the detection floor.
5. Fit the trio on the probes (§3, as revised), then freeze it and hash the predictions.
6. Read the return outcomes once.

### 7.3 The review's other objections

- **The lesson overwrite** (h reset to KC_HALF·exp(…) at each lesson, which erases earlier growth from spacing):
  accepted as a defect. Under MEM_FLOOR, a lesson takes h = max(h, KC_HALF·exp(…)). It is checked in the
  attribution arm.
- **The expected value in the deterministic probe:** a nonlinear floor of an expected history is not the expected
  floor. Every probe is also run with draws (1,000 replicates), and the two are reported side by side. The fit uses the
  stochastic mean.
- **The zero interaction between sessions and spacing:** this is sourced (Table 4 is additive), so it stays. The
  held-out regression adds a sessions × gap term as a report-only check.
- **The composite shortcut:** only partly answered (a failed composite does not count). A success reached by a
  shortcut would still count, and that is a stated limit.
- **Re-fitting the value constants when a guard fails** (§3): restoring a pass count this way is compensation. A guard
  restored by a re-fit is reported as restored by re-fit, never as passing.
- **Sleep, savings and two strengths:** unchanged. These are rivals R2 and R4 and the stated limits in §1(d).
