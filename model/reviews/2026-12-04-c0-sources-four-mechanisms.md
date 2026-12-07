# C0 sources for four mechanisms (2026-12-04)

A reading of sources for the terms of four mechanism records (`mechanisms.yaml`: effort-state,
response-and-within-task-learning, carry-over, attendance), and each record re-rated by PLAYBOOK 5b: C0 is "the
equation is written, with a source for each term". A term counts as sourced when the record names a source whose value
or form was read at the location given; its constants may stay fitted, judgement or structural (C3 fits them). No
model code, setting, band, target or check changed with this note, and no number the model produces moved.

## effort-state: stays below C0

**Day state.** The release base runs a day state with a carry-over of .21 a school day (EFF_HALF .44414 = ln .5 /
ln .21; D0029). Lag-1 sources:

| Source | Value and location |
|---|---|
| Vasalampi, Muotka, Malmberg, Aunola & Lerkkanen (2021), Br. J. Educ. Psychol. 91(3), 997-1014 | lesson-to-lesson autoregression .21 [.10, .32] behavioural and cognitive engagement, .22 [.12, .33] emotional; Table 4 of the accepted manuscript |
| A day-to-day carry-over of a behavioural timing index, ASSISTments 2012-13, grades 6-8 | .212 [.153, .265] (world.py's comment on EFF_HALF; D0029) |
| Malmberg & Martin (2019), Contemp. Educ. Psychol. 58, 299-309 | next lesson .07, same subject next day .08; manuscript pp. 11-12 (lower) |

All three are lag-1 measures: none shows the AR(1) form beyond one day, and a lesson lag is not a school day. Two are
self-report.

**Engagement episode.** Jang, Kim & Reeve (2012), J. Educ. Psychol. 104(4), 1175-1188, doi 10.1037/a0028089 (read:
Method and Procedure p. 1179, Table 2 p. 1182, p. 1183). 500 Korean 8th-graders, a 17-week semester, the same
questionnaire at week 2 (T1), one week after the mid-term (T2) and the next-to-last week (T3). Latent classroom
engagement correlates .69 (T1-T2), .71 (T2-T3) and .52 (T1-T3). Derived here, not reported by the paper: a stable share
T plus a weekly AR(1) with coefficient phi gives r = T + (1 - T) phi^lag; fitted by least squares to the three
correlations with T1 at week 2, T3 at week 16 and T2 at week 8 to 11, the half-life is 8.1, 9.5, 8.7 and 6.2 weeks
(best fit, T2 at week 9: 9.5). Three waves only solve the model, they do not test it; the autoregressions were not
stationary (p. 1183); one sample, self-reported engagement.

A second study: Jang, Kim & Reeve (2016), Learning and Instruction 43, 27-38, doi 10.1016/j.learninstruc.2016.01.002.
Latent engagement at weeks 1, 9 and 17 correlates .77, .68 and .67 (Table 5). The same stable-share-plus-AR(1) fit gives
a half-life of 3.5 weeks with a stable share of .66; disengagement gives 2.5 weeks.

The sourced range is 3.5-9.5 weeks. The model's 8 weeks sits at the top of the 2012 range and outside the 2016 value.
The number is not changed here: that waits for a test.

**Rating.** The six terms the record listed now all name a source. Four terms of its equation still name none:
the class incentive, the goal weights on effort (GOAL_SCALE x (.2 MAP + .1 PAP - .15 WA - .05 PAV)), the daily noise
N(0, DAILY_SD), and the rapid-guess rule (the conditions cite Lindner et al. 2019 for rapid guessing, no term does). It
stays below C0 until each names a source or is recorded as the model's own choice with a source search behind it.

## response-and-within-task-learning: stays below C0

**Log of level.** Rasch (1961), Proc. Fourth Berkeley Symposium on Mathematical Statistics and Probability, vol. 4,
321-333 (read sections 1-3; eq. 3.1-3.2, pp. 323-324): P = theta sigma / (1 + theta sigma), ability and easiness on
ratio scales, so the logit is linear in log ability. The simulator's A = 1.6 log(theta / .6) is that form with two
constants, neither sourced: .6 is the origin (the level at which A = 0; it trades exactly against item difficulty, so it
is structural) and 1.6 is the unit (judgement). With level growing about linearly with practice, the implied curve is
log(1 + x) in opportunities, the count feature of logistic knowledge tracing (Pavlik & Eglington 2023, J. Educ. Data
Min. 15(3), 58-86, p. 60 and Table 8 p. 74). AFM fits a per-opportunity linear gain (Koedinger et al. 2023): the log
form is not tested here on step data in maths. A wording change only: the arithmetic of A is unchanged.

**Rating.** The gain term of the equation (G_PRACTICE rate sigmoid(1.5 + tau) exp(-GAMMA_L over) x retrieved, FAIL_LEARN
on a failed single item) names no source in the record, so it stays below C0.

## carry-over (off): stays below C0

Chetty, Friedman & Rockoff (2014b), Am. Econ. Rev. 104(9), 2633-2679, read in its NBER version (w19424, Sept 2013):
section III's fade-out text pp. 20-21 and note 28, Appendix Table 10, the tracking section p. 28 and Appendix Table
12. Grades 3-8 in a large US urban district. Impact of teacher value-added on test scores (Appendix Table 10): t .993
(.006), t+1 .533 (.007), t+2 .362 (.007), t+3 .255 (.008), t+4 .221 (.012); impacts "appear to stabilize at
approximately 25% of the initial impact after 3-4 years" (p. 20). Persistence is gross of tracking: a 1 SD better
teacher raises the next teachers' value-added by about .03-.06 SD in elementary grades and .2-.4 in middle school
(Appendix Table 12, p. 28).

It sources the persistence profile at four lags and names the event (a one-year classroom, teacher, difference). It
does not source CARRY_KAPPA or CARRY_TAU: both are to be fitted to t+1 to t+4 (C3).

**Rating.** The route by which the effective level acts (rate x exp(RATE_B eff), capacity + 0.8 eff; D0036) names no
source: the source measures scores, not the route. It stays below C0.

## attendance (off): C0

**Days missed (ABSENT_DAYS).** About 6-9 days a year in grades 3-8 from student records:

| Source | Population | Mean days absent (SD) | Location |
|---|---|---|---|
| Aucejo & Romano (2016), Econ. Educ. Rev. 55, 70-87 | North Carolina grades 3-5, 2006-10 | 6.28 (5.66) before the spring test | Table 1, p. 11 of the accepted manuscript |
| Gershenson, Jacknowitz & Brannegan (2017), Educ. Finance Policy 12(2), 137-165 | NC grades 4-5 / ECLS-K K-1 | 6.22 (5.66) / 7.98 (9.54) | Table 1, IZA DP 9558 p. 37 |
| Goodman (2014), NBER WP 20221 | Massachusetts grades 3-8 and 10 | 8.01; about 7.0-8.9 by grade in grades 3-8 | Table 1 p. 30; Figure A.2 p. 38 (read off the figure) |
| Snyder & Dillow (2015), Digest of Education Statistics 2013, Table 203.90 | US public schools, 2011-12 | about 9.1 (elementary) and 14.9 (secondary) days, from average daily attendance; an upper bound that counts enrolment churn | Table 203.90 |

The fixed count per learner contradicts the sources' spread (SD about equal to the mean, CV .9-1.2, a chronic tail of
4-8%): a form question for the next release.

**What an absent day does.** Sourced as the authors' interpretation, not as a measured quantity: Goodman (2014)
pp. 17-18 (the teacher either catches the absent student up, at classmates' cost, or does not, and the student loses the
time); Gershenson et al. (2017) p. 28 (an absence costs a tenth of a snow day, "perhaps because the average student is
able to catch up"). The make-up rule is the first branch, the lost-lesson rival the second.

**The cost a day** (the target, not a constant), read in full: Aucejo & Romano -.0055 (.0002) SD, Table 3 col. 5;
Gershenson et al. NC -.007 (.0002), ECLS-K -.002 (.001), Table 4; Goodman student fixed effects -.008, Table 2 panel B.
The model's per-day cost check is a C3 item, not a C0 one.

**Rating.** Every term names a source: C0.
