# Observation model: printed item-parameter spreads at the model's ages, 1PL vs 2PL, and the IDIO_SD bound (5 Nov 2026)

Item `observation-model` (SCREENED, parameter). OBS_2PL's constants come from one source, TIMSS 2019 G4
(the observation-model study): SD log a .31 (constructed response .25), SD b / SD theta .61, MC
median c .18. Eedi ages 8-11 decided the form (2PL over 1PL by +.0043 nats held out), and IDIO_SD is bounded below .35
(conditional on a 2PL link). The question here: do other printed parameter sets at grades 3-5 agree, and which values
and which model form do they support? No simulator run was made. Calculations: `reviews/2026-11-05-observation-model-calc/`
(`naep_parse.py`, `naep_robust.py`, `naep_g4_summary.json`). The NAEP pages were saved to a working copy only
(public US government tables; the page HTML is dynamic, so a re-fetch is checked by item counts, not hashes).

## Sources

**N. NAEP grade 4 mathematics, combined national and state, published IRT parameters by block and item (NCES NAEP
Technical Documentation; 2019 and 2024; read FULL: every item row of the five subscale tables).**
URLs: `https://nces.ed.gov/nationsreportcard/tdw/analysis/<year>/scaling_irt_g4math_<subscale><year>.aspx`.
- Model per item, read from which parameters are printed: 3PL (c given), 2PL, or GPCM (d thresholds). The response
  function carries **1.7** (the 3PL page's equation alt text: "negative one point seven times a sub j ...").
- Theta scale: each subscale's calibration theta maps to the reporting scale by A theta + B (2019 constants page:
  A = 35.84, 36.57, 25.88, 30.41, 30.28 for number, measurement, geometry, data, algebra). The grade 4 population SD
  in theta units, from the printed 10th-90th percentiles of the 2017 linking sample divided by 2.563 and by A
  (derived), is **0.97-1.04** across the five subscales. So SD b is already close to SD b / SD theta.
- 2013 tables were fetched but my parser picked up only 100 of the 149 item ids, so they are left out.

| NAEP G4 | items | median a [IQR] | SD log a (IQR-based) | SD b (IQR-based; with abs(b) <= 4) | median c |
|---|---|---|---|---|---|
| 2019 3PL (MC) | 139 | 0.91 [0.68, 1.11] | 0.52 (0.36) | 1.39 (1.36; 1.24) | 0.17 |
| 2019 2PL (CR 1-pt) | 52 | 0.78 [0.68, 0.96] | **0.29** (0.25) | 1.48 (1.77; 1.32) | - |
| 2019 GPCM | 51 | 0.57 [0.42, 0.72] | 0.32 (0.40) | 1.04 (0.90) | - |
| 2019 all | 242 | 0.79 [0.58, 1.03] | 0.48 (0.43) | **1.38** (1.40; 1.26) | 0.17 |
| 2024 3PL (MC) | 145 | 1.00 [0.81, 1.29] | 0.43 (0.35) | 1.19 (1.24; 1.01) | 0.19 |
| 2024 2PL (CR 1-pt) | 59 | 0.92 [0.75, 1.05] | **0.25** (0.25) | 1.25 (1.43) | - |
| 2024 GPCM | 46 | 0.64 [0.55, 0.78] | 0.35 (0.25) | 1.15 (1.16) | - |
| 2024 all | 250 | 0.92 [0.72, 1.15] | 0.42 (0.35) | **1.22** (1.27; 1.12) | 0.19 |

**S. Smarter Balanced items as used in California (CAASPP Smarter Balanced Summative 2023-24 Technical Report, Chapter 11
Appendix, Tables 11.A.8-10 and 11.A.22-24, ETS, May 2025; read TABLE: the summary tables only).**
`https://www.cde.ca.gov/TA/tg/ca/documents/sbcaaspptechrpt24apdx11.docx`.

| Grade | items | a mean (SD) | SD log a (derived, lognormal from CV) | b mean (SD) |
|---|---|---|---|---|
| 3 | 36 | 0.70 (0.24) | 0.33 | -0.94 (0.92) |
| 4 | 38 | 0.77 (0.29) | 0.37 | -0.31 (0.66) |
| 5 | 39 | 0.64 (0.25) | 0.38 | -0.13 (0.71) |

Not verified here: which items these 36-39 are (the appendix's item-set definition was not read), the model and scaling
constant (Smarter Balanced is 2PL/GPCM by its own documentation, not read here), and the grade-level theta SD on the
vertical scale. So SD b is in scale units, **not** a ratio to SD theta.

**T. TIMSS 2019 G4 (already registered).** SD log a .31 (MC .32, CR .25), SD b / SD theta .61, MC median c .18.

## What the sources support

1. **Discrimination spread (OBS_LOGA_SD .31, OBS_LOGA_SD_CR .25): supported.** For dichotomous constructed response,
   NAEP prints SD log a .25-.29 in both years and TIMSS .25. All formats together: TIMSS .31, Smarter Balanced .33-.38
   (derived), NAEP .42-.48 raw. NAEP's raw MC value is larger (.43-.52), but its IQR-based value is .35-.36. Its tails
   come from 3PL items whose a and c are traded off in estimation, so the raw SD overstates the true spread. Proposed
   reading: **.31 all formats, .25 CR, with a sourced range of .25-.38**; firm for direction and order of size.
2. **MC lower asymptote (OBS_C_MC .18): supported.** NAEP 3PL median c is .17 (2019) and .19 (2024), and TIMSS .18.
   The two programmes agree.
3. **Difficulty spread (OBS_B_RATIO .61): contested.** NAEP G4, on a theta scale with SD about 1, prints SD b **1.1-1.4**
   (robust 1.12-1.40), about twice TIMSS's .61. Smarter Balanced G3-5 prints .66-.92, but in vertical-scale units with
   the grade SD unread. Eedi's own fit (withheld until published) lies between
   the two. The likely reasons are design. NAEP spans its framework with many items far from the population centre,
   including low-a items with extreme b. TIMSS's theta is the pooled international scale (SD 1.03), against which any
   one country's spread is narrower. Proposed reading: **record SD b / SD theta as a range, .61 (TIMSS) to about 1.3
   (NAEP), graded contested; keep [sealed] as the registered point; and print each row that reads item difficulty (D1_trap,
   D1_interactivity, LC_rho, and any test-reliability row such as P8_rel) with its counterfactual at the NAEP ratio.** The
   simulator's total delta SD would go from .78 logits (.61 x 1.28) to about 1.4-1.8. That lowers the reliability of a
   40-item test, so P8_rel and P8_pre_post_dis would move. This is exactly why the choice must be made before any such
   row is read.
4. **Model form, 1PL vs 2PL: supported by practice, decided by data.** Every programme at these ages with published
   parameters estimates a slope per item: NAEP (3PL/2PL/GPCM), TIMSS (3PL/2PL/GPCM) and Smarter Balanced (2PL/GPCM). MAP
   Growth (Rasch) is the exception. These are operational choices, not held-out comparisons, so they are consistent with
   2PL and test nothing. The held-out evidence is still Eedi's +.0043 nats (floor 10/10). For MC, a 3PL (c about .18) is
   the printed form everywhere, and the simulator already carries it (response.GUESS). Nothing found argues for 1PL.
5. **IDIO_SD (persistent learner x item term, .35): still bounded, not sourced.** No published parameter set can
   identify it: one answer per learner and item. The nearest printed quantity is a fully crossed G-study already in the
   repo. Al-araida & Alshraifin (2022), grade 5 maths, 243 pupils, 12 CR tasks, retest at two weeks
   (`reviews/2026-11-05-occ-sd-source.md` §2A, read FULL by that agent, not re-read here), gives sigma^2(p x t) / sigma^2(p)
   = .356 / .495 = **.72** on rated task scores. That component is persistent across occasions, so it is the right
   *kind*. But it lumps person x component specificity (in the simulator, the per-component theta) with person x task,
   and the tasks are complex rated tasks, not items. So it bounds IDIO plus component specificity from above, and does
   not size IDIO. The simulator's IDIO variance relative to ability is .35^2 / 1.28^2 = .075, far under it, so there is
   no conflict. The Eedi bound (< .35, conditional on a 2PL link and not robust to guessing) stands as the only
   constraint. A source that would size it: a children's maths test given twice without feedback, scored per item
   (candidate, **not read**: "The instability of KwaZulu-Natal Grade 6 learners' mathematics multiple choice test
   responses", catalog.ihsn.org/citations/58887). Or the C4 gap in the atlas (same item twice, no feedback).

## Proposed decisions (for the main session)

- (a) Register SD log a and MC c as **multi-source** (TIMSS, NAEP 2019/2024, Smarter Balanced), with sourced ranges .25-.38
  and .16-.20, under a grade of firm direction and soft size.
- (b) Grade OBS_B_RATIO **contested** (.61 vs about 1.3). Keep .61 as the point. Add a counterfactual print at about 1.25
  for item-difficulty and test-reliability rows. Have the band and value choice for the next registration made by an
  agent blind to those rows' model values.
- (c) Keep IDIO_SD judgement, bounded at < .35. Name the repeated-item source as the upgrade route.
- (d) No new form decision: 2PL (3PL for MC) stands on Eedi's held-out test. The programmes' practice is consistent with
  it.

The item stays SCREENED. This move adds sources, not a screen result, so the ledger event carries no level and is not a
triage (does not apply).

Bears on: observation-model; mechanism observation-measurement.
