# Blind target review: G2_partial and V8E_r_value_pre (2026-11-03, Denver)

This review judges two **targets**: each band and whether its sources support it for the statistic as the harness
computes it. It does not judge the simulator.

**What was read.** `patterns.py`: `v5b_patterns` (l. 545–569), the G2 verdict (l. 2299), `v8e_stats` (l. 2040–2068),
`readout` and the year-2 snapshot (l. 2186–2196, 2251–2255). `targets.py` (`CORRECTED`, `STAT_IN_DOUBT`,
`V8F_CALIB`). `target-ages.json` (both rows). [`reviews/2026-11-04-target-review-P7-RG1-G2-AT2.md`](2026-11-04-target-review-P7-RG1-G2-AT2.md) (header and G2).
`a literature note/` K25 (1.2–1.5, 6.2–6.3, table), the K25 addendum, K5 3.1.
Sources fetched: Baker et al. 2004 (author PDF, full), Pardos et al. 2014 (journal PDF, full).

**Not opened:** `out/`, STATUS, QUEUE, PREREGISTRATION, any RESULT file, anything under a private research folder of the programme or
`a separate study`. **Disclosed:** lines 12–17 of the earlier review quote a P7 and an RG1
simulator value. Neither row is reviewed here. I saw no value for G2 or V8E.

DOIs checked at api.crossref.org: 10.1145/985692.985741, 10.18608/jla.2014.11.6, 10.3233/978-1-60750-028-5-507,
10.1111/cdev.12458, 10.1037/0022-0663.97.2.184.

---

## Row 1: `G2_partial`, band (−[sealed], −[sealed])

**Statistic.** Year-2 maths attempts from the summer onward, so ages about 9.5–10.5. Each learner's gaming rate is
the share of attempts logged `behav == 1`. That is the simulator's true state, with no detector or observer error.
The post score is the end-of-year-2 maths test. Both are residualised on the start-of-year-2 maths test, then
correlated. This is a partial r with one covariate.

**Sources.**
- **Baker, Corbett, Koedinger & Wagner 2004**, CHI, 10.1145/985692.985741. Read: FULL.
  - Sample: 70 students aged about 12–14 in 5 classrooms, on one 2-period scatterplot unit.
  - Gaming was time-sampled, about 8 observations a student. The outcome was a post-test at the end of the unit.
  - With gaming: post-test r −.38; pre-test r −.27 (Table 2). Pre-test with post-test: r .32 (Table 1).
  - Partial controlling for pre-test and general achievement: −.34, F(1,59). General achievement was the
    end-of-course test.
  - **(derived) Partial on the pre-test only**, the harness's covariate, rebuilt from Tables 1–2: **−.32**, Fisher
    95% interval **[−.52, −.09]** (n 70).
- **Pardos, Baker, San Pedro, Gowda & Gowda 2014**, JLA 1(1), 107–128, 10.18608/jla.2014.11.6. Read: FULL.
  - Setting: ASSISTments over a whole school year in Worcester middle schools, mostly grade 8. Gaming was a log
    detector (A′ .80, κ .37), validated against 3,075 field observations.
  - Gaming with the end-of-year MCAS score, raw: −.43 and −.30 on original items, −.33 and −.25 on scaffolds
    (n 626 and 762).
  - Prior achievement was not partialled. In the stepwise model (Table 9), gaming entered first and was dropped
    once in-tutor percent correct and the affect terms were in.
- **Cocea, Hershkovitz & Baker 2009**, AIED, 10.3233/978-1-60750-028-5-507. Read: ABS. Gaming harms learning within
  steps ("immediate"). No r was read.
- **Age-appropriate evidence: none found.** Every sized study of gaming against learning that I found is from middle
  school or later. Reasoning Mind field observations (Ocumpaugh et al. 2013, 10.1007/978-3-642-39112-5_74; REC)
  are elementary-age and report no outcome correlation.

**How the instrument differences move the expected value.**
- **Covariate.** Pre-test alone instead of pre-test plus general achievement changes the partial by .02
  (−.32 against −.34).
- **Measurement error.** The harness's gaming rate is error-free and pooled over a year of attempts. Eight sightings
  per student is a low-reliability count. Both push the harness's partial *larger* in magnitude than the source's.
- **Covariate strength.** Over a year, the pre-test predicts the post-test far better than .32. Residualising on a
  strong pre-test removes the part of gaming that tracks prior level, which pulls the partial *toward zero*.
  - (derived, illustrative: raw −.37, r(gaming, pre) −.3, r(pre, post) .7–.8) Pardos-shaped inputs give about
    −.23.
  - Pardos's Table 9 points the same way: with performance in the model, gaming's unique share is small.
- **Sign.** Negative in every source and every year. Nothing in these differences predicts a reversal.

**Verdict: STANDS at (−.55, −.09).**
- The single-study interval is the most the evidence can defend.
- For the harness's own covariate, Baker's data give [−.52, −.09], which is the same band to within .03.
- The two instrument effects pull in opposite directions, so the band stays wide and keeps its zero-side edge
  at −.09.
- Age match is OFF: the band is an extrapolation from ages 12–14, and `target-ages.json`'s `match: OFF` should stay.

---

## Row 2: `V8E_r_value_pre`, band (.06, .32)

**Statistic** (`v8e_stats`):
- **Value.** The latent maths `value` snapshot taken just after the year-1 summer, at age about 9.5, passed through
  `readout` at reliability .80 (seeded stream).
- **Achievement.** The start-of-year-2 maths test: 40 fresh items on the components taught so far.
- **The correlation is therefore observed-scale** on both sides: a self-report-like value against a test, not a
  grade. Its age is one point, about 9.5.

**Sources** (all r observed, against tests):
- **Garon-Carrier et al. 2016**, *Child Development* 87(1), 165–175, 10.1111/cdev.12458. Read: SECONDARY (K25 1.2
  and its addendum, both FULL). N 1,478; motivation α .75–.81, which matches the .80 readout.
  - Grade 1 (age about 7): **.13** [.08, .18].
  - Grade 2 (age about 8): **.11** [.06, .16].
  - Grade 4 (age about 10): **.22** [.17, .27].
- **Lepper, Corpus & Iyengar 2005**, *JEP* 97(2), 184–196, 10.1037/0022-0663.97.2.184. Read: SECONDARY (K5 3.1,
  FULL). Grades 3–8 pooled, standardised tests: **.27** [.20, .33]. GPA gave .34, which does not apply here because
  the harness's achievement is a test. No by-grade test r is reported, and the pool runs older than the harness.
- **TIMSS 2019, Grade 4** liking of maths: η .19–.24 (K25 1.4, derived). Three categories understate a continuous r
  by about a tenth, so about .21–.26.
- **Age trend** (K25 6.2): the correlation rises from Grade 1 to Grade 4.

**Fit to the harness.**
- The harness's age, 9.5, sits between Garon-Carrier's Grade 2 and Grade 4 points and nearer Grade 4.
- The current lower edge, .06, is the bottom of the Grade 2 interval, measured at about age 8, younger than the
  harness.
- The upper edge, .32, is Lepper's interval, pooled over ages up to 14.
- Points at the harness's age: .22 (G4), .21–.26 (TIMSS G4), and .11 (G2, a year and a half younger).

**Verdict: RE-STATE (.06, .32) → (.12, .30)**, prospective, from the next registration.
- The lower edge is the age-interpolated floor: the G2 point .11, plus the documented rise toward G4.
- The upper edge holds Lepper's pooled estimate (.27) and TIMSS G4 (.26) within it, but not Lepper's interval
  bound, which reaches age 14.
- Keep the band observed-scale. A latent-against-test version would scale by about 1/√.8 ≈ 1.12, to (.13, .34),
  and is not what the harness computes.
- `match` moves from PART to ON for age; the instrument match (self-report against test) is already ON.
