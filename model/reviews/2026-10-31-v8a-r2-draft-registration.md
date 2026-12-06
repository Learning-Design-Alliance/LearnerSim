# v8a r2: corrective re-teaching by a teacher who judges with error (draft, before any run)

Redraft of `reviews/2026-10-31-v8a-draft-registration.md` after its BLOCK (`reviews/2026-10-31-v8a-review.md`).
Pre-checks: `reviews/v8a-calc/r2/` (N = 500, seed 0, OMP_NUM_THREADS=1; no model code changed; `out/` files deleted).

**Pre-check outcome, stated first.** The redesign the review asked for leaves **no counted test**.
- **P8 fails under both bounds of the corrective's gain shape.** Correctives that displace practice, run in-process
  on the real model, leave P8b at +.22 to +.41 (band −.25 to .10) in every arm, up to twice the effect budget. The
  review's stylised +.02 to +.15 left out displacement and the dynamics after a corrective (A2).
- **Closing the loop adds nothing over the same correctives given at random** (A3). The closed arm minus a
  dose-matched open arm averages +.011 SD (−.035 to +.039 over 5 settings; same-setting replicates differ by .016).
  TL10a = +.10 is out of reach, so its failure rule fires before any run.
- **Recommendation: do not run.** Record the result and go to the next step ("What failure means"). The design is
  fixed per the review, so a later counted test can use it as is. Block this conclusion if any statistic is open.

**Review findings answered.** B1: Shape, A2. B2: Change 3, A1. B3, M6: Staging. B4: Change 1, checks.py.
M1: displacement, the open arm, the budget split. M2: A1. M3: targeting is in v8a. M4: Staging. M5, M7: Tests,
Adoption. Minor: the error split is in variance terms, K18's clip, A4, P2 (Adoption), item C (Staging).

## Corrective gain shape: decided 2026-10-31T17:34Z, before any P8 computation under either shape in this redraft
- **Chosen:** the corrective is the scheduled lesson body, `lesson()`, unchanged in shape: gain ∝ rate × encoding ×
  gap.
- **The sources fix the direction, not the slope.**
  - Arlin 1984 (*AERJ* 21; ABS): over 10 mastery units, and over grades 1–4, differences in time needed did not
    shrink, so gain per unit of time stays proportional to learning rate.
  - Nelson, Benner & Gonzalez 2003 (*LDRP* 18(4); FULL): among at-risk K–3 pupils in early-literacy interventions,
    response rises with prior skill and aptitude. Weighted Zr: phonological awareness .42, rapid naming .51,
    memory .31, IQ .26.
  - Guskey 2007 (*J. Adv. Academics* 19(1); FULL): mastery learning cuts variation by giving extra time to those
    below criterion, an allocation, not a larger gain per corrective.
  - Kulik et al. 1990's "low aptitude students may gain more" (p. 286; secondary) compares mastery with
    conventional classes. Targeting gives that under either shape.
  - Against: "learning rate appears to be an alterable characteristic" (Guskey & Pigott 1988, via a summary;
    unverified).
- **Limits.** Nelson is reading at K–3, and its Zr are mostly with post level, not gain. Arlin is an abstract. No
  source gives a corrective's gain against starting level in maths at grades 3–9.
- **So λ_C ∈ {1, 0} is a declared free parameter:**
  - 1 = `lesson()` (the arm that would be adopted);
  - 0 = rate- and anchor-free, gap-proportional: G_LESSON·RT_GAIN·mean(rate)·prep·(1 − θ/L), with no encoding
    draw and no hybrids.
- P8 is a prediction under each bound, not a counted test.

## Problem
- Instruction is open-loop. `lessons()` (`world.py:988`) introduces component q on day 45q whatever the class
  knows; there is no re-teaching.
- P8 is out of reach on 9 base seeds: P8a .898 (SD .005; band .85–.89) and P8b .335 (SD .047; band −.25 to .10).
  The identity needs a post/pre SD ratio k ≤ 1.22 at r = .87; the null has 1.354.
- K18 places in-school compensation in correctives and support for the weakest (2.3, 2.8, 4.4). v8a asks whether a
  teacher who corrects the learners she judges below criterion produces it.

## Sources and design match (K18 IDs renamed TL1–TL16)
- **TL1 (Kaufmann 2024, FULL).** ρ = .65 (SD .14), so r_T ~ N(.65, .14), clipped to [.30, .85] as in K18 (its 80%
  interval is .48–.81). The SD includes between-study heterogeneity, not only differences between teachers
  (disclosed).
- **Corrective rule (Guskey 2007, FULL).**
  - Source: units of 1–2 weeks, a formative check, then correctives for those below criterion, "a class period or
    two", in class.
  - In the model: one check a week after a component's first week; a corrective takes that day's practice in the
    domain.
  - Stecker et al. 2005 (SUM): gains need decision rules.
- **θ.**
  - Mastery criteria are about 80% correct (secondary). On the model's harder item scale, 70–93% of learners sit
    below m = .80 in year 2 (A1), so that criterion is degenerate.
  - θ is instead the null's year-2 pooled 20th percentile of m: .403 under the adopted response model (.286
    before step 2). This follows RTI's 80/15/5 tiers, a framework convention, unverified.
  - Not fitted. Sensitivity at the 10th and 35th percentiles.
- **TL3 (TIMSS 1999 Video, SUM).**
  - Share of time on content from previous lessons: US .53, Czech .58, Australia .36; AU/HK/JP/NL/CH give 56–76%
    to new content.
  - Metric here: maths practice attempts on components introduced before the current one, composites without it,
    and displaced (corrective) slots.
  - Mismatch: the model has nothing finer than a component, so practice on the current one counts as new.
- **TL10a and the budget split (K18 2.7, 2.8; K19).**
  - K18's AT10 (+.20 to .35) covers pacing, correctives and differentiation. v8a takes **+.10 ± .05**.
  - v8b (K19 teacher quality plus K18's AT6 differentiation) then needs an increment in
    [.20 − v8a, .35 − v8a] ∩ [.15, .30]. That is non-empty for every v8a value in band: [.15, .20] at .15 and
    [.15, .30] at .05.
  - K19's TQ1/TQ2 are variance targets, so v8a reports TL_icc, the between-class share of residual gain, for v8b
    to calibrate against.
  - TL10b, far transfer ≤ .10 (Slavin 1987): the null passes, so it is reported only.
- **P8** (`targets.py`): P8a, MAP Growth .85–.89 (verified). P8b, Simonsmeier et al. 2022, normalised gain; the
  harness uses raw gain (disclosed).

## Staging
- **In v8a r2:** observation of achievement, and correctives to learners judged below θ.
- **Pacing, deferred.**
  - The class 17.5th percentile of m peaks in week 3–4 of a unit and then falls (.31 → .25 in year 2). So in any
    window around day 45q (days 30–60 of a unit), a threshold switches between the window edges, or follows noise.
  - It needs a monotone observed quantity or a time-based source.
- **Differentiation and expectations:** v8b and v8c, as before.
- **Goal half, dropped.** It returns only as its own registration, with a source for within-year change in
  perceived goal structure. It would then need TL5 measured the same way in both arms, X < .20, a grid and
  per-goal TL4 (B3, M6). A3 and B3 go in the log.
- **Item C** goes in its own correction record: WA without noise, G4_map ×√[sealed] (M5).

## Change: `TEACH_LOOP` (default 0) and `RT_SHAPE` (λ_C, default 1)
1. **One rule in one place.**
   - `global_comp(day)` = min(7, day // DAYS_PER_COMP), and `comp_start(q)` = 45q.
   - Every reader of `// DAYS_PER_COMP` or `* DAYS_PER_COMP` calls them: in `world.py`, `lessons`, `attempt`,
     `choose`, `weekly_teaching` and `test_score`'s default; `patterns.py:128, 318, 878, 1310`;
     `diagnostics.py:65`.
   - The `checks.py` guard fails on either pattern anywhere else in those three files. With no pacing, no pool is
     per class.
2. **`lesson(w, idx, ks, scale, intro, rng, shape)`.**
   - `lessons()` calls it with every learner, the four new components, 1.0, True, `w.rng` and 1.
   - The half-life is reset only with `intro`.
   - A corrective passes (`[k]`, `RT_GAIN`, False, `w.rt_rng` = seed + 7755, `RT_SHAPE`).
   - The script's restatement reproduces `lessons()` exactly, on every field and on the main stream
     (`loop_r2.py check`).
3. **Weekly rule, exactly.** At each weekly step (`day % 5 == 4`), per class and taught domain d:
   - q = global_comp(day), k = comp(d, q), t = day − comp_start(q).
   - **Skip** if t < 5, or if day + 1 is an introduction day, day 180, or ≥ 360. That leaves 7 checks per
     component.
   - Otherwise every learner with m̂_i < θ gets one corrective on day + 1: `lesson(...)` before practice.
   - That learner's practice in d that day is displaced: made with `learn=False, log=False`.
   - Nothing else is decided.
4. **Observation.**
   - m_i = `expected_correct(w, i, k)`: the mean, over k's practice items, of `answer_short`'s chance with τ = 0 and
     no misconception firing. It includes multiple-choice recognition when the base has `RESP_RECOG_SHORT`
     (adopted 2026-10-31).
   - m̂_i = m̄_c + r_T(m_i − m̄_c) + √(1 − r_T²)·sd_c(m)·ẽ_i, where ẽ is the class-standardised
     √.7·persistent + √.3·weekly. So 70% of the error variance is a stable teacher × learner term.
   - Streams: seed + 7750 (r_T), + 7751 (errors), + 7755 (correctives and the open arm's draws). They are created
     only when the switch is on.
5. **Arms.**
   - null; closed (as above); open.
   - Open gets the same number of correctives per class, domain and week as closed, given to learners drawn at
     random within the class on stream 7755, with the same displacement.
   - The arms are paired by seed and build. Displacement changes which main-stream draws are made, so draws are
     not paired after the first corrective (disclosed).
6. **P8's pools.** `test_score`'s default is unchanged. The pre test (day 180, comps 0–4) is taken before any
   corrective of year 2, in every arm.

## checks.py
- **L0, switch off touches no stream or state.**
  - Before any v8a code, a script records `out/reference-state-n500-seed0.json`: the SHA-256 of every `World`
    ndarray and the bit-generator states of `rng`, `resp_rng` and `sc_rng` at days 0, 45, 179, 180 and 359.
  - With TEACH_LOOP = 0, checks.py requires equality, the new fields None, and no 7750/7751/7755 stream.
  - The SLOW regression requires every statistic of `patterns-v7k-ee-wt500-base-seed0.json` exactly.
- **L1, switch on, nothing fires.** TEACH_LOOP = 1 with θ = −1 gives the same hashes, the named new fields
  excluded. So observation draws touch only their own streams.
- **L2.** On a branch, one corrective with RT_GAIN = 0 and displacement off (a test-only argument) changes only
  fam, fam_peak, span, last_prac, the misconception levels and stream 7755.
- **L3.** Per class, m̂ keeps m's mean and SD (to 1e-9), and r(m̂, m) = r_T ± .02 averaged over weeks.
- **L4 (old lemma 5, like with like).** `answer_short` gains `tau=None, fires=True`, and it shares one chance helper
  with `expected_correct`. Per item, the mean of 4,000 draws of `answer_short(…, tau=0, fires=False)` equals
  `expected_correct` ± .01.
- **L5.** P8's pre and post pools are identical with the switch on and off.
- **L6.** `attempt(…, learn=False, log=False)` changes no state except `week_correct`/`week_n`. Disclosed: a
  displaced day still counts toward tomorrow's assigned load.

## Null and pre-checks (`null_r2.py`, `loop_r2.py`; null P8a .905, P8b .362, k 1.354; post SD .288)
**A1. TL3.** The null's review share is .213 (year 1) and .417 (year 2), about .32 overall: already inside .25–.55.
- Correctives add about .01 (≤ .232 / .431 in every arm), so TL3 is reported, not fitted, and cannot be forced (B2).
- m against .80: 70–93% below (year 2, by week). Class 17.5th percentile: .25–.31, never ≥ .7.

**A2. P8 under both bounds** (Δ = closed − null in null post SD; "rec." = m with recognition, on the adopted base).

| λ_C | RT_GAIN | θ percentile | Δ | P8a | P8b | k | Correctives / learner (maths, 2 years) |
|---|---|---|---|---|---|---|---|
| 1 | .3 | 22nd | +.005 | .907 | .360 | 1.34 | 7.5 |
| 1 | 1.0 | 22nd (replicate) | +.070 (+.086) | .884 (.893) | .318 (.361) | 1.38 | 6.2 |
| 1 | 1.0 | 22nd, rec. | +.073 | .898 | .410 | 1.43 | 6.6 |
| 1 | 1.0 | < 10th | +.022 | .902 | .315 | 1.32 | 2.8 |
| 0 | .3 | 22nd | +.030 | .886 | .323 | 1.37 | 5.8 |
| 0 | .5 | 22nd, rec. | +.092 | .870 | .299 | 1.40 | 4.9 |
| 0 | 1.0 | 22nd | +.209 | .871 | .255 | 1.35 | 3.7 |
| 0 | 1.0 | < 10th | +.080 | .887 | .317 | 1.36 | 1.8 |
| 0 | 3.0 | 22nd | +.182 | .864 | .222 | 1.33 | 2.2 |

- P8a can enter its band. P8b stays more than 2.5 base SDs above .10, even at twice the budget, and k ≥ 1.32.
- Allocation is compensatory: r(dose, pre) is −.17 to −.42. But a corrective lifts one component for a while, P8's
  post covers all eight, and the practice it displaces is lost.

**A3. TL10a, closed − dose-matched open:**
- +.029 (λ_C 1, .3); +.016 (1, 1.0); +.039 (1, 1.0, rec.); +.005 (0, 1.0); −.035 (0, .5, rec.).
- Mean +.011, against a replicate noise of .016.
- Closed − null at equal time is +.07 to +.21. The effect is "a lesson beats a day of practice", whoever gets it:
  the corrective's gain and the practice it displaces both scale with rate × gap, under either shape.
- **+.10 ± .05 is out of reach in RT_GAIN ∈ [0, 1].**

**A4. Bounds.** RT_GAIN ≤ 1 (no corrective stronger than the introductory lesson) excludes degenerate gains.
Closed − null crosses +.10 near RT_GAIN 1.0–1.4 (λ_C 1) and .5 (λ_C 0). That calibration is reachable, but it is
not the comparison registered.

**A5. Other K18 statistics are not tests.**
- TL7 (correctives correlate negatively with achievement) is built in by targeting.
- TL10b: the null passes; the raw far score moves +.003 to +.012 (null .038).
- TL9 is P8's own quantity.
- Kulik's "low gain more" by pre tertile follows from allocation.

## Calibration (only if a counted test is found later)
- **Fitted.** RT_GAIN ∈ [0, 1] against TL10a +.10 ± .05, with a grid of 6 per λ_C arm (seed 0, N = 1,500).
- **Fixed.** r_T as above; error split .7/.3 in variance (sensitivity .5, .9); θ as above.
- **Degrees of freedom:** 1 fitted against 1 target per arm; 0 counted tests (A2, A3, A5).
- **Failure rules.** The teacher half is not run if:
  - TL10a is not reached in [0, 1] (**fires on the pre-checks**), or RT_GAIN sits at its cap;
  - the review share exceeds .55 in either year (degenerate dose);
  - more than half of learner-weeks are corrected (degenerate θ).

## Tests
**None counted.** P8 is a prediction under each bound (A2).
- Predictions if run (seeds 1–4 means): (a) P8b ≥ +.20 in both arms; (b) a paired P8b shift within ±2 base SDs
  (the old (h): targeting cannot move it); (c) |TL10a| ≤ .05; (d) TL1_obs, r(m̂ at day 355, post), .50–.62;
  (e) TL3 .21–.24 / .41–.44.
- Verdict string:
  `v8a r2: NOT RUN (TL10a unreachable; P8 predicted FAIL at λ_C 1 and 0) | P8b +.22..+.41 | TL10a +.011 | ADOPT: no`.
  If it is run, add TL10a and TL3 reached, P8b per seed, the edge patterns' paired shifts in base SDs, and ADOPT or
  NOT ADOPT.

## Adoption and no-harm (for a later run; seeds 0–4, paired with the step-2 base)
- **Adoption.** Only if a counted test passes and nothing is harmed. No "structure" route.
- **Carried IDs:** H1, P13, TF, AT3, AT4, EE1, IL3, KP-g, TG, TK, B2r, LF, N1, P3, S1; P1 and C4 (C4S).
- **Harm:** a pattern passing on ≤ 2 of 5 seeds, or an edge-sitting pattern shifted more than two base SDs toward
  its edge.
- **Edge-sitting: P2_achievement** .79 (SD .015; band .55–.80; `targets.py`'s ".83" note is stale). Correctives
  move it *down* (.70–.80 against .81 at N = 500), away from the edge.
- **Watch.**
  - C4S_bottom (≤ .40): +.04 to +.05 in closed λ_C 1, from hybrids formed in correctives.
  - P13 (≤ .35): the last corrective of year 1, on day 175, resets last_prac before the summer (arms .17–.25
    against .19).
  - TK and EE1: refutation is untouched.
- **Harness report:** the share tested on a component not yet introduced is 0, since pacing is global.
- **Excluded** (as before): M1, M2, M3, EE2, SP1, LD, LE, P6, P9, C4m; KPa_diff, T1_pass_share, M4_downhill,
  PS1_spin, PS2_quit, PS2_share.
- P8 is counted once; TL9 is reported under it.

## What failure means
- **Closing the loop is inert in this model, and P8 is upstream of it.**
  - Lesson and practice gains both scale with rate × gap, so who gets extra instruction moves neither the mean
    nor the spread enough, whatever the shape within its bounds.
  - The constraint is the multiplicative gain that every instruction path shares (system diagnosis, step 2).
- **Next.**
  1. **Measurement first (step 0).** P8's pre pool (comps 0–4, one not yet taught) differs from its post pool
     (0–7), while the source uses alternate forms of one test.
  2. **The data lens.** A dataset with gains after a failed mastery check, by prior level (DATASETS.md), would fix
     λ_C and test whether *practice* gain is rate-proportional in school.
  3. **Only then a registration on the instructional gain's shape.** Pacing waits for a monotone observed quantity.

## Reported, not counted; caveats
- **Reported:** TL3 by year; TL_icc; TL10b; correctives per learner; r(dose, pre); sensitivity on θ, the error
  split and λ_C.
- **Caveats.**
  - The pre-checks are N = 500 on one seed. P8b moves by .04 between replicates, far less than its distance from
    the band.
  - Displacement keeps week counts (L6).
  - θ's convention, the TIMSS shares, Kulik's direction and the 80% criterion are secondary. Arlin is at abstract
    level.
  - Runs before 17:46Z used the pre-step-2 base, with m without recognition and θ = .30, its 22nd percentile.
    Main-run statistics (P8, post, P13, P2, C4S, P1) are identical in both bases: the step-2 diff touches only
    branch harnesses (PS4, M1–M3, TK).
