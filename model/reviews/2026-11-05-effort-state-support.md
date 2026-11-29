# effort-state: what published sources size or constrain it, and what a direct data test needs (5 Nov 2026)

Item `effort-state-support` (NOTICED, theory). effort-state is the least supported direct input to 31 of 40 held-out
targets (`out/audit/graph-analysis.md`). mechanisms.yaml gives it tier "insufficient", with 0 of 19 constants sourced.
Its blocker is that the persistent day state (STATE_SD .45, half-life 10 days) and the engagement episode (ENGAGE_SD .3,
half-life 8 weeks) have no source, and K50 argues against their persistence. No simulator run was made; the model-side
numbers below are closed-form, from the constants in world.py (l.515, 527, 1528-1535, 1970-1983).

## What the model asserts (closed form)

The day-to-day part of tau: state SD .45 with a day-to-day autocorrelation of 0.5^(1/10) = .933; engagement SD .30,
updated weekly, with a weekly autocorrelation of 0.5^(1/8) = .917; plus a fresh N(0, .45) per attempt (DAILY_SD).
Within one learner, over a window long enough to centre on the learner's mean:
- the persistent (day-or-longer) share of within-learner variance is (.2025 + .09) / (.2025 + .09 + .2025) = **.59**;
- the lag-1-day correlation of attempt-level tau is (.2025 x .933 + .09 x ~.98) / .495 = **about .56**.

## Sources (read level per source; repo copies named where one exists)

| # | Source | Read | Ages | What it sizes | Printed values |
|---|---|---|---|---|---|
| S1 | Malmberg & Martin (2019), *Contemp. Educ. Psychol.* 58, 299-309, doi:10.1016/j.cedpsych.2019.03.013 | FULL (by K50, ORA manuscript; not re-read here) | Grades 5-6 (10-11), England, N 231, about 15 lessons in one week | carry-over of self-reported effort | lag to the next lesson the same day (median 1 h 26 min) ρ **.07**; to the next same-subject lesson (median 24 h) ρ **.08** (p .071); ICC .28 |
| S2 | Malmberg, Walls, Martin, Little & Lim (2013), *Learn. Indiv. Differ.* 28, 54-65, doi:10.1016/j.lindif.2013.09.007 | ABS (K58 1.9; search summary here) | Years 5-6, mean age 10.5, N 292, 15.3 episodes over one week | between- vs within-person shares | ICC **.21-.28** across competence, effort and difficulty, so 72-79% of a report is within the person |
| S3 | Martin, Papworth, Ginns, Malmberg, Collie & Calvo (2015), *Learn. Indiv. Differ.* 38, 26-35, doi:10.1016/j.lindif.2015.01.014 | ABS (K50 2.2) | high school (ages not read) | four-level variance of momentary motivation and engagement | students **67%**, within day 23%, between days **3%**, between weeks **6%**; trends over day, week and month mostly n.s. |
| S4 | Martin, Mansour & Malmberg (*Educ. Psychol.*, online 2019; volume and issue not checked), doi:10.1080/01443410.2018.1545997 (Crossref title "What factors influence students' real-time motivation and engagement? An experience sampling study of high school students using mobile technology") | SECONDARY (search-engine summary of the abstract; publisher page 403). **New to the repo** | junior high | same decomposition | students **67%**, lessons **29%**, days and weeks together **2%** |
| S5 | Soland & Kuhfeld (2019), *Educ. Assess.* 24(4), 327-342, doi:10.1080/10627197.2019.1645592 | SECONDARY (NWEA record and search summary; no numbers read). **New to the repo** | MAP takers, six administrations over three years | trait vs state share of rapid guessing | rapid guessing is "fairly state-like" next to achievement; repeated rapid guessing goes with self-efficacy and self-management. Latent state-trait sizes not read |
| S6 | Wise (2019), NWEA working paper, MAP Growth retests | FULL (K42 3.2) | Grades 2-5 and 6+ | change in test effort within one day | 101,709 retests within a day; engagement often differs between test and retest; dropping rapid guessing gains about 6 (reading) to 12 (maths) RIT. Selected sample, regression to the mean not removed |
| S7 | Helm & Warwas (2018), *Empir. Res. Voc. Educ. Train.* 10, 13, doi:10.1186/s40461-018-0074-7 | ABS (K42 1.7) | vocational students (about 16-19) | trait vs state of test motivation, yearly tests | about 30% stable, 25% situation-specific, 45% residual |
| S8 | Dirk & Schmiedek (2016), via K49 7.1 | as K49 | Grades 3-4, three times a day for four weeks | day vs occasion components of working-memory performance | ICC .32-.54; day-to-day and occasion components "to a similar degree"; no lag |

S1, S2, S3, S6, S7 and S8 are already in the repo (K42, K50, K58, K49). S4 and S5 are new, and both are still to be
read in full. Under PROCESS 31 they are candidates for the wiki's article-ingest agent (publication facts only).

## What the sources say about the constants

1. **Day-to-day persistence (STATE_HALF_LIFE, STATE_SD).** The one full-text source at the model's ages (S1) prints a
   day-to-day carry-over of reported effort of .08. Allow for a one-item self-report: at an assumed reliability of
   .5-.7, which S1 does not print, the latent carry-over is at most about .11-.16. The model's closed-form lag-1-day
   correlation is about .56, 3.5 to 7 times that. S3 and S4 agree in shape: days and weeks carry 2-9% of total variance,
   against 23-29% within the day. These are school-age reports, and S3 and S4 are older children than the model's. Two
   readings fit: (a) STATE_SD is far smaller than .45, or (b) the persistent state should have a half-life of hours,
   not 10 days. The sources cannot tell these apart, because neither separates the persistence from the size. Grade:
   **soft** (direction secure, size from one full-text study with an unknown measurement ceiling). **ID** applies: the
   sources measure self-reported effort, not attempt-level tau.
2. **Week-scale engagement (ENGAGE_SD, ENGAGE_HALF_LIFE 8 weeks).** S3 prints a weeks share of 6% (S4: days and weeks
   2%), S7 prints 25% situation-specific across *years*, and S5 calls test disengagement state-like across terms. No
   source prints a week-to-week autocorrelation at ages 8-11. **Not sized; direction only (a small share).**
3. **Person level vs within-person (the trait terms: motive, 0.4 pi, class incentive).** ICC .21-.28 at ages 10-11
   (S1, S2) against .67 in high school (S3, S4). These sources **disagree**, partly because S3 and S4 average three
   reports a day and are older. At the model's ages the person share of one lesson-level report is about a quarter.
   **Contested across ages**; carry both.
4. **Within-sitting test effort (TEST_SD, RG0, RG_K, STAMINA).** S6 shows test-day engagement changing within one day,
   with large score consequences for the few who change. That supports an occasion-level test-effort term, which is
   OCC_SD's territory, and does not support a 10-day state. Rapid-guessing prevalence and bias are in K42.
5. **ZETA (effort -> accuracy).** The repo's existing bounds stand: K42 has observed r(test effort, score) .10-.25 at
   ages 14-18, and rapid-guess bias of .2-.3 SD for the 5-20% who guess on MAP. Ages 8-12 remain a gap for self-report.

**Net:** the literature argues *against* the persistent day state as built. It sizes the shape (small day and week
shares, low day-to-day carry-over) but not the constants on tau's scale. Nothing in it would let us source STATE_SD or
ENGAGE_SD; only a data test can.

## A direct data test: what it needs, and what is registered

Needs:
- an effort indicator per response that does not come from accuracy (response time; a rapid-response share per sitting
  or day);
- repeated sittings per learner at day and week lags, with item or skill difficulty controlled;
- ages near 8-11;
- a pre-stated mapping from the indicator to tau;
- a planted-effect floor on the data's own sparsity: a world with day-state autocorrelation .93 (the model) and one with
  0 must read apart in at least 8 of 10 seeds;
- positivity: enough learners with sittings on adjacent days and at a week's lag.

The statistic: the learner-centred lag-k correlation of the sitting-level effort indicator, read against the model's
closed-form curve (about .56 at one day, .93^k x .41 + engagement for larger k).

Registered candidates (`data/ATLAS.md` C7, 6.1):
- **`quop-l2` (registered; streamed, nothing stored).** German Grade 2 (7-8). Eight equivalent reading tests in one
  school year, per-item RT, one timestamp per sitting; 1,215 children sat all eight. It **can** test week-to-month
  persistence (ENGAGE; and the 10-day state at a 3-week lag, where the model predicts .933^21 x .41, about .10, plus
  engagement at .917^3 x .18, about .14: about .24 in all). It **cannot** test day-to-day carry-over, since sittings are weeks apart. Caveats: reading, not maths;
  below the model's ages; the source clock's time zone is unverified; RT clock artefacts must be dropped. The atlas's
  cheapest check stands: per child, rapid share (rt < 1 s) by wave and its wave-to-wave correlation, after the floor.
  **Best registered option.**
- **`assist2012` (registered; not on disk, Drive re-fetch).** Grades 6-8, `ms_first_response`, many days per learner.
  It **can** test day-to-day carry-over directly, but it is off-age, rapid answers there are often fluent (top decile),
  and teachers choose when assignments happen, so day lags are selected, not assigned (positivity check first).
- **`edmcup2023`:** spent for this (positivity only for "one of each").
- **Finnish school ESM (Söderberg & Mölsä 2024; candidate, not registered).** Momentary motivation and alertness, 40
  reports over 10 days, ages about 13-18. It gives the day-level share of a reported state directly. It needs
  registration, and it is off-age and self-report.

**Proposed decision (for the main session).**
1. Record the literature constraint: on the model's ages, reported effort carries over about .08 to the next day (S1).
   The model's closed-form carry-over of about .56 is the claim at issue. Make it a diagnostic target, `ES_dayAR`
   (soft, ID), not a fit row.
2. Run the quop-l2 week-lag test first: floor, then wave-to-wave rapid-share correlation against the model's predicted
   lag curve.
3. Register `assist2012`'s day-lag test second, with positivity first.
4. Until one of them lands, keep STATE and ENGAGE flagged unsourced. The STATE term's removal (half-life to 0) is the
   named rival the data test must separate from the model.

Bears on: effort-state-support; mechanism effort-state.
