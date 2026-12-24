# Estimand-matching audit: ten rows

Reviewer: claude/unspecified, 4 Nov 2026. Brief: (the eight `pending_estimand_audit` rows of
`targets.STAGED_MAPPING_1`) and (V8E_r_value_pre, V8E_ach_to_value); the objections are those of
`reviews/2026-11-04-adversary-mapping-flags-ruling.md`. Nothing in `targets.yaml` or code was edited.

## Blindness

Read: PLAYBOOK §1, §4.1, §5b; the ten `targets.yaml` entries; `targets.py` STAGED_MAPPING_1; the harness functions
in `patterns.py` (z3_assistance, v5b_patterns, p3_far_transfer, kp_end and helpers, la_formats/halves, v6b_end,
at5_mindset, v8e_stats, the P8 lines and the day-180 snapshot) and `world.py` (test_score, the quit counters);
the adversary ruling; [`reviews/2026-11-04-mapping-flags-ruling.md`](2026-11-04-mapping-flags-ruling.md) for its citations and proposed bands;
the maintainer's dataset index. Not opened: out/ (except as below), traces/, STATUS.md, a working note not in this repository, RESULT files,
a separate study.

**Two exposures, disclosed.** (1) ledger text (named in the brief) quotes two simulator values for
ach_to_value. (2) A `grep` of [PREREGISTRATION.md](../PREREGISTRATION.md) for row names printed lines that carry simulator values for
several of these rows. No band, verdict or harness condition below uses or refers to any simulator value; every
number here is from a source, derived from a source's printed numbers, or a structural property of the code.
A reader who wants this audit fully blind should have a second reader re-derive the bands from the sources below.

## Sources, as read by me today (DOIs resolved at api.crossref.org, title and first author matching)

| Source | Read level | Copy |
|---|---|---|
| Feng, Heffernan & Koedinger 2009, 10.1007/s11257-009-9063-7 | FULL (§4.1-4.4, Tables 1-7, footnotes 9-15) | CMU figshare 6469778 |
| Fritz et al. 2023, 10.1007/s10648-023-09753-1 | FULL (definition, Tables 4-5, moderators, Discussion) | Springer OA PDF |
| Sala & Gobet 2017, 10.1177/0963721417712760 | FULL | Europe PMC PMC5724589 |
| Sala & Gobet 2016, 10.1016/j.edurev.2016.02.002 | ABSTRACT | OpenAlex |
| Bao & Redish 2006, 10.1103/PhysRevSTPER.2.010103 | pp. 5-6 | arXiv physics/0207069 |
| Steinberg & Sabella 1997, 10.1119/1.2344625 | NONE (closed) | - |
| Simonsmeier et al. 2022, 10.1080/00461520.2021.1939700 | ABSTRACT (repository handle returns 500 today); rAG -.263 [-.370, -.149] is SECONDARY for me (batch D's FULL read) | OpenAlex |
| Burnette et al. 2013, 10.1037/a0029531 | FULL (Tables 2-3, goal-operating text) | Finkel faculty page PDF |
| Yeager et al. 2019, 10.1038/s41586-019-1466-y | FULL main text (Results, Methods) | Europe PMC PMC6786290 |
| Sisk et al. 2018, 10.1177/0956797617739704 | ABSTRACT (no numbers in it) | OpenAlex |
| Rodriguez 2003, 10.1111/j.1745-3984.2003.tb01102.x | ABSTRACT (closed; no OA copy) | OpenAlex |
| Garon-Carrier et al. 2016, 10.1111/cdev.12458 | FULL (accepted manuscript: Method, Table 2, Figure 2) | Goldsmiths repository 20661 |
| Lepper et al. 2005; TIMSS 2019 App. 16A | not re-read | - |

## Conventions used for every band

- A band is rounded once, from the source's unrounded printed values; "derived" marks anything computed.
- **CI or PI.** Where a source estimates one population (a single study, a cohort), its 95% CI is the band. Where it
  is a heterogeneous meta-analysis and prints a 95% prediction interval, the PI is the band: it is the source's own
  statement of where a new population's true value falls, which is what a simulated cohort is, and the CI of the
  mean is not (the adversary's G4 objection). Where a heterogeneous meta-analysis prints no PI, a CI band is labelled
  **mean-matching** and is weaker.
- A band built from two point estimates (no interval) is called an envelope, not an interval.

---

## [sealed] Z3_increase

| Field | Source (Feng 2009, help model) | Harness (z3_assistance) |
|---|---|---|
| Population, age | Grade 8, two Massachusetts middle schools (391, 04-05) and Worcester (616, 05-06); about 13-14 | simulated, year 2, about 9.5-10.5 (OFF) |
| Exposure | ASSISTments use Sept-May, about 9 sessions; mean 147 originals (SD 60) and 88 (SD 42); students with < 39 excluded | every year-2 maths attempt (day >= 180), no minimum, no volume cap |
| Outcome, instrument | 8th-grade MCAS raw score (0-54), May; reliability not stated | simulated 40-item CR end-of-year-2 test |
| Window, lag | logs to the May test of the same year | year-2 logs to the end-of-year-2 test |
| Unit, denominator | Pearson r of LOO-adjusted predictions with MCAS (fn 11); increment = help r - lean r | Pearson r of in-sample OLS fit; increment = full r - baseline r |
| Baseline | IRT_Proficiency_Estimate: Rasch on original questions, item difficulties from 14,274 students (2004-08), as P(correct) at average difficulty | raw unaided-correct share (correct and help == 0), no difficulty adjustment |
| Added predictors | stepwise (enter p <= .05): 04-05 entered Avg_Hint_Request and Hint_Request_Count (Table 4; bottom-out did not enter); 05-06 four variables | forced entry: share of attempts with any help; share with bottom-out |
| Estimator | stepwise OLS, LOO cross-validated predictions | OLS, in-sample, N 1,500 |
| Observed / latent | observed MCAS; IRT-estimated predictor | observed test; raw-share predictor |
| Claim type, aggregation | performance (observed test); proficiency compensatory over items | performance; share pooled over items |
| Uncertainty | none printed; lean vs help paired t on absolute deviations p = .031 (04-05), p < .001 (05-06) | MC SD per seed .0027 (targets.yaml) |

Printed: 04-05 lean .733, help .765 (Table 2); 05-06 lean .784, help .818 (Table 6). Increments .032, .034.
Derived SE (Steiger's dependent-correlation variance, with r(lean prediction, help prediction) = sqrt(R2_lean /
R2_help) = .958 and .959 from the printed R2 .537/.585 and .615/.669): .0098 and .0070, so 95% CIs [.013, .051]
and [.020, .048]; inverse-variance pooled .033 [.022, .045].

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** The harness must compute: a Rasch (or known-difficulty) proficiency on
year-2 first attempts as the baseline; the help model as baseline plus mean hint requests per attempt, hint count
and bottom-out share (stepwise at p .05, or forced and declared); LOO (PRESS) predicted r for both; the volume
matched to Feng (subsample each learner to the source's item count, at least 39), because the increment depends on
how much the baseline already explains, and the harness's lean r must be reported beside the increment (the source's
is .73-.78). **Band (.01, .05)**: the union of the two derived per-year CIs, lower edge .0128 and upper .0512 rounded
once; point .033. This replaces the proposed (0, .07), whose upper edge was judgement. The derived SE rests on an
in-sample R2 ratio applied to LOO correlations: declared. Stays OFF-age.

## [sealed] G4_map

| Field | Source (Fritz 2023, mastery-approach) | Harness (v5b_patterns) |
|---|---|---|
| Population, age | 51.5% university, 45.5% secondary, one elementary study (Mendoza-Napoles 2022, 2 ES) | simulated 8.5-10.5 |
| Exposure | personal goals (84.7%), classroom structures 7.4%, teacher 6.1% | latent mastery-approach goal at end of run |
| Outcome, instrument | academic dishonesty: "cheating behaviors in academic institutions ... by breaking academic rules"; self-report 90.2%, intention 5.5%, behavioural 4.3% | year-2 answer-harvesting rate (answering wrong on purpose to be shown the answer), logged |
| Window | cross-sectional (all but one study; that study's three waves treated as dependent cross-sectional r) | goal at run end vs harvesting over year 2 |
| Unit | z-to-r back-transformed average true effect | Pearson r over learners |
| Adjustment | none; measure type did not moderate mastery-approach (it moderated performance-approach/avoidance); reliability not a moderator | none |
| Estimator | three-level random-effects meta-analysis; meta-regression for level | Pearson r |
| Observed / latent | observed, uncorrected (mean alpha goals .80-.81, dishonesty .82) | latent goal, counted rate |
| Claim type | state-like trait correlation | same |
| Uncertainty | Table 4: r -.169, CI [-.204, -.133], **PI [-.354, .030]**, I2 64.6% + 22.0%; Table 5 primary r -.019 [-.158, .121], SE .07, n = 2 ES | MC SD .0302 |

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** Read the goal through a readout at the source's reliability (.80; the
harness's own PALS figure .85 is an alternative, declared) instead of the latent goal. **Band (-.35, .03)**, the
printed Table 4 PI; the primary-level row (-.16, .12) is reported beside it and overlaps it on (-.16, .03). The
proposed (-.16, .12) is a meta-regression CI for one study's subgroup mean, not a range for a new population.
Level-1 question for the maintainer, not an estimand fix: harvesting is gaming a tutor; whether it is "breaking
academic rules" in Fritz's definition is not settled by the source.

## [sealed] P3_d10

| Field | Source (Sala & Gobet 2017; 2016 abstract) | Harness (p3_far_transfer) |
|---|---|---|
| Population, age | "children and young adolescents"; no range given | simulated, from day 180 (year 2) |
| Intervention | school chess instruction, varying duration (2016: duration b .0038, p < .05) | chess practice, 4 attempts a day for 50 school days |
| Comparison | chess: mostly passive controls; **one** active-control study, "minimal effects: 0.10 SD", no CI; active-control music 0.03 [-0.07, 0.12] k 54 and WM 0.05 [-0.05, 0.15] k 40 are other training families, "overall" (cognitive and academic) | active control (typing), individual 50/50 randomisation |
| Outcome | per-domain SMD: maths 0.38 [0.23, 0.53], literacy 0.25 (all controls) | maths + verbal composite gain |
| Window | post-test after programmes of varying length | 50 school days |
| Unit | "overall differences in standard deviations between treatment and control" | gain difference / SD of the composite at day 50 |
| Estimator | meta-analytic mean (model not stated in 2017) | difference in mean gains |
| Uncertainty | none for the single active-control chess study | MC SD .0154 |

**Verdict: NO-MATCHABLE-SOURCE (report-only).** No printed interval exists for chess against an active control,
and the music and WM intervals are a different intervention family; their union (-.07, .15) transfers a family,
not an estimand. Report the harness value beside the one active-control chess study (0.10, no interval) and the
two active-control intervals as context. Data that would produce the target: a randomised chess-instruction trial
with an active control at ages 8-11, a maths outcome and a stated duration. The maintainer's dataset index lists none (C18 has no chess
trial). Jerrim et al. 2017, J. Human Resources (10.3368/jhr.53.4.0516.7952r), a chess RCT in England, is the
candidate to read; I could not reach its abstract and state nothing about it.

## [sealed] KPa_intuitive

| Field | Source (Steinberg & Sabella 1997 via Bao & Redish pp. 5-6) | Harness (kp_end) |
|---|---|---|
| Population, age | engineering physics students, University of Maryland | simulated 8.5-10.5 |
| Item | ONE everyday-framed Newton's-first-law item (elevator); 54% correct, 36% the intuitive "cable force greater" answer | every everyday-framed trap item of 10-11 maths misconception components |
| Statistic | 36/46 = .78 of errors (derived) | intuitive answers / all wrong answers, pooled over items, components and learners |
| Window | after instruction (course timing not in Bao & Redish) | year end, on a branch |
| Denominator | wrong answers to one item | wrong answers pooled (error-weighted across items) |
| Instrument | multiple choice; option count not given in Bao & Redish | 5-option MC, one keyed and one lure option |
| Uncertainty | N not printed in Bao & Redish; N = 28 is from Redish 2003 via K16, not verified by me | MC SD .0066 |

**Verdict: NO-MATCHABLE-SOURCE (report-only).** One item, one section, another domain and age, and an N I cannot
verify: the proposed floor .50 (a Wilson bound on about 10 of 13, reproduced as [.50, .92]) rests on that N. The
most the source supports is an ordering, "intuitive answer above the chance share among errors (1/4 with four wrong
options)", still OFF-age. Data that would produce a matched target: option-level answers at ages 8-11 with an
intuitive-lure label per item, computed per item as a distribution. The maintainer's dataset index: `eedi-neurips2020` (on disk) carries
the option chosen; the labels would come from the Eedi Misconceptions Graph (licence UNVERIFIED in the atlas), and
any coding of "intuitive" needs a validated coder per CLAUDE.md before it is a target.

## [sealed] P8_pre_gain

| Field | Source (Simonsmeier 2022) | Harness (patterns.py, P8 lines) |
|---|---|---|
| Population, age | pooled; no moderation by age or level (K21, not re-read) | simulated year 2 |
| Exposure | learning phases of the primary studies (mostly short) | 180 school days |
| Instrument | knowledge tests with a fixed maximum (NG requires one), same or comparable pre and post | 40 random CR items per learner on components taught so far: the pre pool is a subset of the post pool, items differ by learner |
| Statistic | rNG: r(pre, (post - pre)/(max - pre)) (Hake); rAG: r(pre, post - pre) also reported | r(pre, post - pre), proportion correct: AG |
| Exclusions | not stated in what I read | none; NG would drop pre = 1 |
| Adjustment | none (three NG and one AG study allowed intelligence control) | none |
| Estimator | random-effects mean r | Pearson r |
| Observed / latent | observed, corrected for unreliability only where reported | observed, uncorrected |
| Uncertainty | rNG -.059, CI [-.150, .034], **PI [-.688, .621]**, I2 96.9% (abstract confirms the PI); rAG -.263 [-.370, -.149] (SECONDARY) | MC SD .0539 |

**Raw vs normalised gain.** Both statistics carry pre on both sides. For AG, cov(pre, post - pre) = cov(pre, post)
- Var(pre), and Var(pre) includes pre-test error variance, so test noise alone pushes rAG negative; reliability
correction does not remove a shared-error term. NG divides by 1 - pre: it inflates high scorers' gains, rises without
bound as pre approaches 1, and needs pre = 1 dropped, so its value depends on the ceiling share and the exclusion
count. The source's own two numbers show the choice is worth about .2 (-.263 vs -.059). Neither is coupling-free;
the match is to compute the one the band comes from, on a test like the source's.

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** The harness must: give one fixed form at both waves spanning year 2's
content (`form=`, `upto=` the last year-2 component), so the maximum and the items are the same; compute rNG with
max 1, dropping pre = 1 and reporting the count; report beside it rAG, the pre distribution (mean, SD, share at or
above .95), the form's split-half reliability at both waves, and the true-score version r(theta_pre, theta_post -
theta_pre) as the diagnostic that separates learning from coupling. **Band (-.69, .62)**, the printed PI: it
constrains almost nothing, so the row is in practice **diagnostic**. The CI (-.15, .03) would be the band only under
mean-matching, which an I2 of 96.9% argues against. If the AG statistic is kept, its mean-matching band is
(-.37, -.15), SECONDARY. Data: the maintainer's dataset index lists ECLS-K:2011 (IRT thetas, no fixed maximum, so AG only) and
`clements-sarama-lt` (preK-K).

## [sealed] AT3_quit

| Field | Source (Burnette 2013, Table 2 "Helpless") | Harness (v6b_end) |
|---|---|---|
| Population, age | ages 5-42 (37% school age 5-17, 49% university); 68% academic domains | simulated, both years |
| Exposure | implicit-theory self-report (mean alpha .80), assessed or manipulated | latent mindset, no error |
| Outcome | helpless-oriented strategies, mostly self-report (mean alpha .79) | maths practice days ended by quitting after a failed attempt |
| Window | not reported per estimate | cumulative over years 1 and 2 (registration says year 2) |
| Denominator | none (a correlation of scales) | days with any maths practice, `max(prac_days, 1)`: non-practisers get rate 0; days with more failures give more chances to quit |
| Adjustment | none; ego threat moderates (B -.096; printed -.247 / -.313 under no threat / threat) | none |
| Estimator | random-effects mean r (Lipsey & Wilson); rc by Hunter-Schmidt | Pearson r |
| Observed / latent | r observed; rc corrected for both sides | latent predictor, counted outcome |
| Uncertainty | k 19, n 10,093, r -.238 [-.293, -.182], rc -.323, I2 85.0%; no PI printed | MC SD .024 |

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** The harness must: read mindset at reliability .80; use the year-2 window
from the stored day-180 snapshot (quit_y1, prac_y1) or the per-day year-2 records; drop learners with no year-2
practice days instead of `max(..., 1)` and report the count; report beside it quits per failed attempt (a hazard
given failure), because a per-day share counts exposure to failure as well as the response to it. **Band (-.29,
-.18)**, the printed CI, labelled mean-matching (I2 85%, no PI). A latent-vs-latent version would compare with rc
-.323 (no interval printed). The year-2 window is the registration's choice, not a source quantity; the main
residual mismatch is behavioural quitting against self-reported strategies.

## [sealed] AT5_d (a dose)

| Field | Source (Yeager 2019; Sisk 2018) | Harness (at5_mindset) |
|---|---|---|
| Population, age | US ninth graders, 65 schools; Sisk pooled | simulated, day 200 of year 2 |
| Dose | lower achievers' self-reported fixed mindset B -0.38 [-0.31, -0.46], SMD 0.33, n 5,650, at the end of session 2; higher achievers' change not in the main text | +1.0 latent SD to every treated learner, permanent |
| Timing | two sessions, start of ninth grade; GPA at its end | day 200 to the end of year (160 days) |
| Randomisation | individual, within school | half of each class |
| Outcome | core-course GPA (0-4.3); Sisk: achievement as coded | 40-item maths test, form 6203 |
| Subgroups | lower = GPA at or below the school median before assignment | bottom vs top third of a prior test |
| Unit | coefficient / control group's raw SD | difference / SD of all learners |
| Estimator | ITT, pre-registered mixed model with school | difference in means |
| Uncertainty | lower .11 (B .10 [.04, .16], s.e. .03); higher .01 (B .01 [-.03, .06]); interaction B .09 [.01, .17]; Sisk d .08 [.02, .14] (SECONDARY) | MC SD .0592 |

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** Dose: `b.mindset[treat] += 0.33 / sqrt(rho)`, rho the mindset measure's
reliability, not in the main text, so 0.33 is the lower bound (an observed-scale SMD understates a latent shift);
applied to all treated learners, declared, since only the lower achievers' change is printed. Harness: control-group
SD; median split on the prior test; the effect in the lower half compared with Yeager's lower achievers.
**Band for the lower half ([sealed], [sealed])** (derived: B's CI times .11/[sealed]); upper half ([sealed], [sealed]). AT5_d overall has no
Yeager overall estimate in the main text; against Sisk (.02, .14) it is mean-matching with no dose behind it.
Declared: GPA is not a test (grades also reflect work completed), grade 9 is OFF-age, and the dose is applied
mid-year, not at the year's start. Data: the maintainer's dataset index lists the National Study of Learning Mindsets (candidate;
Yeager's trial).

## [sealed] LA_r

| Field | Source (Rodriguez 2003, abstract) | Harness (la_formats) |
|---|---|---|
| Population, age | not in the abstract | simulated 8.5-10.5 |
| Design | 29 studies, 56 correlations of the same persons' MC and CR scores; stem-equivalent as moderator | the same 20 (or 40) maths items in both formats, same sitting, no memory between formats |
| Statistic | true-score correlation (disattenuated) | r(MC mean, CR mean) / sqrt(product of Spearman-Brown odd/even reliabilities) |
| Reliability used | not in the abstract | split-half, same sitting |
| Estimator | random-effects synthesis | Pearson r, corrected |
| Uncertainty | none: "approaches unity" | MC SD .0091 |

**Verdict: NO-MATCHABLE-SOURCE until the full text is read (report-only).** The estimand matches in structure
(stem-equivalent, disattenuated), so once Rodriguez's printed stem-equivalent mean and interval are read it becomes
MATCH with that CI as band. ">= .90" is a reading of a phrase. Breuer 2023's uncorrected .85 would compare with
LA_r_raw, not LA_r. The maintainer's dataset index lists no stem-equivalent dataset (a gap); the route is the article itself, a library
request.

## 9. V8E_r_value_pre

| Field | Source (Garon-Carrier 2016, Table 2) | Harness (v8e_stats) |
|---|---|---|
| Population, age | Quebec ELDEQ cohort; G1 mean 85.8 months, G2 8.10 y (N 1,451), G4 10.14 y (N 1,334) | simulated, start of year 2, about 9.5 |
| Exposure | intrinsic motivation in maths, 3 ESMS items by interview, 4-point (alpha .75-.81, grades 1-3) | latent maths value read at reliability .80 |
| Outcome | individually administered test: NKT (G1, alpha .79), CAT (G2 .76, G4 .81) | 40 fresh items on components taught so far; reliability not stated |
| Window | concurrent | concurrent (value just after the summer, pre-test) |
| Statistic | Pearson r: G1 .13, G2 .11, G4 .22 (FIML) | Pearson r |
| Adjustment | none | none |
| Observed / latent | observed both sides | readout value, observed test |
| Uncertainty | none printed; derived Fisher CIs G2 [.06, .16], G4 [.17, .27] | not stated |

**Verdict: MATCH-AFTER-HARNESS-CHANGE (small).** The harness must report its pre-test's split-half reliability and
read the test at the source's (about .8: CAT .76 at G2, .81 at G4), or the r is not comparable. **Band (.15, .22)**:
linear interpolation to age 9.5 between the G2 (.11) and G4 (.22) points, .186, derived SE .020 (independent-sample
approximation; the two waves are the same children). This is a single cohort's sampling interval; TIMSS G4's median
.21 (not re-read) lies inside; Lepper's .28 pools Grades 3-8 and school-general motivation and is not matched. If a
between-population allowance is wanted, the envelope of the two age points' CIs is (.06, .27).

## 10. V8E_ach_to_value

| Field | Source (Garon-Carrier 2016, Figure 2) | Harness (v8e_stats) |
|---|---|---|
| Population, age | as row 9; G1 -> G2 (7.2 -> 8.1 y), G2 -> G4 (8.1 -> 10.1 y) | year 2, about 9.5 -> 10.5 |
| Exposure | latent achievement (NKT levels; CAT subscales), controlled for nonverbal ability (WPPSI-R Block Design at age 6) | observed start-of-year-2 test, no ability control |
| Outcome | later latent intrinsic motivation (3 indicators, correlated uniquenesses) | latent value at end of year 2 |
| Control for prior | latent prior motivation | latent prior value (error-free) |
| Lag | 1 year and 2 years | one school year |
| Estimator | cross-lagged SEM, Mplus, FIML, standardised; cross-lags unconstrained | standardised OLS coefficient |
| Uncertainty | paths .09 (G1 -> G2) and .14 (G2 -> G4), "significant"; no SE or CI printed | not stated |

**Is the band (.09, .14) the latent, ability-controlled path? Yes:** it is the envelope of the two printed
Figure 2 paths, fully latent, with achievement controlled for nonverbal ability. It is not an interval. **The
harness's statistic corresponds to nothing the paper prints.** Its predictor is observed (attenuated, which lowers
the coefficient relative to the latent path) and its control is error-free (which removes prior value fully, so it
also reads lower than an observed-control analysis, where an under-controlled prior inflates the cross-lag); so it
sits below both the latent and the observed analogue by construction. The paper prints no observed or uncontrolled
cross-lag. One can be derived from Table 2 (observed, no ability control, FIML correlations rounded to two places):
beta(AM_t -> IM_t+1 | IM_t) = .072 for G1 -> G2 (SE .025, CI [.02, .12]) and .108 for G2 -> G4 (SE .025, CI [.06,
.16]); the two-place rounding adds about +-.01.

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** Observed route (preferred, since it needs no ability construct): read value
at both waves at about .78 (ESMS alpha), the observed pre-test at about .8, no ability control; **band (.02, .16)**,
the envelope of the two derived CIs (lag-matched G1 -> G2, age-matched G2 -> G4). Latent route, if the harness has a
nonverbal-ability analogue to control: latent value both waves, latent achievement (level_y2 is stored), ability
controlled; envelope (.09, .14) of two point estimates, no interval. The current pairing (band from the latent path,
statistic from the mixed one) should not be scored. Data: the maintainer's dataset index (TIMSS 2023 Longitudinal, ECLS-K:2011 grade 3
interest) for a cross-lag at the model's age.

---

## Summary

| Row | Verdict | Band that follows |
|---|---|---|
| Z3_increase | MATCH-AFTER-HARNESS-CHANGE (Rasch baseline, Feng's hint metrics, LOO r, volume matched) | (.01, .05), derived per-year CIs |
| G4_map | MATCH-AFTER-HARNESS-CHANGE (goal readout [sealed]) | ([sealed], [sealed]), Table 4 PI; primary (-.16, .12) reported |
| P3_d10 | NO-MATCHABLE-SOURCE | report-only |
| KPa_intuitive | NO-MATCHABLE-SOURCE | report-only (ordering above chance at most) |
| P8_pre_gain | MATCH-AFTER-HARNESS-CHANGE (same form, rNG, exclusions and ceiling reported) | (-.69, .62) PI: diagnostic in practice |
| AT3_quit | MATCH-AFTER-HARNESS-CHANGE (readout, year 2, drop zero-practice, per-failure hazard beside) | (-.29, -.18), mean-matching |
| AT5_d | MATCH-AFTER-HARNESS-CHANGE (dose 0.33/sqrt(rho), control SD, median split) | lower half ([sealed], [sealed]); AT5_d overall mean-matching ([sealed], [sealed]) |
| LA_r | NO-MATCHABLE-SOURCE until full text | report-only |
| V8E_r_value_pre | MATCH-AFTER-HARNESS-CHANGE (test read at about .8) | (.15, .22) |
| V8E_ach_to_value | MATCH-AFTER-HARNESS-CHANGE (observed route) | (.02, .16) |

These are proposals for the next registration; none was scored against a run, and choosing among them should not be
done after seeing one (stop rule).
