# Estimand-matching audit: second, independent, blind reader (4 Nov 2026)

claude/unspecified. Blind to the first reader's audit (`reviews/2026-11-04-estimand-audit.md`, not opened), to `out/`
(apart from nothing: the target-ages catalogue was not needed), traces, STATUS, QUEUE, RESULT files, the decisions
ledger, [PREREGISTRATION.md](../PREREGISTRATION.md), every review that quotes simulator values, the programme's private research folder and
`a separate study`. Read: PLAYBOOK §1, §4.1, §5b; the `source` and `band` fields only of the ten
`targets.yaml` entries; `patterns.py` (and the `world.py` definitions it calls: `test_score`, `age`, `goals`, help codes,
quit counters); and the sources below. No simulator value was seen. Not committed.

**Band rule applied.** Single study or cohort: its 95% CI. Heterogeneous meta-analysis that prints a 95% PI: the PI.
No PI printed: the CI, labelled *mean-matching*. Every number below is from the cell named; derived numbers are computed
from the printed (already rounded) cells and say so.

**Harness facts used throughout** (from code): 1,500 learners; `age = 8.5 + 2*cycle + day/180`, so day 180 (start of
year 2, after the summer) is age 9.5 and day 360 is 10.5. `pre_maths` is `test_score` at day 180 and `post_maths` at
day 360: 40 fresh items per learner (`form=None`), proportion correct, observed (response noise, guessing, test effort),
on the components taught so far (pre: positions 0-4; post: 0-7). `w.mindset ~ N(0,1)`, latent, fixed except where a
branch changes it.

## Sources read

| Source | Read level here | Where |
|---|---|---|
| Feng, Heffernan & Koedinger 2009, UMUAI 19(3) 243-266, doi 10.1007/s11257-009-9063-7 | FULL (authors' copy, typeset.io) | Tables 1, 2, 4, 6; §4.3 |
| Fritz et al. 2023, EPR 35:33, doi 10.1007/s10648-023-09753-1 | FULL (Freiburg repository copy) | Table 4 p. 18; Table 5 p. 24; Method (measures) |
| Sala & Gobet 2017, CDPS 26(6), doi 10.1177/0963721417712760 | FULL (Europe PMC, PMC5724589) | Table 1; "Experimental studies" |
| Sala & Gobet 2016, ERR 18 46-57, doi 10.1016/j.edurev.2016.02.002 | FULL (LSE Research Online, CC BY) | §3.3, §4, §4.1, §5.1 |
| Bao & Redish 2006 (arXiv physics/0207069), reporting Steinberg & Sabella 1997 | FULL for the passage (pp. 5-6); Steinberg & Sabella NOT obtained | pp. 5-6 |
| Simonsmeier et al. 2022, EdPsych 57(1), doi 10.1080/00461520.2021.1939700 | FULL (authors' in-press manuscript, Trier) | Table 2; RQ3, RQ5; Method (corrections) |
| Burnette et al. 2013, Psych Bull 139(3), doi 10.1037/a0029531 | FULL (published PDF, Finkel faculty page) | Table 2 p. 669; Table 3; p. 661 |
| Sisk et al. 2018, Psych Sci 29(4), doi 10.1177/0956797617739704 | FULL (Engle lab copy) | Meta-analysis 2 results, p. 565 |
| Yeager et al. 2019, Nature 573, doi 10.1038/s41586-019-1466-y | FULL text (Europe PMC, PMC6786290); Extended Data Table 1 is an image, not read | main text |
| Rodriguez 2003, JEM 40(2), doi 10.1111/j.1745-3984.2003.tb01102.x | ABSTRACT only (Crossref); full text not reached | abstract |
| Garon-Carrier et al. 2016, Child Dev 87(1) 165-175, doi 10.1111/cdev.12458 | FULL (published PDF, selfdeterminationtheory.org) | Tables 1-2; Figure 2; Method |

All eleven DOIs resolve on Crossref to the cited title, first author and year. Lepper, Corpus & Iyengar 2005 and TIMSS
2019 (listed on V8E_r_value_pre) and Vu 2024 (on V8E_ach_to_value) were not re-read.

---

## Z3_increase: Feng et al. 2009 help model

| Field | Source | Harness (`z3_assistance`) |
|---|---|---|
| Population/age | Grade 8, Worcester; 391 (2004-05), 616 (2005-06) | simulated, age 9.5-10.5 |
| Exposure | ASSISTments use, Sept to the test | maths practice log, days 180-360 |
| Outcome | 8th-grade MCAS raw score (spring state test) | `post_maths`, 40-item test at day 360 |
| Baseline predictor | Rasch proficiency on original questions (item-difficulty adjusted), the *lean* model | unaided share: correct with `help == 0`, not difficulty-adjusted |
| Added predictors | stepwise from Hint_Request_Count, Avg_Hint_Request, Bottom_Out_Hint_Count, Avg_Bottom_Hint; entered: Avg_Hint_Request, Hint_Request_Count (Table 4) | hint share and bottom-out share (rates), all entered |
| Estimator | r(LOO-adjusted predicted score, MCAS) (§4.4, fn 11) | in-sample OLS fit, r(fit, post) |
| Statistic | r(help) - r(lean) | r(full) - r(unaided) |
| Observed/latent | observed | observed |
| Claim type | performance prediction | same |

**Printed numbers.** Table 2 (2004-05): lean r .733, R² .537; help r .765, R² .585. Table 6 (2005-06): lean .784, R² .615;
help .818, R² .669. The help model is the harness's model (proficiency plus hint metrics). The *mixed* and *assistance*
models add scaffold correctness, timing and attempts, which the harness does not have.

**Derivation** (Zou 2007 CI for two overlapping dependent correlations). Lean is nested in help, so r(lean fit, help fit)
= sqrt(R²lean/R²help): 2004-05 sqrt(.537/.585) = .958; 2005-06 sqrt(.615/.669) = .959. The printed r's equal sqrt(R²) to
three places, so the in-sample identity is used for the LOO r's (approximation, stated).
- 2004-05: Δr = .032, 95% CI [.013, .054] (n 391).
- 2005-06: Δr = .034, 95% CI [.021, .049] (n 616).
(For reference, the mixed model: .108 [.078, .144] and .069 [.051, .090]. Not the harness's estimand.)

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** Changes: (1) the baseline becomes a difficulty-adjusted (Rasch-type) proficiency
on unaided first attempts, not a raw share, because the source's lean model adjusts for item difficulty; (2) the help
set is the source's candidates, including a *total* hint count (which carries usage volume), entered stepwise at
p-to-enter .05 / remove .10 (fn 9), or at least Avg_Hint_Request plus the total count; (3) LOO prediction (negligible at
n 1,500 but free). **Band: [0.013, 0.054]**, the hull of the two cohort CIs (2005-06 alone: [0.021, 0.049]). Age OFF
(grade 8 against 9.5-10.5): the transfer has to be argued or the row is report-only. The current band [0.03, 0.15]
straddles the help and mixed models and matches neither.

## G4_map: Fritz et al. 2023

| Field | Source | Harness (`v5b_patterns`) |
|---|---|---|
| Population/age | 24 studies; primary 2 effect sizes, secondary 21, tertiary 27 (Table 5) | age 9.5-10.5 |
| Exposure | mastery-approach goal, self-report | `goals(w)[:, MAP]` (trait + state), latent, read at day 360 |
| Outcome | academic dishonesty: "cheating behaviors ... taking personal advantage in educational performance situations by breaking academic rules"; mostly self-report, also behavioural and intention | answer-harvesting rate (answering wrong on purpose to be shown the answer), year-2 maths log |
| Controls | none (zero-order r) | none |
| Estimator | three-level random-effects, z-to-r back-transformed | Pearson r |
| Reliability | not corrected; scale reliability tested as a moderator, not significant | goal latent (no error); rate observed |
| Claim type | association (state) | association |

**Printed numbers.** Table 4: mastery-approach n 50 ES, k 24, r -.169, 95% CI [-.204, -.133], **95% PI [-.354, .030]**,
I² level 2 64.61%, level 3 21.98%. Table 5: primary r -.019 [-.158, .121] (n 2); secondary -.213 [-.253, -.172] (21);
tertiary -.128 [-.166, -.090] (27). (The text on p. 19 gives -.197 and -.110 for secondary and tertiary; those are the
table's β column, not its r.)

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** Changes: read the goal through the PALS readout (`GOAL_REL[MAP]` .85, as `g1_reported`
already does) and read it before or at the start of the harvest window, not at its end. Declared mismatch, not convertible:
answer harvesting in a tutor is not one of the source's dishonesty behaviours (exam cheating, plagiarism, lying), and
measure type did not moderate the mastery-approach association, so behaviour vs self-report is not the issue; the
construct is. **Band: [-0.354, 0.030]** (PI). On-age evidence is the primary subgroup, 2 effect sizes, no PI: report-only.
The current band [-0.28, -0.06] is neither the PI nor the CI.

## P3_d10: chess against active controls

| Field | Source | Harness (`p3_far_transfer`) |
|---|---|---|
| Population/age | children and young adolescents; 2016: 24 studies, mostly primary (Table 1) | age 9.5 at start |
| Exposure | chess instruction, 10-96 h (2016 Table 1) | chess practice, 4 attempts a day for 50 school days |
| Control | active (one chess study) | typing practice, same dose (active) |
| Outcome | maths, literacy, cognitive tests | mean of a maths and a verbal test (40 random items each) |
| Effect size | gain difference / pooled **pre**-test SD, Hedges-corrected, corrected for unreliability where reported (2016 §3.3, eqs 2, 4, 5); control gains below 0 set to 0 | gain difference / SD of the post-test at day 230 |
| Claim type | causal (far transfer) | causal |

**Printed numbers.** 2017 ("Experimental studies"): "the chess interventions included only one study with an active
control group (with minimal effects: 0.10 SD)". No CI, n or study name. Against active controls: music 0.03 [-0.07, 0.12],
k 54; WM 0.05 [-0.05, 0.15], k 40. 2016 reports no active-control estimate (§5.1: placebo "rarely, if ever, controlled").

**Verdict: NO-MATCHABLE-SOURCE** for chess against active controls: one unnamed study, point estimate only, so no CI can
be derived by the rule. If a proxy is wanted, the active-control music and WM syntheses are mean-matching
(no PI printed): [-0.07, 0.12] and [-0.05, 0.15], different treatments, labelled as proxies. Whatever band is used, the
harness's denominator should be the pooled pre-test SD (2016 eq. 2), not the post-test SD.

## KPa_intuitive: Steinberg & Sabella 1997 via Bao & Redish

| Field | Source | Harness (`kp_end`) |
|---|---|---|
| Population/age | engineering-physics students, University of Maryland | age 10.5 (day 360) |
| Item | one everyday-framed Newton's-first-law item (elevator) | everyday-framed trap items on every misconception component, 5-option instrument with one lure |
| Statistic | 54% correct; 36% chose "cable force greater than gravity" | intuitive choices / all errors, pooled over components |
| Unit | students, one item | learner-item responses |

**Derivation.** Share of errors that are intuitive = .36/(1 - .54) = .783 (from rounded percentages). Bao & Redish print
no N, and the option count of the item is not given, so neither a CI nor a chance baseline can be derived. (The
registry's N = 28 is attributed to Redish 2003 via another review; not verified here.)

**Verdict: NO-MATCHABLE-SOURCE.** One item, adult undergraduates, no N in the reachable source. The current one-sided band
[0.6, inf) is not derivable from printed numbers under the rule. If N = 28 is confirmed from Redish 2003, a Wilson CI on
about 10 of 13 errors would be roughly [0.50, 0.92], still off-age.

## P8_pre_gain: Simonsmeier et al. 2022

| Field | Source | Harness (main) |
|---|---|---|
| Population/age | 7.5 months to 42 years, mean 11.32 (SD 6.90); gain correlations age-independent | age 9.5 to 10.5 |
| Window | 0 to 3,780 days, median 360 | 180 school days plus nothing (pre is after the summer) |
| Instrument | same knowledge measure pre and post (study-level) | 40-item tests; pre on components 0-4, post on 0-7 (different pools) |
| Statistic | rAG (absolute gain) and rNG (normalised gain, Hake) | corr(pre, post - pre): **absolute** gain |
| Correction | corrected for measurement error where the study reported reliabilities; dichotomisation corrected | uncorrected, observed |
| Estimator | random effects (metafor/robumeta), r+ | Pearson r |

**Printed numbers.** Table 2, row 1: rAG+ = -.263, 95% CI [-.370, -.149], j 50, k 307, τ² .224, I² 98.05. rNG+ = -.059,
95% CI [-.150, .034], j 69, k 697, **PI [-.688, .621]** (RQ3 text). No PI is printed for rAG.

**Verdict: MATCH** (the harness computes the absolute-gain estimand). **Band: [-0.370, -0.149], mean-matching.** Declared
mismatches: the source's r+ is partly attenuation-corrected and the harness's is not; the harness's pre and post sample
different content. If the row is meant to be normalised gain, that is a harness change (gain / (1 - pre)) and the band
becomes the PI [-0.688, 0.621], which constrains almost nothing. The current band [-0.25, 0.10] matches neither.

## AT3_quit: Burnette et al. 2013

| Field | Source | Harness (`v6b_end`) |
|---|---|---|
| Population | 113 samples, mixed domains and ages | age 8.5-10.5 (counters run from day 0) |
| Exposure | incremental (vs entity) theory, mostly self-report scales | `w.mindset`, latent |
| Outcome | helpless-oriented strategies (e.g. "failing to devote adequate resources to the goal", procrastination, p. 661) | days quit after a failure / practice days, maths, both years |
| Estimator | random-effects r; rc corrected for unreliability | Pearson r |
| Observed/latent | r observed; rc corrected | exposure latent, outcome an observed rate |

**Printed numbers.** Table 2, Helpless: k 19, n 10,093, r -.238, 95% CI [-.293, -.182], rc -.323, I² 85.0%; no PI.
No threat / threat: -.247 / -.313. Derived: (r/rc)² = (.238/.323)² = .543, the implied mean product of the two measures'
reliabilities (from rounded cells).

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** Change: read mindset through a readout at a stated scale reliability (the
source does not print one; the product .543 bounds the pair), so the harness reports an observed r like the source's.
**Band: [-0.293, -0.182], mean-matching.** Declared: "helpless strategies" is a family of self-reported and behavioural
outcomes; quitting after failure is one member. Age mixed and not separable in what I read. The current band
[-0.40, -0.10] is wider than the CI and not derived from it.

## AT5_d: Yeager et al. 2019 and Sisk et al. 2018

| Field | Yeager 2019 | Sisk 2018 MA2 | Harness (`at5_mindset`) |
|---|---|---|---|
| Population/age | US 9th grade (14-15), national sample, 65 schools | 43 ES; children only 2 ES (not estimated) | age 9.6 at day 200 |
| Dose | two ~25-min online sessions; fixed-mindset self-report changed by **0.33 SD** (observed, end of session 2) | varied | **+1.0 SD on latent mindset**, permanent |
| Assignment | student-level within school | varied | half of each class |
| Outcome | core-course GPA at end of 9th grade | various achievement | 40-item maths test at day 360 |
| Subgroups | lower-achieving = GPA at or below the school median the term before | academic risk status | prior-test terciles |
| Standardiser | GPA SD (about 1, Extended Data Table 3 note) | d | SD of the post-test, everyone |

**Printed numbers.** Yeager: lower achievers B = 0.10 grade points, 95% CI [0.04, 0.16], s.e. 0.03, n 6,320,
standardised 0.11; higher achievers B = 0.01 [-0.03, 0.06], n 6,170, standardised 0.01; interaction 0.09 [0.01, 0.17].
The full-sample GPA effect sits in Extended Data Table 1 (an image), not read. Sisk MA2: d = 0.08, 95% CI [0.02, 0.14],
I² 43.15, τ² .010, no PI; adolescents 0.08 [-0.01, 0.17]; high-risk (8 ES) 0.19 [0.02, 0.36].

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** Changes: dose = Yeager's 0.33 SD *observed* change, converted to the latent scale
by the mindset measure's reliability (0.33/sqrt(rho); rho not printed in the main text); split at the class median of
prior achievement, not terciles; and declare the outcome (one maths test, not GPA). Bands: **AT5_d [[sealed], [sealed]]
(Sisk, mean-matching; dose not matched)**; the subgroup check against Yeager: lower half **[0.04, 0.16]**, upper half
**[-0.03, 0.06]** (grade points, read as SD on the source's statement that GPA SD is about 1). Age OFF for both.
The current band [-0.02, 0.15] is not either source's interval.

## LA_r: Rodriguez 2003

| Field | Source (abstract) | Harness (`la_formats`) |
|---|---|---|
| Items | stem-equivalent MC and CR, 29 studies, 56 correlations | the same form (6101) in both formats, so stem-equivalent by construction |
| Correction | each correlation corrected for attenuation (the studies' reliabilities) | corr(MC mean, CR mean) / sqrt(SB split-half(MC) x SB split-half(CR)), odd/even items |
| Statistic | random-effects mean true-score r; stem-equivalent "approaches unity" | disattenuated r |

**Verdict: NO-MATCHABLE-SOURCE** at the read level: the abstract prints no number and no interval, so no band can be
derived. The estimand form matches (stem-equivalent, disattenuated); the band waits on the full text's moderator table.
Note for whoever reads it: split-half SB and the studies' (often alpha) reliabilities are different corrections.

## V8E_r_value_pre: Garon-Carrier et al. 2016 at about age 9.5

| Field | Source | Harness (`v8e_stats`) |
|---|---|---|
| Population/age | Quebec birth cohort; Grade 2 age 8.10, Grade 4 age 10.14 | age 9.5 (day 180) |
| Value measure | intrinsic motivation, 3 items (like, interest, do it unasked), 4-point; alpha .75-.81 (Grades 1-3, from Guay et al. 2010; Grade 4 not printed) | `value_y2` read with error at reliability **.80** (`readout(val, 0.80)`) |
| Achievement | CAT maths, alpha .76 (G2), .81 (G4) | `pre_maths`, 40-item observed test; reliability set by the model, not stated |
| Statistic | concurrent observed r (Table 2, boldface) | corr(readout value, pre) |

**Printed numbers.** Table 2: IM-AM concurrent G1 .13, G2 .11, G4 .22. Derived Fisher CIs (n from Table 1, smallest
pairwise): G2 .11 [.059, .160] (n 1,466); **G4 .22 [.168, .271]** (n 1,323). Age 9.5 lies between; G4 (0.64 y off) is
nearer than G2 (1.4 y). For reference, G4 disattenuated with IM alpha .75-.81 and CAT .81: .27-.28.

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** The harness already computes an observed r with value read at .80, in the
source's range. Changes: state the pre-test's own reliability (it should be near the CAT's .81; if the model's test is
more or less reliable the r is not comparable) and declare the 0.64-year age offset (or read at day 290, age 10.1).
**Band: [0.168, 0.271]** (Grade 4 cohort CI). Lepper and TIMSS not re-read here.

## V8E_ach_to_value: Garon-Carrier et al. 2016

| Field | Source | Harness (`v8e_stats`) |
|---|---|---|
| Model | cross-lagged SEM, latent IM (3 indicators) and latent achievement; achievement controlled for nonverbal ability; correlated uniquenesses | standardised OLS: value_end ~ value_y2 + pre |
| Lags | G1 to G2 (1 y, age 7.15 to 8.10); G2 to G4 (2 y, 8.10 to 10.14) | 1 school year, 9.5 to 10.5 |
| Value | latent | **latent** at both waves (no readout) |
| Achievement | latent | observed test |

**Printed numbers.** Figure 2 (standardised, nonconstrained): achievement to IM .09 (G1-G2) and .14 (G2-G4); IM to
achievement -.01 ns and .02 ns. No SE or CI is printed for any path, so no band follows from the paper's own estimand.

**Observed, uncontrolled cross-lag** from Table 2 (β of AM_t on IM_t+1 controlling IM_t; correlations rounded to two
places, n from Table 1, normal-theory SE, FIML ignored):
- G1 to G2: β = (.11 - .30 x .13)/(1 - .13²) = **.072**, SE .025, 95% CI **[.023, .121]** (n 1,461).
- G2 to G4: β = (.15 - .39 x .11)/(1 - .11²) = **.108**, SE .025, 95% CI **[.059, .158]** (n 1,323).

**Verdict: MATCH-AFTER-HARNESS-CHANGE.** The harness's estimand is neither the paper's (latent both sides, ability
controlled) nor the observed one (it controls prior value without error, which removes the residual confounding an
observed control leaves, and its outcome has no error). Change: read value_y2 and value_end through the readout at the
scale's reliability (.75-.81), keeping the observed pre-test and no ability control; that is the observed uncontrolled
cross-lag. **Band: [0.059, 0.158]** (G2-G4, nearer in age; the 2-year lag against the harness's 1 year is declared). The
1-year-lag alternative is [0.023, 0.121], off-age. The current band [0.09, 0.14] is the two latent point estimates, which
have no printed interval.

---

## Summary

| Row | Verdict | Band |
|---|---|---|
| Z3_increase | MATCH-AFTER-HARNESS-CHANGE | [[sealed], [sealed]] (two cohort CIs; off-age) |
| G4_map | MATCH-AFTER-HARNESS-CHANGE | [[sealed], [sealed]] PI |
| P3_d10 | NO-MATCHABLE-SOURCE | (proxies, mean-matching: [[sealed], [sealed]], [[sealed], [sealed]]) |
| KPa_intuitive | NO-MATCHABLE-SOURCE | none (point [sealed], no N) |
| P8_pre_gain | MATCH | [[sealed], [sealed]] mean-matching |
| AT3_quit | MATCH-AFTER-HARNESS-CHANGE | [[sealed], [sealed]] mean-matching |
| AT5_d | MATCH-AFTER-HARNESS-CHANGE | [[sealed], [sealed]] mean-matching; Yeager halves [[sealed], 0.16] / [-0.03, 0.06] |
| LA_r | NO-MATCHABLE-SOURCE | none at abstract level |
| V8E_r_value_pre | MATCH-AFTER-HARNESS-CHANGE | [0.168, 0.271] |
| V8E_ach_to_value | MATCH-AFTER-HARNESS-CHANGE | [0.059, 0.158] |

No current band in these ten rows equals what the rule derives from the printed numbers.
