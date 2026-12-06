# Judgement parameters: influence, literature and a basis for each (12 Nov 2026)

Read-only review for the learning-model specification release. No value in world.py, constants.yaml or any pinned file
was changed; disagreements go to the fix queue (a working note not in this repository section 0, rows 18-27). Nothing under
a private research file of the programme was read. No held-out target value or pass/miss record was read: the screen reads z-shifts of held-out
statistics only. The machine-readable record (one per constant, 339: the 316 JUDGEMENT settings of the
constant-provenance audit plus the 23 LITERATURE-CALIBRATED ones on the target side) is
`out/audit/judgement-parameters-2026-11-12.json`, written by `judgement_review.py` (`--check` fails if stale).
`out/audit/judgement-parameters-literature-map.json` is the name-to-sources mapping `constant_provenance.py` can read
when it gains a literature field; it has none today, so it was not edited and its `--check` still passes.

## Summary

- **Screen (phase 1).** 149 judgement constants read at world.py's defaults were moved one at a time on spent seed 0
  (patterns.py at N 500 for the 44 held-out statistics; the five evaluator designs at N 400 for 13 comparisons and
  completion). **20 move some output beyond the detection limit** (influence I >= 1); the other 129 do not at this seed
  count. The most influential: `G_STAB`, `S0` (both through the out-of-range fact design (d)), `E_INNER`, `G_PRACTICE`,
  `NOTICE_K`, `Q_RUN`, `REFUTE`, `SKIP_PAV`, `IDIO_SD`, `SSB`, `Q0`, `RATE_B`, `MIS_K`, `PK0`, `SC_MAX`.
  `HALF_MAX` is exactly inert (bit-identical outputs).
- **Literature (phase 2).** Reviewed: the top 40 by influence, the less influential constants for which the
  programme's literature strands already held a published number (stability and lapse terms, permastore, summer
  length, spacing, state carry-over, rapid guessing, the I/E paths, secondary-reading cases), and 33 fitted or
  hand-tuned constants on the target side (85 entries). 46 of them have at least one
  source (26 DOIs, all resolved on Crossref on 12 Nov; topic-term searches only). Among the 62 judgement constants
  reviewed: 3 agree with a published value (`SUMMER_DAYS` grade B, `S0` grade C, plus the target-side `GAME_BASE`), 4 lie
  outside the published range (`G_STAB`, `FAIL_FRAC`, `SP_FAIL`, `STATE_HALF_LIFE`), 19 measure a different construct
  (a conversion is needed before a comparison means anything), and 36 have no direct published estimate.
- **Moved from judgement to literature: 1** (`SUMMER_DAYS`, a calendar fact). Nothing else reaches grade A or B with
  agreement. For release purposes the honest basis of almost every influential setting is still judgement; this review
  replaces "no source searched" with a recorded search, a grade and a reason.
- **Model-limitation divergences (fitted or tuned constants that need an implausible or unreachable value):** 4,
  `V8F_PHI_S`, `GOAL_SCALE`, `V8E2_A` and (judgement, contradicted in form) `SP_FAIL`. Section 5.
- **Influential and unsourced** (I >= 1, grade D): `E_INNER`, `NOTICE_K`, `Q_RUN`, `SKIP_PAV`, `MIS_K`, `PK0`, `SC_MAX`,
  `ANSWER_AI_P`, `G_UNANCHORED`, `G_LESSON`, `PROF_RATE`; on the secondary reading also `GAMMA_R`.

## 1. Design (phase 1; `judgement_screen.py`, committed before any run, three amendments before the runs they affect)

- **Scope.** The 316 JUDGEMENT records: 150 world.py module constants read at defaults (149 numeric, screened; `FAMILY`
  is a structural dict), 112 module constants not read at defaults (switch-gated or stack-only: unscreenable by
  construction at defaults), 6 in-function literals and 4 function defaults (not settable without editing world.py), 18
  evaluator defaults and 26 spec default categories (design and intake defaults).
- **Range rule** (written before any run): logit intercepts -1/+1 logit; probabilities and shares odds x0.5 / x2;
  `SUMMER_DAYS` 56/98 days; zero-valued switches one level (`G_TASK` 0.10, `SC_RESID_TAU` 26 weeks); small counts -1/+1
  (`N_TASK_CLASSES` 6/24); every other rate, weight, slope or half-life x0.5 / x2.
- **Outputs.** T: RMS over the 44 held-out statistics of z = shift / between-seed SD of the N 500 base (seeds 0-9,
  discrimination_v2's construction at the screen's size). E: max |z| over 13 evaluator comparisons (spaced vs massed at
  30 days with and without quitting, restudy vs massed, worked examples overall and top third, leaderboard on attempts
  and immediate, catalogue game vs drill at 30 days, the single pack's immediate and 30-day levels) and C: completion
  (three of them). Influence I = max over levels of max(T / T95, E / E95), the 95th percentiles of the unpaired null
  (all 45 pairs of base seeds). Secondary, added after 18 constants were read (Amendment 2, changes no rank): Tmax, the
  largest single-key |z|, with its own null (I2).
- **Amendments.** (1) held-out statistics at the upper level for all constants; (3) on a shared, half-speed machine,
  the lower level (both output sets) only for the 30 constants ranked highest at the upper level. The lower level beat
  the upper on I for only 3 of those 30 (`S0` by .9, `Q0` and `G_UNANCHORED` by about .2), so the one-sided screen of
  the other 119 is unlikely to hide much.
- **Checks.** The in-process evaluator path reproduces evaluate.py's own base runs on seed 0 exactly (492 of 492
  outputs). Overrides were asserted to take; no module constant is derived from a screened one at import.

## 2. Detection limit at one seed

| quantity | unpaired null mean | 95th percentile (the threshold) | paired placebos (G_PRACTICE x1.01, Q0 +.01) |
|---|---:|---:|---:|
| T (RMS over 44 keys) | 1.40 | 1.76 | 0.84, 0.87 |
| Tmax (one key) | - | 3.57 | 2.08, 2.46 |
| E (max over 13 comparisons) | 2.51 | 3.23 | 1.37, 3.16 |
| C (completion) | - | 2.94 | 0.76, 0.41 |

- Pairing on one seed removes about 40% of the held-out noise (placebo T .84-.87 against an unpaired mean 1.40), so the
  thresholds are conservative for T. For E it removes little: the Q0 placebo's evaluator comparisons moved 3.16 SD
  (quitting draws desynchronise at once), so **an E-only detection between 3.2 and 4.5 is near noise**. Of the 20
  detected constants, 7 are E-only at that level (`Q_RUN`, `REFUTE`, `IDIO_SD`, `Q0`, `PK0`, `ANSWER_AI_P`,
  `G_UNANCHORED`; `Q_RUN` and `Q0` move completion, the most plausible of them) (E7, the top third of design (b), and E1, spaced vs massed, are the
  noisy ones).
- In held-out terms: a shift spread over the statistics is detected from an RMS of about 1.8 base SDs at N 500; a
  shift in one statistic from about 3.6 SDs. The N 500 SDs are a median 1.46 times the full-size ones, so in full-size
  base SDs these are about 2.6 and 5.2.
- Below the threshold reads "not detected at one seed", not "inert". 33 constants have Tmax above Tmax95 against about
  7 expected by chance, so many have small, concentrated effects that one seed cannot rank.

## 3. Influence ranking (top 40 by I; full ranking in the JSON and out/judgement-screen/screen.json)

Columns: I (registered influence), T, Tmax, E, C (section 1), levels run, the held-out keys and evaluator comparisons
moved by at least 3 base SDs (names only), basis, literature agreement and grade (section 4).

| rank | constant | owner | value | I | T | Tmax | E | C | levels | moved (abs z >= 3) | basis | literature | grade |
|---:|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | `G_STAB` | item-memory | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | P7_level_ratio, E10 | judgement | outside range | C |
| 2 | `S0` | item-memory | 1.0 | 4.42 | 0.91 | 2.38 | 14.30 | 0.91 | hi/lo | E10 | judgement | agree | C |
| 3 | `E_INNER` | cognitive-load | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | D1_interactivity, G4_skip, H1_bottom_1101b, E1, E7 | judgement | no direct estimate | D |
| 4 | `G_PRACTICE` | shared | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | D1_interactivity, H1_top_1101b, IAFM_delta, E3 | judgement | different construct | C |
| 5 | `NOTICE_K` | transfer-span | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | TF_ratio | judgement | no direct estimate | D |
| 6 | `Q_RUN` | attribution-persistence | 0.5 | 1.37 | 0.91 | 2.62 | 4.44 | 4.44 | hi/lo | E4, E5 | judgement | no direct estimate | D |
| 7 | `REFUTE` | shared | 0.2 | 1.37 | 1.02 | 2.83 | 4.42 | 0.46 | hi/lo | E7 | judgement | different construct | C |
| 8 | `SKIP_PAV` | goals-behaviour | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | LA_r, P7_level_ratio, E1 | judgement | no direct estimate | D |
| 9 | `IDIO_SD` | observation-measurement | 0.35 | 1.30 | 1.02 | 2.86 | 4.20 | 1.42 | hi/lo | E1 | judgement | different construct | C |
| 10 | `SSB` | attribution-persistence | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | AT1_d, LA_r | judgement | different construct | C |
| 11 | `Q0` | attribution-persistence | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | NWa_r, P4_expert, E1, E13, E4 | judgement | different construct | C |
| 12 | `RATE_B` | response-and-within-task-learning | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | D1_interactivity, NWa_r, P8_pre_post, E7 | judgement | different construct | C |
| 13 | `MIS_K` | misconceptions | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | KPa_intuitive, KPg_gap, LA_r | judgement | no direct estimate | D |
| 14 | `PK0` | chunking | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | P10_var_ratio, E7 | judgement | no direct estimate | D |
| 15 | `SC_MAX` | misconceptions | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | D1_trap, KPa_intuitive, KPg_gap | judgement | no direct estimate | D |
| 16 | `ANSWER_AI_P` | help-seeking-gaming | 0.95 | 1.21 | 1.03 | 2.46 | 3.91 | 1.01 | hi/lo | E7 | judgement | no direct estimate | D |
| 17 | `G_UNANCHORED` | lesson-attachment | 1 / 8 | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | P1_share_1101b, P7_level_ratio, E1, E7 | judgement | no direct estimate | D |
| 18 | `G_LESSON` | lesson-attachment | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | IAFM_theta, IAFM_theta_below_mastery, P7_level_ratio | judgement | no direct estimate | D |
| 19 | `HELP_PROP` | help-seeking-gaming | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | H1_bottom_1101b, P1_share_1101b, E7 | judgement | different construct | C |
| 20 | `PROF_RATE` | chunking | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | NWa_r, E1 | judgement | no direct estimate | D |
| 21 | `SKIP_MAP` | goals-behaviour | 0.5 | 1.00 | 0.86 | 2.96 | 3.23 | 0.81 | hi/lo | E1 | judgement | no direct estimate | D |
| 22 | `FAIL_FRAC` | item-memory | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | LA_r, E10, E7 | judgement | outside range | C |
| 23 | `EXT_VAL` | attribution-persistence | 0.01 | 0.99 | 0.85 | 2.24 | 3.19 | 1.17 | hi/lo | E1 | judgement | no direct estimate | D |
| 24 | `GAMMA_R` | cognitive-load | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | D1_interactivity, P4_expert, TG_routine, E1 | judgement | no direct estimate | D |
| 25 | `TAKEOVER` | chunking | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | LA_r, E2, E6 | judgement | no direct estimate | D |
| 26 | `PEER_SHARE` | peer-help-networks | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | H1_bottom_1101b, IAFM_theta, IAFM_theta_below_mastery | judgement | no direct estimate | D |
| 27 | `GAME_BASE` | help-seeking-gaming | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | H1_bottom_1101b, IAFM_theta, IAFM_theta_below_mastery | fitted-to-targets | agree | B |
| 28 | `FAM_LESSON` | familiarity-recognition | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi/lo | IAFM_delta, IAFM_delta_positive, IAFM_theta | judgement | no direct estimate | D |
| 29 | `ACT_DAYS` | lesson-attachment | 10.0 | 0.92 | 0.97 | 2.63 | 2.96 | 1.01 | hi/lo | - | judgement | no direct estimate | D |
| 30 | `CARELESS` | goals-behaviour | 0.03 | 0.91 | 1.01 | 2.29 | 2.93 | 0.96 | hi/lo | - | judgement | different construct | D |
| 31 | `SKIP_BASE` | goals-behaviour | -3.5 | 0.91 | 0.89 | 2.11 | 2.93 | 0.71 | hi | - | judgement | no direct estimate | D |
| 32 | `HARV_BASE` | goals-behaviour | -6.0 | 0.90 | 0.86 | 2.04 | 2.91 | 0.52 | hi | - | judgement | no direct estimate | D |
| 33 | `AUTOMATED` | shared | 0.75 | 0.89 | 0.92 | 2.58 | 2.88 | 0.45 | hi | - | judgement | no direct estimate | D |
| 34 | `RG_K` | effort-state | 4.0 | 0.89 | 0.91 | 2.15 | 2.88 | 1.06 | hi | - | judgement | no direct estimate | D |
| 35 | `FLOOR_FRAC` | memory-forgetting | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi | D1_interactivity, KPg_gap | judgement | different construct | B |
| 36 | `EX0` | attribution-persistence | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi | AT1_d | judgement | no direct estimate | D |
| 37 | `AB_BETA` | attribution-persistence | 0.02 | 0.87 | 0.75 | 2.01 | 2.81 | 0.78 | hi | - | judgement | no direct estimate | D |
| 38 | `HELP_DECAY` | attribution-persistence | 0.7 | 0.87 | 0.88 | 2.61 | 2.80 | 0.84 | hi | - | judgement | no direct estimate | D |
| 39 | `HARV_WA` | goals-behaviour | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi | P4_expert | judgement | no direct estimate | D |
| 40 | `Q_PI` | attribution-persistence | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | hi | P7_level_ratio | judgement | no direct estimate | D |

Reading the top of the ranking:
- `G_STAB` and `S0` act through design (d), the catalogue game for adult Italian vocabulary, which runs the fact
  paradigm (item memory only) and is out of range by age and domain. On the in-range outputs `G_STAB` moves one
  held-out key (P7_level_ratio, [sealed] base SDs at the lower level). Their influence is real but sits in the extrapolation.
- `E_INNER`, `G_PRACTICE`, `NOTICE_K`, `SSB`, `MIS_K`, `SC_MAX`, `G_LESSON` and `GAMMA_R` move held-out statistics by
  [sealed]-20 base SDs on a single key (N 500 SDs) (D1_interactivity, TF_ratio, AT1_d, KPa_intuitive, KPg_gap, IAFM_theta): these are the
  constants the held-out tests are most exposed to.
- `Q_RUN` and `Q0` are the only constants that move completion beyond the threshold (C 4.4 and 4.1). The evaluator's
  design (a) result is already known to be carried by quitting (fix queue row 12); these two are its levers.

## 4. Literature (phase 2)

Priors were committed first (`out/audit/judgement-parameters-priors-2026-11-12.md`, in an earlier commit), before any
search and before any perturbation had run. Most sources were already read in the programme's literature strands
(`a literature note/`); the table names the strand ("via") in the JSON. Grades: A a direct estimate of
the same quantity at ages 8-11, read in full; B direct, other population or abstract; C a related quantity needing a
conversion; D direction or form only. Agreement compares our value with the published one only when the quantity
matches; "different construct" means it does not, and no verdict on the value follows.

How the priors fared: 32 of the 62 judgement constants reviewed had a prior naming a published range. For 18 the
search found a published quantity of that kind (FSRS stability and lapse terms, the permastore share, summer length,
the AFM learning rate and its spread, rapid guessing, the self-serving bias, the I/E paths, state carry-over, testlet
variance, help after errors, refutation); for 14 it found nothing usable (homework skipping, the peer share of help,
children's attribution shares, an AI's or a friend's answer accuracy as one quantity). The two priors that said "ours
may sit outside" (`FAIL_FRAC`, `SP_FAIL`) were confirmed, and one disagreement was not foreseen (`G_STAB`, 2-20 times
below the FSRS slot it replaces). `STATE_HALF_LIFE`'s prior (1-5 days) was too long: the sources put a state's
half-life under one session.

Constants with at least one source (46):

| constant | basis | value | published value or range | agreement | grade | divergence | sources |
|---|---|---|---|---|---|---|---|
| `CARELESS` | judgement | 0.03 | no single published slip rate; BKT slip is fitted per skill and treated as degenerate above .5 | different construct | D | none | Baker, Corbett & Aleven (2008) doi 10.1007/978-3-540-69132-7_44 |
| `E_INNER` | judgement | 3.0 | working-memory capacity about 4 chunks in adults (3-5), lower in children; no source counts the elements an unmastered school component poses | no direct estimate | D | none | Cowan (2001) doi 10.1017/S0140525X01003922; Cowan (2014) doi 10.1007/s10648-013-9246-y |
| `FAIL_FRAC` | judgement | 0.5 | post-lapse stability as a share of pre-lapse stability (derived at D 5, R .9): .27 at S 2 days, .14 at S 10 days, falling with S | outside range | C | source limitation | FSRS algorithm specification, post-lapse stability S' = w11 D^-w12 ((S+1)^w13 - 1) e^(w14 (1 - R)), defaults w11 1 |
| `FAM_HALF_X` | judgement | 3.0 | long-term recognition share .27-.62 against recall .05-.14 (ratio about 4-5 at 8 years) | different construct | C | none | Bahrick & Phelps (1987), JEP:LMC 13(2), 344-349 doi 10.1037/0278-7393.13.2.344 |
| `FLOOR_FRAC` | judgement | 0.5 | long-term share of a recall gain kept: .05-.14 after 8 years (one training), .40-.76 after many widely spaced sessions; recognition .27-.62 | different construct | B | construct mismatch | Bahrick & Phelps (1987) doi 10.1037/0278-7393.13.2.344; Bahrick, Bahrick, Bahrick & Bahrick (1993) doi 10.1111/j.1467-9280.1993.tb00571.x; Bahrick (1984) doi 10.1037/0096-3445.113.1.1 |
| `GAME_BASE` | fitted-to-targets | -5.5 | gaming 3% of observed time (24% of students ever, 11% over 10% of the time); middle school, one tutor lesson | agree | B | none | Baker, Corbett, Koedinger & Wagner (2004) doi 10.1145/985692.985741 |
| `GOAL_SCALE` | hand-tuned-to-targets | 0.3 | no source measures a common motivation-to-behaviour scale; its targets G2_share (gaming 3% of time) and G1 (goal-achievement r) are published | no direct estimate | D | model limitation | Baker, Corbett, Koedinger & Wagner (2004), CHI 2004 doi 10.1145/985692.985741 |
| `G_PRACTICE` | judgement | 0.04 | about 0.1 logit (2.5 percentage points) per practice opportunity, median across 27 datasets; between-student SD of the rate .015 | different construct | C | construct mismatch | Koedinger, Carvalho, Liu & McLaughlin (2023) doi 10.1073/pnas.2221311120 |
| `G_STAB` | judgement | 3.0 | G_STAB replaces FSRS's e^w8 (11 - D): e^1.872 = 6.50 times (11 - D), D in 1-10, so 6.5-65 (39 at D = 5) | outside range | C | source limitation | FSRS algorithm specification (FSRS-4; Ye, Su & Cao (2022), KDD '22 doi 10.1145/3534678.3539081 |
| `HELP_PROP` | judgement | 0.5 | help sought after an error: .27 (higher prior knowledge) and .11 (lower); ages 14-15, algebra tutor | different construct | C | none | Wood & Wood (1999) doi 10.1016/S0360-1315(99)00030-5 |
| `IDIO_SD` | judgement | 0.35 | person x testlet variance .17-.49 of the ability variance (Grade 4 reading); person x item variance 14-20% of total in G studies (K54) | different construct | C | none | Chang & Wang (2010); Wang & Wilson (2005) doi 10.1177/0146621604271053 |
| `KAPPA_SELF` | judgement | 0.15 | cross paths of achievement on the other domain's self-concept: maths achievement -> verbal self-concept -.21; verbal achievement -> maths self-concept -.27 | different construct | C | none | Möller, Pohlmann, Köller & Marsh (2009) doi 10.3102/0034654309337522 |
| `Q0` | judgement | -4.0 | about 10% of learner-skill pairs quit without mastery before the tenth attempt (44% of early stops); ASSISTments skill builders | different construct | C | none | Kai, Almeda, Baker, Heffernan & Heffernan (2018) |
| `Q_RUN` | judgement | 0.5 | no per-error-run hazard published; the same per-pair quitting share as Q0 | no direct estimate | D | none | Kai et al |
| `RATE_B` | judgement | 0.3 | between-learner spread of learning rate about 15% of the mean (Koedinger), 'inflates by a median of 118%' on re-analysis (about a third of the mean) | different construct | C | none | Koedinger, Carvalho, Liu & McLaughlin (2023), PNAS 120(13), doi 10.1073/pnas.2221311120; Lee, Lichand, Barnard, Klotz, Thille, Kim & Domingue (2026) |
| `REFUTE` | judgement | 0.2 | refutation text vs ordinary text, g = .41 | different construct | C | none | Schroeder & Kucera (2022) doi 10.1007/s10648-021-09656-z |
| `RG0` | judgement | -3.0 | rapid-guess share of responses on low-stakes tests: .4-.8% in maths, .5-3.3% in reading (Grades 2 and 4); about 1% on MAP | different construct | B | none | Welling, Fischer, Thums & Gnambs (2026); Wise & Kingsbury (2016) doi 10.1111/jedm.12102 |
| `S0` | judgement | 1.0 | initial stability after a first rating: 0.21 (again), 1.29 (hard), 2.31 (good), 8.30 (easy) days; adult self-paced flashcard users | agree | C | none | FSRS algorithm specification, FSRS-6 default parameters w0-w3 (open-spaced-repetition wiki 'The Algorithm'); Ye, Su & Cao (2022) doi 10.1145/3534678.3539081 |
| `SP_FAIL` | judgement | 0.85 | a failed retrieval followed by the answer is at least a study: it lengthens retention (factor >= 1); no published model shortens a trace after a failure with feedback (K11) | outside range | B | model limitation | Kornell, Hays & Bjork (2009) doi 10.1037/a0015729; Rowland (2014) doi 10.1037/a0037559; Pashler, Cepeda, Wixted & Rohrer (2005) doi 10.1037/0278-7393.31.1.3 |
| `SP_G2` | judgement | 2.0 | form only: the gain from a spaced success grows as retention at review falls (FSRS; Pyc & Rawson 2009); sizes are item-level flashcard fits or ridgeline patterns, not a component half-life multiplier | no direct estimate | D | none | FSRS algorithm specification (stability increase grows as retrievability at review falls); Cepeda, Vul, Rohrer, Wixted & Pashler (2008) doi 10.1111/j.1467-9280.2008.02209.x |
| `SSB` | judgement | 0.5 | self-serving attributional bias d about .96 overall (US about 1.05); 'children and older adults displaying the largest biases' | different construct | C | none | Mezulis, Abramson, Hyde & Hankin (2004) doi 10.1037/0033-2909.130.5.711 |
| `STATE_HALF_LIFE` | judgement | 10 | lag-1 carry-over of a state given a person intercept .17 (session to session, about every other day); state variance 6% between weeks, 3% between days, 23% within a day (high school ESM) | outside range | B | source limitation | Patall, Steingut, Vasquez, Trimble, Pituch & Freeman (2018) doi 10.1037/edu0000214; Martin, Papworth, Ginns et al |
| `SUMMER_DAYS` | direct-literature | 84 | US summer vacation about 10-12 weeks (70-84 days) | agree | B | none | Cooper, Nye, Charlton, Lindsay & Greathouse (1996) doi 10.3102/00346543066003227 |
| `V8E2_A` | fitted-to-targets | 0.4 | I/E cross paths -.21 and -.27 (standardised, cross-sectional) | different construct | C | model limitation | Möller et al doi 10.3102/0034654309337522 |
| `V8F_AV` | fitted-to-targets | 0.35 | effort on value given self-concept .25-.45 (one Grade 9 study) | different construct | C | source limitation | Guo et al |
| `V8F_BI` | fitted-to-targets | 0.15 | r(test effort, test importance) .79 (Grade 9) | different construct | C | unresolved | Penk & Richter (2017), as recorded in K35/K42 |
| `V8F_BV` | fitted-to-targets | 0.05 | the value behind test-taking effort is the test's importance, not subject value (K42) | different construct | C | none | Penk & Richter (2017), German Grade 9, N 42,298 (as recorded in K35/K42) |
| `V8F_CP` | fitted-to-targets | 0.3 | within-class r(support, value) .18-.29 | different construct | C | construct mismatch | Lazarides, Gaspard & Dicke (2019), Learning and Instruction 60 doi 10.1016/j.learninstruc.2018.01.012 |
| `V8F_PHI_S` | fitted-to-targets | 0.82 | within-person carry of intrinsic value at a 4-month lag .17-.76 (the VS6 band, Paschke); session-to-session carry .17 and about 0 by the next week (ESM, high school) | different construct | B | model limitation | Paschke, Steinmayr, Mertens, Neubauer & Spinath (2025) doi 10.1111/cdev.70028; Patall et al doi 10.1037/edu0000214 |
| `V8F_WC` | fitted-to-targets | 0.12 | class-level support -> interest beta .16-.76 (C2 band) | different construct | C | construct mismatch | Lazarides, Gaspard & Dicke (2019), Learning and Instruction 60 doi 10.1016/j.learninstruc.2018.01.012 |
| `STAMINA` | fitted-to-targets | 0.2 | decline in proportion correct from the first to the second 18-minute block of a part | agree | B | source limitation | TIMSS 2019 Grade 4 published item-block tables (first vs second block of a part), as read in K50 |
| `V8E2_LAM` | fitted-to-targets | 0.5 | contextual (class-mean) coefficient about -.2 to -.3 given own achievement; ratio to the individual path about -.35 to -.6 (derived across studies) | different construct | C | construct mismatch | Fang, Huang, Zhang, Huang, Li & Yuan (2018) doi 10.3389/fpsyg.2018.01569 |
| `V8E2_PHI` | fitted-to-targets | 0.15 | r(maths, verbal self-concept) about .27 before Year 7 | different construct | C | construct mismatch | Möller et al doi 10.3102/0034654309337522 |
| `V8E2_PHI_I` | fitted-to-targets | 0.86 | as V8F_PHI_S: within-person carry .17-.76 at about 4 months; near 0 week to week in ESM data | different construct | C | construct mismatch | Paschke et al doi 10.1111/cdev.70028 |
| `V8E2_TAU` | fitted-to-targets | 36.0 | 1-year self-concept stability .66-.78 (latent), lower at younger ages | different construct | C | construct mismatch | Marsh, Guo, Pekrun, Lüdtke & Núñez-Regueiro (2024) doi 10.1007/s10648-024-09887-w |
| `V8E2_WB` | fitted-to-targets | 0.4 | achievement -> later intrinsic motivation paths about .09-.14 (Grades 1-4, latent) | different construct | C | construct mismatch | Garon-Carrier et al doi 10.1111/cdev.12458 |
| `V8E2_WPC` | fitted-to-targets | 0.13 | class-level beta of mean perceived support on interest .16-.76 (band) | different construct | C | construct mismatch | Lazarides, Gaspard & Dicke (2019), Learning and Instruction 60 doi 10.1016/j.learninstruc.2018.01.012 |
| `V8E2_WPU` | fitted-to-targets | 0.39 | as V8E_WP | different construct | C | construct mismatch | Lazarides, Gaspard & Dicke (2019), Learning and Instruction 60 doi 10.1016/j.learninstruc.2018.01.012 |
| `V8E4_AV` | fitted-to-targets | 0.45 | effort on value given self-concept .25-.45 (one Grade 9 study) | different construct | C | source limitation | Guo et al |
| `V8E_PHI_I` | fitted-to-targets | 0.86 | as V8E2_PHI_I | different construct | C | construct mismatch | Paschke et al doi 10.1111/cdev.70028 |
| `V8E_WB` | fitted-to-targets | 0.13 | as V8E2_WB | different construct | C | construct mismatch | Garon-Carrier et al doi 10.1111/cdev.12458 |
| `V8E_WP` | fitted-to-targets | 0.44 | within-class r(perceived support, value) .18-.29 at grade 5 | different construct | C | construct mismatch | Lazarides, Gaspard & Dicke (2019) doi 10.1016/j.learninstruc.2018.01.012 |
| `V8F_CA` | fitted-to-targets | 0.25 | achievement -> later motivation .09-.14; r(value, prior achievement) <= .32 | different construct | C | construct mismatch | Garon-Carrier et al doi 10.1111/cdev.12458 |
| `V8F_CS` | fitted-to-targets | 0.2 | within-person occasion r(competence, value) .33-.77 (EY4 band) | different construct | C | construct mismatch | Paschke et al doi 10.1111/cdev.70028 |
| `V8F_HS` | fitted-to-targets | 0.5 | 1-year value stability .43-.8 (VS9 band, four sources); trait (random-intercept) share large at Grades 2-4 | different construct | C | construct mismatch | Paschke et al doi 10.1111/cdev.70028 |
| `V8F_WT` | fitted-to-targets | 0.76 | latent r(self-concept, intrinsic value) .59-.85 (EY1 band); random-intercept r .70-.89 | different construct | C | construct mismatch | Paschke et al doi 10.1111/cdev.70028 |

No direct published estimate (39; each is a model-internal weight, scale or rule, or a quantity no source was found
for): `AB_BETA`, `ACT_DAYS`, `ANSWER_AI_P`, `AUTOMATED`, `EX0`, `EXT_VAL`, `FAM_LESSON`, `GAMMA_L`, `GAMMA_R`, `G_LESSON`, `G_UNANCHORED`, `HALF_MAX`, `HARV_BASE`, `HARV_WA`, `HELP_DECAY`, `MIS_K`, `MS_W`, `NOTICE_K`, `PEER_SHARE`, `PK0`, `PROF_RATE`, `Q_PI`, `RG_K`, `SC_A`, `SC_C`, `SC_MAX`, `SKIP_BASE`, `SKIP_MAP`, `SKIP_PAV`, `STAB_W`, `TAKEOVER`, `V8E2_PSI`, `OPT0`, `OPT_SLOPE`, `V8E2_AS`, `V8E2_KB`, `V8E2_SIGMA`, `V8E4_ES`, `V8F_CA95`.

## 5. Fitted and hand-tuned constants: the research is a target, not a setting

For these the review records (a) the targets the value was fitted or tuned to (`fitted_or_tuned_to`), (b) whether the
literature gives a direct estimate of the same quantity (`direct_estimate_exists`) and (c) the class of any divergence
(`divergence`). Basis counts over all 339 records: fitted-to-targets 32 (the 23 literature-calibrated, eight of the nine
tuned-hazy constants, and `GAME_BASE`, refit on G2_share), hand-tuned-to-targets 4 (`GOAL_SCALE`, `SC_A`, `SC_C`,
`V8E2_BV`), direct-literature 1, judgement 302. Of the 36 fitted or tuned constants, 33 were reviewed (`V8E2_BV`, and the off placeholders `US_RATE` and `US_G`, were not); a direct
estimate exists for 5 (`STAMINA` and `GAME_BASE`, which agree by construction; `V8F_PHI_S`, `V8E2_PHI_I`, `V8E_PHI_I`,
whose sources measure state carry-over at other lags). Divergence classes over all 85 reviewed entries: 20 construct
mismatch (mostly effective weights that only the model's dynamics turn into the published correlation), 6 source
limitation, 6 unresolved, 4 model limitation, 49 none.

**Model-limitation divergences (findings for the release, not values to change):**

1. `V8F_PHI_S` (.82 weekly, v8f/v8g stacks). Fitted to VS6, Paschke et al. 2025's within-person carry of intrinsic value
   over about four months (band .17-.76, centre .46); the chosen point leaves VS6 at .190, 3% above its floor. A weekly
   AR(1) of .82 decays to about .03 over 17 weeks; reaching .46 would need about .955 a week, while experience-sampling
   data (Patall et al. 2018; Martin et al. 2015) put week-to-week carry near zero. One state is being asked to be both
   the fast daily state and the slow within-person deviation: the value mechanism needs two time scales.
2. `GOAL_SCALE` (.3, all configurations). Hand-tuned on G2_share and self-concept recovery; G1 (goal-achievement
   correlations) fails at .3 and G1R fails 0 of 4, because goals barely move (start-to-end rank r .97-1.00). No value of
   the scale can reach the target; the goal dynamics are mis-specified.
3. `V8E2_A` (.40, stacks). On grades every A in .15-.40 leaves the DC far rows out: the far contrast is insensitive to the
   parameter that is meant to set it.
4. `SP_FAIL` (.85, judgement, all configurations). Not fitted, but its form is contradicted: with the answer shown, a
   failed retrieval is at least a study (Kornell et al. 2009; Rowland 2014; Pashler et al. 2005), while the rule shrinks
   the half-life on every failed first-of-day retrieval, collapsing the effective half-life to about 20 days against
   6.5 months (memory audit s4, s6). In the screen its upper level (.92) moved one held-out key by 4.3 SDs.

## 6. Rationale for the rest (phase 3)

Every JUDGEMENT record carries `rationale_class` and a one-line `rationale`:

| class | count | meaning |
|---|---:|---|
| not read at defaults | 112 | switch-gated or stack-only; cannot move a default output; influence belongs to the switch's study |
| insensitive across range | 104 | I < 1 and no single key beyond Tmax95 at the screened levels: judgement is adequate at this resolution |
| needs a source | 45 | influential (I >= 1), or a secondary single-key shift beyond Tmax95, or reviewed and found unsourced while influential |
| convenience default | 44 | evaluator design defaults, curriculum policies and the 26 categorical spec defaults |
| structural assumption | 7 | coupling loadings, the shared learner factor, `FAMILY`, `HALF_MAX`, `mis_set`'s frozen SPILL |
| scale choice | 4 | evaluator plausible-world brackets and the initial self-concept spread |

One literal is flagged although it could not be screened: the starting level `0.12 k_tilde exp(0.2 h)` sets every
learner's initial knowledge and the forgetting floor's lower bound, has no source (prior-spread audit) and is likely
influential; it needs a code switch to be screened.

## 7. Compute, files, limits

- 382 runs (191 patterns.py at N 500, 191 evaluator jobs at N 400): 10.9 CPU hours, nice 15, two workers, spent seed 0
  (perturbations) and 0-9 (base), on a machine shared with other agents. Raw runs in `out/judgement-screen/runs/`
  (gitignored); aggregate `out/judgement-screen/screen.json`.
- Files: `judgement_screen.py` (design and amendments in its docstring), `judgement_review.py`,
  `out/audit/judgement-parameters-priors-2026-11-12.md`, `out/audit/judgement-parameters-literature.yaml`,
  `out/audit/judgement-parameters-2026-11-12.json`, `out/audit/judgement-parameters-literature-map.json`.
- Limits. One seed per setting; an E-only detection near the threshold may be noise (section 2). Influence is local
  (one at a time around the current defaults); interactions are not screened. Several sources were read through the
  programme's strands at the level those strands record (ABS or SECONDARY is marked); the FSRS defaults come from its
  specification page, which has no DOI. A literature "agree" says the value sits in a published range for the same
  quantity; it does not validate the mechanism.
