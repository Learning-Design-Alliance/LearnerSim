# SU5 blind target review: "the school year's gain predicts that summer's loss"

Date: 2026-11-03 (filed under 2026-11-04 as requested). Reviewer: Claude (subagent), blind.

**Blindness.** Read: `out/audit/memory.md` lines 225–238 (the statistic, the proposed pass and the
neighbouring test's wording), `a literature note` (whole
strand), and the primary sources listed below. Not opened: anything else under `out/`, `STATUS.md`,
`a working note not in this repository`, [`PREREGISTRATION.md`](../PREREGISTRATION.md), `TRIAGE-LOG.md`, other files in `reviews/`, and anything under a
directory named a private research file of the programme. I do not know what the simulator produces for SU5 or for any related
statistic. (K15's scope paragraph quotes the model's P13 value; that is P13, not SU5, and does not bear
on this review.)

**The proposal as reviewed.** Statistic: r(gain on form 1301 from day 0 to just before summer, change
on the same form over the summer). Pass: observed r in −.30 to −.65 **and** r on true (error-free)
scores < 0. Learners ≈ 8–10 years, maths, one school year then an 84-day summer.

---

## 1. What the sources report

### 1.1 Kuhfeld (2019): the only source of the band

Read: the KappanOnline version (Kuhfeld, 6 June 2019, "Rethinking summer slide: The more you gain,
the more you lose"), fetched and read directly for this review, not through a summary. Assumed to be
the online text of the print article with the DOI below.

- Data: NWEA MAP Growth (adaptive, Rasch-scaled RIT), "more than 3.4 million students", reading and
  maths, Figure 1 covering "the summer following kindergarten through 6th grade".
- The design of the gain–loss analysis, verbatim: "I estimated students' summer drops/gains from the
  spring to fall of 2017 and compared the degree to which students' summer learning patterns were
  associated with (a) students' race/ethnicity and gender, (b) students' test scores in the fall of
  2016 and their fall-spring score gain, and (c) a set of school and neighborhood characteristics".
- The number: "Knowing how much a student gained in the prior year alone explained between 22 and 39%
  of the variation in summer learning patterns (depending on the grade/subject)."
- Time adjustment: "I collected district calendars ... to check the amount of time each student had
  been in school after spring testing and before fall testing"; later, "researchers try to account
  for the within-school time in estimates of summer loss through simple assumptions about student
  learning rates". Drops are "reported in the scale of months of school-year learning".

What this does and does not establish:

1. **The range is not maths- or grade-specific.** 22–39% spans both subjects and every grade analysed
   (K to 6, or a subset; the article does not tabulate it). Which part of the range is maths at
   grades 3–5 is not reported.
2. **It is an observed-score R² with the spring sitting shared**: the spring 2017 score enters the
   fall–spring gain with a plus sign and the spring–fall change with a minus sign. The article makes
   no correction for this and does not mention regression to the mean.
3. **It probably carries a second artefact, from the time adjustment.** If, as in Atteberry & McEachin
   (same data family, §1.2), each student's score is projected to the last day of school with that
   student's own fall–spring daily rate, the projected summer change contains a term of about
   −(days after the spring test ÷ days between tests) × observed gain, ≈ −39/160 ≈ −0.24 × gain. That
   term makes the two quantities correlate negatively with no learning relation and no measurement
   error at all. Whether Kuhfeld's estimates used such per-student projection is not stated ("simple
   assumptions about student learning rates"). **Unverified, and potentially larger than the
   measurement-error artefact** (worked size in §2.1).
4. Converting R² to r assumes the "alone" figure is a one-predictor R² and the sign is negative. The
   text supports both ("the more students learned during the school year, the more likely they were
   to lose ground"). This gives r ≈ −.47 to −.62, as K15 derived.

### 1.2 Atteberry & McEachin (2021; working paper 2019)

Read: the EdWorkingPaper 19-82 (June 2019), fetched and read for this review: the model, the
projection method, Tables 4–5, Appendix A text. The AERJ version of record was not read.

- NWEA MAP, grades 1–8. A two-level model with one dummy per school year and summer, all coefficients
  random at the student level. "Because estimates from such a model are empirically Bayes shrunk, we
  believe these are conservative estimates of student-level variances and therefore preferable to
  simply calculating the raw standard deviation of summer gains, which almost certainly reflect a
  great deal of measurement error."
- Projection: "we calculate the average daily learning rate between each student's fall and spring
  NWEA test administrations ... To project scores to the start of the school year, we subtract from the
  student's observed fall score his or her individual daily learning rate multiplied by the number of
  days between the first day of school and the date of the test. We follow the same procedure for
  projecting scores to the last day of the school year." Spring tests average "39 days before the last
  day of school", fall tests "26 days after the first day".
- **The working paper reports no school-year–summer correlation.** Its correlation tables are summer
  against summer only (maths, Table 5: .03 to .65, adjacent summers .42–.65 except .53 → .03 across
  grade 5; the 1–5 and 5–8 panels are separate models). The random-effect covariance between a school
  year and the following summer is estimated by the model but not printed.

So this source gives no number for SU5, but it shows (a) the field's own authors treat raw change SDs
as dominated by measurement error, and (b) the projection method that would build a negative
gain–summer dependence into the estimator.

### 1.3 von Hippel, Workman & Downey (2018): the one error-corrected estimate

Read: the PMC author manuscript (PMC11139062), fetched and read for this review: the measurement
model, equation 4, Tables 3–4.

- ECLS-K:1999 and ECLS-K:2011, IRT theta scores standardised on fall of kindergarten. A three-level
  piecewise growth model of monthly learning rates per school year and summer, with exposure in months
  per child from test dates (so it "implicitly extrapolates beyond the test dates"). **The level-1
  error variance is fixed from the published test reliabilities** ("e_sct is test measurement error,
  whose variance, which must be fixed to identify the model, can be estimated by multiplying the test
  score variance by 1 − ρ"; reliabilities > .90). The random-effect correlations are therefore
  correlations of **true** learning rates.
- Child-level correlation of a school year's maths rate with the following summer's rate:

  | Cohort, period | Child level | School level |
  |---|---|---|
  | 1999, kindergarten → summer 1 | −.37 | −.62 |
  | 2011, kindergarten → summer 1 | −.50 | −.54 |
  | 2011, first grade → summer 2 | −.39 | −.61 |

  Reading, for contrast (1999, child level): −.33. The summer is also negatively related to the
  *next* school year (maths, child level: 1999 −.37; 2011 −.29 and −.21), consistent with rebound or
  with misallocation of learning between adjacent periods.
- Caveats: ages 5–7, not 8–10; in these data the mean summer change in maths is near zero (+.05 to
  −.02 SD per month), so the negative correlation arises without a mean loss. And the piecewise-linear
  model cannot test linearity within a year (two tests a year): a child whose learning slows in late
  spring gets an over-extrapolated school-year rate and an exaggerated summer loss, which is a
  model-misspecification route to a negative correlation that error correction does not remove. The
  latent −.37 to −.50 is an upper bound on the pure learning relation, not a clean estimate of it.

### 1.4 von Hippel & Hamrock (2019); Workman, von Hippel & Merry (2023); Kuhfeld & Soland (2021)

- von Hippel & Hamrock: scaling and change-of-form artefacts in seasonal gap estimates, plus
  reliability-adjusted standardised scores; searched the full text for this review. **No gain–summer
  correlation is reported.** Relevance to SU5: the simulator uses the same form on every sitting, so
  the change-of-form artefact is absent, but reliability (their main correction) is exactly what sets
  SU5's observed-score artefact.
- Workman et al.: means, SDs and replication across tests (via K15 §1.8); no gain–summer correlation.
  Their finding that tests disagree about summer variance is a reason not to transfer one vendor
  test's observed-score correlation to a different instrument.
- Kuhfeld & Soland: about two thirds of the NWEA grades 3–5 maths summer loss is projected, not
  observed (K15 §2.2). Whatever projection does to the mean, it does to the covariance too.
- Kuhfeld & Tarasawa (2020, NWEA brief "The COVID-19 slide") was named in the brief; it projects
  pandemic losses from prior summer-loss estimates and reports no gain–summer correlation. Not used.

## 2. Is the band defensible, and is the true-score condition supported?

### 2.1 How much of the observed correlation is artefact (worked, approximate)

Shared sitting. With gain G = (S − F) + (e_S − e_F) and summer change D = (A − S) + (e_A − e_S), and
independent errors of variance σ², Cov(G, D) = Cov_true − σ². The classical psychometric result
(negative bias in observed change correlations through a shared measurement; Rogosa, Brandt &
Zimowski 1982). For MAP maths at grades 3–5, take σ ≈ 3 RIT (a typical MAP standard error;
**unverified**, not read in a NWEA technical report here) and Atteberry & McEachin's shrunk true SDs
(school year 6.2–8.1, summer 3.7–5.2; shrunk, so true SDs are if anything larger):

- with true r = 0, observed r ≈ −9 / √((6.6² + 18)(3.7² + 18)) ≈ **−.20**; with larger true SDs
  (8 and 5), ≈ −.15.

Projection (if per-student, §1.1 point 3): an extra covariance of ≈ −0.24 × Var(observed gain)
≈ −0.24 × 62 ≈ −15 RIT², against −9 from the shared sitting. Together, observed r with **no** true
relation could reach ≈ −.4 (derived; depends on the unverified method and SEM).

So on NWEA a quarter to all of Kuhfeld's r ≈ −.47 to −.62 could be estimator artefact. The latent
estimates (§1.3, −.37 to −.50 at ages 5–7) say a real negative relation exists anyway, but its size
for maths at 8–10 is not pinned by any source.

### 2.2 The observed-score band −.30 to −.65

Not defensible as a counted target, for four reasons:

1. **It measures the instrument as much as the learner.** The shared-sitting artefact is −σ² over
   the product of the observed SDs: it is fixed by the simulated form's error variance relative to the
   spread of true change. Form 1301's reliability is a property of the simulator's test, not of
   learning; a less reliable form moves observed r toward the band with no change to the learning
   model, and a more reliable one moves it out. Matching a vendor adaptive test's (ρ ≈ .95) observed r
   with a different fixed form tests the forms' agreement, not the mechanism.
2. **The estimator does not match.** If Kuhfeld projected per student, the source's r includes an
   extrapolation term the simulator's statistic (raw day-0, pre-summer and post-summer sittings, no
   projection) cannot have. "As the source computed it" is then not achievable.
3. **The range is not the target population.** It pools reading and maths, K to grade 6; the maths
   grades 3–5 values within it are unknown.
4. **The ends are not sourced.** The derived range is −.47 to −.62; −.30 and −.65 are widenings, and
   the −.30 end is the one that matters for a model whose true relation is weak (−.30 is within reach
   of artefact alone on a noisy form).

Report it, with the decomposition the simulator can compute exactly (observed r, true r, and the
predicted artefact −σ²_spring / (SD_G,obs · SD_D,obs) from the form's own error variance).

### 2.3 The true-score condition

**Supported in sign, and a fair thing to count.** The one source that corrects for measurement error
(von Hippel et al. 2018, error variance fixed from reliabilities) finds child-level true correlations of
−.37 to −.50 in maths at ages 5–7. Atteberry & McEachin estimate the same covariance under EB
shrinkage but do not print it (working paper; the AERJ version was not read). No source corrects
Kuhfeld's NWEA figure.

But **"< 0" is too weak to discriminate**: with hundreds of learners per seed and five seeds, a true r
of −.03 passes, and almost any decay rule with noise in what is learned would produce that. A counted
condition should carry a magnitude. A defensible counted band, stated as a judgement: **true-score
r between −.20 and −.65**. The −.20 end is about half the smallest error-corrected maths estimate,
widened for the age gap (5–7 against 8–10) and for the latent estimates' own extrapolation bias (§1.3);
the −.65 end matches the proposal's outer limit and sits beyond the largest child-level estimate
(−.50). The lower end is the judgement and should be marked as one, as the neighbouring test's .15 is.

Two definitional points for "true score", because the simulator's choice of true score changes what
SU5 measures:

- **Form familiarity.** If the expected score on form 1301 includes a familiarity or practice term
  that grows over the year's sittings and decays over the summer (K15 notes familiarity decays with a
  longer half-life), the expected-score r carries a negative covariance that is test practice, not
  maths. The real comparator (adaptive IRT tests, latent ability) has little of that. Count the r on
  the latent maths level (mean θ, as the neighbouring test does), and report the expected-score r
  beside it.
- **Ceiling and floor of a fixed form.** If a sizeable share of learners is near the form's ceiling
  before summer, gains and losses are both compressed for them and the sign of the induced correlation
  is not obvious. Report the share at ceiling and at floor at the pre-summer sitting.

## 3. Verdict

- **Observed-score band −.30 to −.65: REPORT-ONLY.** Its size is set by the simulated form's
  reliability and, in the source, probably by per-student projection; neither is the learning
  relation, and the source range pools subjects and grades. Report observed r, true r and the
  predicted shared-sitting artefact together.
- **True-score condition: count it, with a magnitude.** Pass: r on latent maths level (mean θ) between
  **−.20 and −.65**, pooled over seeds, for M1F; the −.20 is a judgement from von Hippel et al. (2018)
  (−.37 to −.50, maths, ages 5–7, error-corrected), widened for age and for the latent model's own
  extrapolation bias. "< 0" alone is fair in direction but would pass nearly any model and should not
  be the counted form.
- **Guard (not a test):** observed r must be more negative than true r, by about the predicted
  artefact. A simulator in which it is not has an instrument bug.
- Disconfirming: true-score r > −.20 (no meaningful gain–loss dependence) or < −.65.
- If the programme keeps an observed-score condition counted despite this, the only version I can
  support is direction plus the decomposition: observed r < true r < 0, not a band.

## 4. Unverified

- Whether Kuhfeld (2019) projected scores per student, per grade, or not at all; the article says only
  "simple assumptions about student learning rates". The size of the projection artefact in §2.1
  rests on Atteberry & McEachin's method.
- The MAP standard error (≈ 3 RIT) used in §2.1 was not read in a NWEA technical document.
- Which grade and subject give 22% and which 39%.
- The AERJ version of Atteberry & McEachin was not read; it may print the school-year–summer
  covariances the working paper omits.
- The von Hippel et al. (2018) correlations are of monthly rates over child-specific exposures; for a
  simulator with one fixed calendar, rates and totals correlate identically, but the real estimate
  also mixes children with different summer lengths.
- No source gives an error-corrected gain–summer correlation for maths at ages 8–10.

## References

All DOIs resolved against Crossref (`https://api.crossref.org/works/<doi>`) on 2026-11-03; authors,
title, venue, volume, issue and pages matched. The working-paper DOI was resolved against DataCite.

- Atteberry, A., & McEachin, A. (2021). School's out: The role of summers in understanding achievement
  disparities. *American Educational Research Journal*, 58(2), 239–282.
  https://doi.org/10.3102/0002831220937285 (online 2020). Working paper: EdWorkingPaper 19-82 (2019),
  https://doi.org/10.26300/2mam-bp02 (DataCite). Read: working paper, full.
- Downey, D. B., von Hippel, P. T., & Broh, B. A. (2004). Are schools the great equalizer? Cognitive
  inequality during the summer months and the school year. *American Sociological Review*, 69(5),
  613–635. https://doi.org/10.1177/000312240406900501. Read: via K15 and the 2018 replication.
- Kuhfeld, M. (2019). Surprising new evidence on summer learning loss. *Phi Delta Kappan*, 101(1),
  25–29. https://doi.org/10.1177/0031721719871560. Read: KappanOnline version ("Rethinking summer
  slide: The more you gain, the more you lose", 6 June 2019), full.
- Kuhfeld, M., & Soland, J. (2021). The learning curve: Revisiting the assumption of linear growth
  during the school year. *Journal of Research on Educational Effectiveness*, 14(1), 143–171.
  https://doi.org/10.1080/19345747.2020.1839990. Read: via K15 §2.2.
- Kuhfeld, M., & Tarasawa, B. (2020). *The COVID-19 slide: What summer learning loss can tell us about
  the potential impact of school closures on student academic achievement* (NWEA research brief). No
  DOI. Not read; not used.
- Rogosa, D., Brandt, D., & Zimowski, M. (1982). A growth curve approach to the measurement of change.
  *Psychological Bulletin*, 92(3), 726–748. https://doi.org/10.1037/0033-2909.92.3.726. Cited for the
  general result on measurement-error bias in observed change correlations; not re-read here.
- von Hippel, P. T., & Hamrock, C. (2019). Do test score gaps grow before, during, or between the school
  years? Measurement artifacts and what we can know in spite of them. *Sociological Science*, 6,
  43–80. https://doi.org/10.15195/v6.a3. Read: full text searched for this review.
- von Hippel, P. T., Workman, J., & Downey, D. B. (2018). Inequality in reading and math skills forms
  mainly before kindergarten: A replication, and partial correction, of "Are schools the great
  equalizer?" *Sociology of Education*, 91(4), 323–357. https://doi.org/10.1177/0038040718801760.
  Read: PMC author manuscript (PMC11139062), measurement model and Tables 3–4.
- Workman, J., von Hippel, P. T., & Merry, J. (2023). Findings on summer learning loss often fail to
  replicate, even in recent data. *Sociological Science*, 10, 251–285.
  https://doi.org/10.15195/v10.a8. Read: via K15 §1.8.
