# v8a: the teacher as a feedback controller, and goals that respond to context (draft, before any run)

**Pre-check outcome, stated first.** The pre-checks cut the module twice:
- **Goals cannot get their year-scale movement from success and failure.** Weekly class standing is close to a trait (lag-1 r .77; 61% of the failure signal's variance is between learners). A failure-driven state reaches only r(start, end) = .84 even at 37× `GOAL_FAIL`, and drives G1 to ±.80 (A3). The movement has to come from context that changes within a year, which the model does not have (one class, one teacher, one climate for both years).
- **The goal half has no counted test in this harness.** TL4 and TL5 are calibrations. G1 then follows from TL4 by dilution algebra (A4), and every other K18 goal statistic is passed by the null, has no band, or needs the adolescence harness. The goal half is registered as a **diagnostic arm**, with predictions and no adoption claim.
- **The teacher half has one counted test, P8**, and the algebra leans against it: the lesson gain that re-teaching reuses is Matthew-shaped within class (A2).

The reviewer is asked to block this framing if any statistic below is in fact open, or if P8 is decided in advance.

## Problem and prompt
- **Instruction is open-loop.**
  - `lessons()` (`world.py:988`) introduces component q in every taught domain on day 45q, whatever the class knows. There is one lesson per component and no re-teaching.
  - `weekly_teaching()` (`:1413`) refutes known misconceptions for the whole class.
  - `tsup` follows agentic engagement, not achievement. Its within-class r with achievement is **+.34** (null, seed 0, N = 500); K18's TL7 is < −.15.
- **Goals are too stable** (`reviews/structural/G1_reporting.md`). Year-2 r(start, end) is .99 / 1.00 / .98 / 1.00 (MAP / PAP / PAV / WA), and year 1 is .96 / .98 / .88 / 1.00, against .55–.65 (K18 3.2).
  - G1 is "absent, out of reach": base 9-seed means are G1_map [sealed] (band [sealed]–[sealed]) and G1_pav −[sealed] (band −[sealed] to −[sealed]).
  - Reporting noise closes about half of that gap.
- **The spread grows over the school year.** P8 is "absent, out of reach" (0/9).
  - P8a .898 (SD .005; band .85–.89). P8b, r(pre, gain), is .335 (SD .047; band −.25 to .10).
  - The identity P8b = (r·k − 1)/√(1 + k² − 2rk) puts P8 in band only for a post/pre SD ratio k of 1.00–1.22 at r = .87. The null has k = 1.354.
- **David's point:** state, context and task constantly affect each other. In the model the context is fixed: teacher, climate and pace never respond to the class, and nothing about the task changes the context.
- **System diagnosis (PROCESS.md).**
  - Step 0, measurement: G1's reporting mismatch is real and is corrected separately (item C below). P8a's band is already corrected. P8b's normalised-gain source is a disclosed mismatch.
  - The shared bottleneck is a missing dimension: a feedback path from class state to instruction, and a context that changes during the year.

## Sources and design match (K18 IDs renamed TL1–TL16: AT1–AT5 already name v6b's attribution patterns)
- **TL1, observation (Kaufmann 2024, FULL).** Observed r = .58, corrected ρ = .65 (SD .14), against achievement tests.
  - The model's teacher judges the *current component* against its true expected accuracy, so ρ is the right input.
  - Mismatch: the source judges broad achievement. The observed-score check (r with the end test, expected about .60) is reported.
- **TL3, re-teaching share (TIMSS 1999 Video, SUM; unverified in K18).** Grade-8 maths lessons spend 25–55% of time on review.
  - Matched as the share of class×domain weeks that carry a re-teach lesson.
  - The daily 30% review in practice (`choose`) is not counted. Disclosed: the time-share metric and the week metric differ.
- **Steering group (Dahllöf/Lundgren, SUM; unverified).** Pace follows the 10th–25th percentile, within a fixed time frame, in whole-class instruction. This matches the model's class-wide lessons.
- **TL10a, size of the closed-loop effect (K18 2.7, 2.8).**
  - Formative assessment: d .17 in maths (Kingston & Nash, J2 3.3) to .29 (Lee et al., ABS).
  - Mastery learning is ≈ 0 on broad measures (Slavin, ABS).
  - Target: closed vs open on the end-of-year maths test, +.20 ± .05 SD. The model's test is fresh items on taught components, nearer a curriculum test than a standardised one.
- **TL4 (K18 3.2; G1_reporting).** Year-scale rank-order stability .55–.65; Meier .52–.74 over 8 months within a context.
  - Self-report r against the model's true goals. The reporting noise in item C lowers observed stability by a further ×.74–.89, so the true-goal target is the *upper* part of the band (A5).
- **TL5 (Bardach et al. 2020, unverified, secondary).** Mastery structure with mastery goal, r̄ = .49, cross-sectional and same-reporter, so it is an upper bound on the causal pull.
  - The model has no perception bias, so the pull carries all of it. A5 shows the lower half of the band is infeasible with TL4.
- **P8 (registered; `targets.py`).**
  - P8a: MAP Growth fall–spring alternate forms, .85–.89 (verified).
  - P8b: Simonsmeier et al. 2022, normalised gain. **The harness uses raw gain**; disclosed and kept, as the target-corrections review restored it.

## Staging (which parts are v8a)
| Part | In v8a? | Reason |
|---|---|---|
| 1 Observation, achievement only | yes | Pacing needs it; ρ is fixed from source |
| 1 Observation of motivation, halo | **waits** | No consumer in v8a (only 3 and 4 read it); the halo size is unsourced |
| 2 Pacing and re-teach | yes | The open-loop core; one counted test (P8) |
| 3 Differentiation | **waits (v8b)** | TL7a and TL8 follow from exp(−ADAPT·m̂) by construction. TL6 (calibration, +.15–.30) and TL7b (no positive lagged effect) clash: support that delivers knowledge has a positive lagged effect unless its efficacy is near 0. Needs its own algebra and joint-feasibility check |
| 4 Expectations | **waits (v8c)** | Needs 1's motivation side and 3's feedback-quality channel. TL12's β .10–.20 would be its only calibration, which leaves only the low/high ratio and fade-out as tests |
| 5 Goal emphasis, perceived with noise | yes, diagnostic | Redesigned by A3: the emphasis varies by unit |
| 6 Goal state from context, drift as the null | yes, diagnostic | A3, A4: no counted test here |

## Change (two switches, default 0; both off reproduces the model exactly)
**One rule in one place first.**
- Every reader of `w.day // DAYS_PER_COMP` becomes `current_comp(w, idx, d)`: `lessons`, `choose`, `attempt` (`q_now`), `weekly_teaching`, and the `test_score` default. Off, it returns min(7, day//45).
- The lesson body becomes `lesson(w, idx, ks, scale, intro)`, called by the scheduled lesson and by re-teach. Draws, hybrids, fam, span and `last_prac` are as now. The half-life reset (`w.half`) happens only when `intro` is set.
- A `checks.py` guard fails if `// DAYS_PER_COMP` appears outside `current_comp`. This is the same pattern as the response-model guard.

**`TEACH_LOOP` (parts 1 and 2), per class × taught domain, decided at the weekly step and acted on the next school day.**
1. **Observation.**
   - m_i = expected accuracy on the current component's median practice item. It is a pure function, `expected_correct()`, built from `RSP.observed(respond(logistic_resp(η), known(s)), mc)` with τ = 0, so it rises with θ.
   - The teacher reads m̂_i = m̄_c + r_T(m_i − m̄_c) + √(1 − r_T²)·sd_c(m)·e_i, with e_i = standardised(0.7·persistent + 0.3·weekly).
   - This holds the class mean unbiased and the within-class r at r_T. r_T is drawn per teacher from N(.65, .14), clipped to [.30, .90].
   - Stream: seed + 7750 (teacher), + 7751 (errors).
   - Share of limit was rejected as the observed quantity. Its 17.5th percentile peaks in week 3–4 of a unit and then falls as L grows through coupling (.240 → .198, null). A threshold would then make pacing bang-bang between D_MIN and D_MAX.
2. **Pace.**
   - q* = the P_STEER quantile of m̂ in the class.
   - **Advance** to the next component (a lesson with `intro` set) if q* ≥ θ and at least D_MIN days have passed.
   - Otherwise **re-teach**: `lesson(..., scale=RT_GAIN)` on the current component, the class only.
   - **Forced advance** at D_MAX, or at the year frame. Each 180-day year holds four units. Unit j of a year starts no earlier than 30j and no later than 180 − 30(4 − j). Unit 4 starts on day 180, as now.
3. **Harness.**
   - P1 reads per-class introduction days (`w.intro_day[c, d, q]`).
   - The branch experiments (Z1, PS, P12) keep the global unit, as an experimenter's design would.
   - The test pools at the harness's fixed test days are unchanged. Slow classes can be tested at most one unit ahead (disclosed).

**`GOAL_CTX` (parts 5 and 6).**
- **Unit emphasis.** e_{c,q} = climate_c + σ_u·ε, redrawn at each introduction (stream seed + 7752). The learner perceives e + σ_p·u_{i,q} (seed + 7753).
- **The pull uses the perceived value in place of `clim`** (`world.py:1570–1575`), at GOAL_CLIMATE_X. `GOAL_FAIL`, decay and WA spread are unchanged.
- **Drift arm (`GOAL_CTX=2`, the null to beat).**
  - Weekly N(0, σ_w) on the MAP, PAP and PAV states (seed + 7754).
  - The pull goes to the fixed true climate, at its own GOAL_CLIMATE_X calibrated to the same TL5 target against the true climate.
  - Both arms then have two parameters on the same two targets and differ only in the *source* of within-year movement.

**`checks.py`.**
- **Regression:** both switches off reproduce `out/reference-n500-seed0.json` exactly.
- **Lemmas:** (1) TEACH_LOOP = 1 with RT_GAIN = 0 and D_MIN = D_MAX = 45 reproduces the reference exactly (observation draws are on their own stream); (2) so does GOAL_CTX = 1 with σ_u = σ_p = 0 at base GOAL_CLIMATE; (3) per class, r(m̂, m) = r_T ± .02; (4) every class starts four units a year, gaps within [D_MIN, D_MAX]; (5) `expected_correct` matches the mean of 4,000 `answer_short` draws ± .01.
- **Disclosed:** the null script's in-process run matched the wt500 base on every statistic except P11_within and P11_ratio, a near-zero regression (.0017). BLAS-thread nondeterminism is to be ruled out before the regression is written.

## C. Harness correction for G1, separate item (correction rule: prompted by G1's failure, applies from now on, earlier verdicts stand)
- **What changes.** G1, G4_wa and G4_map read goal scores with reporting noise N(0, SD·√((1 − ρ)/ρ)), with ρ = [sealed] / [sealed] / .74 (PALS revised, verified in G1_reporting). Stream seed + 7760.
- **Not changed:** WA gets no noise (no verified reliability; G4_wa reported both ways); the reading lag stays end-of-year until a literature note checks the source studies' lag.
- **Effect on the base**, by the √ρ algebra on the 9-seed means: G1_map [sealed] → [sealed], G1_pav −[sealed] → −[sealed]. G1 still fails.
- **Scope.** It applies to base and both arms alike, is reviewed on its own, and the verdict below is reported under both harness versions.

## New harness statistics (every run, base included)
| Statistic | Definition |
|---|---|
| `TL1_r`, `TL1_sd`, `TL1_obs` | Per class, r(m̂, m) over weekly maths observations in year 2, averaged; SD over classes; pooled within-class r(m̂ at day 355, post_maths) |
| `TL3_reteach`, `TL3_forced` | Share of class×domain weeks with a re-teach; share of advances forced by D_MAX or the frame |
| `TL4_{map,pap,pav,wa}` | r(true maths goal at day 20, at 179) and r(day 200, 359), averaged |
| `TL5_r` | r(perceived current mastery emphasis, MAP) at days 179 and 359, averaged (base and drift: class climate) |
| `TL9_r`, `TL9_k` | Year 2, form 7101 (all components) at days 180 and 360: r(start, gain); SD end/start |
| `TL10_d` | (mean post_maths, arm − paired base) / base SD, same seed |
| `TL_icc` | Between-class share of the variance of per-unit ΔMAP (true goals) |

## Null and pre-checks (seed 0, N = 500, current model; `reviews/v8a-calc/null_v8a.py`; no v8a code)
| Statistic | Band | Null | Role |
|---|---|---|---|
| TL1 | ρ .65 (SD .14) | — | construction (fixed) |
| TL3 | .25–.55 | 0 | **calibration** (θ) |
| TL10a | +.20 ± .05 | 0 | **calibration** (RT_GAIN) |
| TL10b, far transfer | ≤ +.10 | 0 | **null passes**; dropped |
| TL4 | .45–.70 | yr 1 .96/.98/.88/1.00; yr 2 .99/1.00/.98/1.00 | **calibration** (σ_u; σ_w) |
| TL5 | .35–.55 | +.10 to +.11 | **calibration** (GOAL_CLIMATE_X) |
| TL9 (r; k), same form | −.10 to −.30; ≤ 1 | yr 1 +.10, 2.51; yr 2 +.61, 1.91 | reported: the same quantity as P8b, and floor-bound at the start of a year |
| TL13, transition step | direction only | built in (CLIM_SHIFT) | null passes; dropped |
| TL14, after a low year | PAV, PAP up | ΔPAV r −.09 (passes); ΔPAP +.05 | PAV passes in the null; PAP sign contested (Senko: down) |
| TL15, profiles | 25–45% | needs adolescence and LPA | reported later; set by TL4 (renewal within months) |
| **P8** (a; b) | .85–.89; −.25 to .10 | .905; +.362 (9 seeds .898; .335) | **counted test** |
| G1 (map; pav) | .05–.21; −.22 to −.06 | +.316; −.428 | prediction only: implied by TL4 (A4) |

**A1. Calibration does not set P8.**
- θ fixes how often classes re-teach. RT_GAIN fixes the *mean* gain on the end test.
- P8 is the *spread* ratio k (identity above). Neither target constrains how the gain is distributed across levels.

**A2. Which way P8 moves is not fixed, but the band is far.**
- **Within class, re-teach widens the spread.** It reuses the lesson gain, which is Matthew-shaped: in the null's maths lessons r(gain, prior level) is +.30, +.42, +.46, +.42, +.56, +.65, +.65, against r(gain, share of limit) of −.05 to −.34. `rate` × `prep` beats (1 − θ/L).
- **Between classes, it narrows the spread**: low-intake classes re-teach more.
- The disclosed numbers do not give the net sign. Reaching the band needs k to fall from 1.35 to ≤ 1.19–1.25.
- **Expected: P8 fails.** A pass would mean the between-class allocation dominates.

**A3. A failure-driven goal state is infeasible.**
- Offline recursion on the null's own weekly standing: S ← 0.9S ± a·max(0, −z), with no feedback of goals on behaviour.
- At a = 3.0 (37× `GOAL_FAIL`), r(day 200, end) is .84 for MAP and .85 for PAV, and G1 is +.80 / −.80.
- Standing is too stable to move goals without tying them to achievement. Hence the unit-level emphasis (context that the task changes), and `GOAL_FAIL` left as it is.

**A4. G1 is implied by TL4 for any achievement-independent source.**
- Drift calibrated to r = [sealed] gives G1_map [sealed] ([sealed] at PALS ρ) and G1_pav −[sealed] (−[sealed]).
- The unit arm dilutes in the same way.
- **Prediction: G1 stays just out** (map ≈ .22–.24 vs ≤ .21; pav ≈ −.28 to −.30 vs ≥ −.22). This does not test either arm.

**A5. Joint feasibility of TL4 and TL5.**
- If the climate-driven state carries all of the renewal within a year, then r_TL5² ≈ a·(1 − r_TL4), where a ∈ [.7, .9] is the lag attenuation squared.
- At TL4 = .60 this gives TL5 ≈ .53–.60, over the band's upper edge. At TL4 = .65 it gives .49–.56.
- So the calibration targets TL4 = .65 ± .03 (true goals) and TL5 in .35–.55. The lower half of TL5, which would allow for perception bias, is infeasible and is dropped.
- WA has no climate path, so `TL4_wa` stays ≈ 1.00, a known gap that is reported.

## Calibration (seed 0, N = 1,500; fitted, not tested; the calibrator prints only its targets)
| Parameter | Status | Value / range | Target |
|---|---|---|---|
| r_T per teacher | fixed (Kaufmann ρ) | N(.65, .14), clipped to [.30, .90] | TL1 checked |
| error split | free | .7/.3 (sensitivity .5/.5, .9/.1) | — |
| P_STEER | fixed (Dahllöf, unverified) | .175 (sensitivity .10, .25) | — |
| D_MIN, D_MAX; frame | free; derived | 30, 60 days; 4 units per 180 days | — |
| θ | calibrated | expected-accuracy units, [.30, .90] | TL3 = .40 ± .05 |
| RT_GAIN | calibrated | [.05, .50] (K18 ≤ .5) | TL10a = +.20 ± .05 |
| σ_u (unit arm), σ_w (drift arm) | calibrated | [0, 1.5]; [0, .8] (null algebra: .43–.51 at .60) | TL4 mean of MAP/PAP/PAV = .65 ± .03 |
| GOAL_CLIMATE_X (each arm) | calibrated | [.05, .40] | TL5 in .35–.55, aim .45 |
| σ_p | free | .5 (sensitivity .25, 1.0) | — |

- **Degrees of freedom.** Teacher: 2 fitted against 2 targets, 1 counted test. Goals: 2 fitted against 2 targets in each arm, 0 counted tests.
- **Procedure:** teacher, a 4 × 4 grid over (θ, RT_GAIN), then bisection along the TL3 contour to TL10a (at most 24 runs); goals, alternate bisections (at most 16 runs per arm).
- **Bracketing:** on share of limit, the null's noisy steering quantile puts 24% of weeks below .20 and 77% below .30, so the target is crossed; the first two runs re-establish the bracket on expected accuracy. σ_w is bracketed by A4; σ_u is bracketed if σ_u = 1.5 gives TL4 < .62.
- **Failure rules.**
  - No grid point within tolerance on both teacher targets: the teacher half is not run, and the record states which target is out of reach.
  - TL3 reached only with `TL3_forced` > .5: treated as a degenerate regime and as not reached.
  - TL4 and TL5 not jointly reached in an arm: that arm is reported as infeasible. If the unit arm is infeasible and drift is not, the record says so.

## Tests (seeds 1–4, N = 1,500; base re-run on seeds 1–4 with this harness version)
| # | Statistic | Band | Null (base seeds 1–4) | Pass rule | Why the fit does not set it |
|---|---|---|---|---|---|
| 1 | P8a r(pre, post); P8b r(pre, post − pre), year 2 | .85–.89; −.25 to .10 | .895/.907/.901/.893; .321/.330/.347/.268 | Both means over seeds 1–4 in band, and P8b in band on ≥ 3 of 4 seeds | A1, A2 |

**Registered predictions (not counted; each holds if its seeds 1–4 mean is in range).**
- Teacher: (a) `TL1_obs` .55–.66; (b) within-class r(re-teach gain, prior level) > +.25; (c) between classes, r(class mean pre, re-teach weeks) < −.30; (h) P8b paired shift within ±2 base SDs (the within-class Matthew shape dominates).
- Goals: (d) under C, G1_map [sealed]–[sealed] and G1_pav −[sealed] to −[sealed] in both arms; (e) G4_wa and G4_map shrink by ×[sealed]–[sealed] against base under C; (f) `TL_icc` ≥ [sealed] in the unit arm and < .03 in drift; (g) `TL4_wa` ≥ .95.
- A miss on (b) or (h) falsifies A2; a miss on (d) or (e) falsifies A4.

**Verdict string.**
`v8a: T <PASS|FAIL> P8 a=<mean> b=<mean> (b in band k/4) | θ=<fit> RT_GAIN=<fit> | G DIAGNOSTIC: unit σ_u=<fit> GC=<fit>, drift σ_w=<fit> GC=<fit> | predictions k/8 | harm: <IDs|none> | C: G1_map <x> G1_pav <y>`

## Adoption and no-harm (seeds 0–4, paired with `patterns-v7k-ee-base-seed{0..4}`)
- **Adoption.**
  - The teacher half becomes the base only if test 1 passes and nothing is harmed.
  - The goal half is not adopted by this registration. Whether a calibrated, untestable state belongs in the base is a question for David, and the data lens (unit-level climate measures) is where its test would come from.
- **Carried IDs:** H1, P13, TF, AT3, AT4, EE1, IL3, KP-g, TG, TK, B2r, LF, N1, P3, S1; also P1 and C4 (C4S, passes 5/5).
- **Harm:** a pattern passing on ≤ 2 of 5 seeds. An edge-sitting pattern is harmed by a paired shift of more than two base SDs toward its edge:
  - **P2_achievement** .786 (SD .015; edge .80). Pacing per class × domain shares class effects across subjects, so the predicted shift is up.
  - **P1_share** [sealed] (SD [sealed]; edge [sealed]).
- **Routes to watch.**
  - P13 .172 (≤ .35): a re-teach just before day 180 resets `last_prac`, so summer loss is predicted to rise.
  - TK and EE1: refutation follows `current_comp`.
  - C4S_bottom .328 (≤ .40): re-teach lessons can form hybrids.
  - AT3, AT4 and H1 through goals, in the goal half.
- **Reported:** LB_ratio (1.80, fails); G2–G4; P2_self_concept.
- **Excluded:** M1, M2, M3, EE2, SP1, LD, LE, P6, P9, C4m; KPa_diff, T1_pass_share, M4_downhill, PS1_spin, PS2_quit, PS2_share.
- **P8 is counted once.** TL9 belongs to it and is reported.

## What failure means
- **P8 fails, the expected case.**
  - The closed loop at a source-sized effect does not undo the Matthew shape. The shape comes from the lesson gain itself (`rate` × `prep`), so P8 is upstream of pacing.
  - Next: a registration on how lessons distribute gain (corrective instruction that reaches those who did not learn: K18 2.8, Stecker's decision rules), or part 3.
  - The teacher loop can still be kept as structure only if it is harmless, and that would need its own adoption rationale.
- **The goal half matches predictions (d)–(g):** context and drift cannot be told apart by any statistic this harness has against a source band. G1's remaining gap is then not goal stability, which leaves the panel's mediation constructs.

## Reported, not counted; caveats
- **Reported, not counted:**
  - sensitivity arms on seed 0 (error split, P_STEER, σ_p, D_MIN/D_MAX);
  - TL9 by year;
  - TL14 under both arms;
  - every pattern's pass count against base.
- **Caveats:**
  - the algebra uses N = 500 null values;
  - the recursion in A3–A4 ignores the feedback of goals on behaviour;
  - the year frame leaves pacing about ±3 weeks per unit, so the loop acts mostly through re-teaching;
  - the steering percentile, the TIMSS share and Bardach's r are secondary.
