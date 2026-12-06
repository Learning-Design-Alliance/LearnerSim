# Blind target review: P7, RG1, G2, AT2 (2026-11-04)

This review judges the **targets**: the band each pattern must hit and whether its source supports that band.
It does not judge the simulator.

**What was read.** `patterns.py`: `BANDS`, `p7_memory`, `v5b_patterns` (G2), `v6b_end` (AT2) and the
`RG1_bottom_share` line with its verdict. `targets.py` (no entry for these four). `DATASETS.md` (RG1, AT2 rows).
Strands H1 (§1a, 1d, 1e), I2 (3.1–3.2), K9 (1.5, AF1, AF5), K4 (1.7, 1.8, table), F3 4.1, K35 §4, K41 §3, K42 and K49 (RG rows).
Baker et al. 2004 was read in full from the author PDF.
Nothing under `out/`, a private research file of the programme, STATUS, QUEUE, PREREGISTRATION or TRIAGE-LOG was opened.

**Blindness breaches, disclosed.** Two of the files I read quote simulator output:
- H1 §1e, which the brief told me to read, gives P7 "item ratio .28 / .32; level ratio 1.10 / 1.11".
- A grep line from `README.md` shows an RG1 value of ".50 / .51".

I saw both numbers. For that reason the P7a verdict below is report-only and not a re-stated band. It also
carries no band that lands near the number I saw.

DOIs were checked on api.crossref.org on 2026-11-04. Each title and first author matched:
- 10.1145/985692.985741
- 10.18608/jla.2014.11.6
- 10.1037/0022-0663.99.4.715
- 10.1037/0022-0663.76.1.3
- 10.1037/0022-0663.76.6.1291
- 10.1037/0022-3514.47.5.1043
- 10.1111/jedm.12290

---

## P7: item memory and domain-level memory

**Band.** `P7_item_ratio` must be ≤ [sealed]. `P7_level_ratio` must fall in [[sealed], [sealed]].

**Statistic.**
- (a) `P7_item_ratio` is the item advantage at a calendar lag of exactly 3 days divided by the advantage at
  lags of 0–1 days. The advantage is accuracy on the probability scale, minus the first-exposure accuracy in the
  same learner × component × week cell.
- (b) `P7_level_ratio` uses year 2, first exposures, maths only. It is the cross-validated log-loss gain from a
  20-day item-adjusted level mean taken 21 school days earlier, divided by the same gain taken 1 day earlier.

**Sources.** Both are this programme's own studies, not published papers.
- (a) comes from the exposure study.
- (b) is attributed in the registration to "65–77% (state-timescales)".

### Findings for (b)

- **Misattributed.** The 65–77% figure comes from `graph-state` M3, not `state-timescales` (H1 §1e, confirmed
  against the H1 §1d table). `state-timescales` measured a within-session state that resets between sessions,
  so it gives no 30-day number at all.
- **The construct differs.** M3 measures forecast skill by time since the last evidence *on that skill*, while
  the general level keeps updating from other skills. The harness freezes the level. The closer analogue is
  grey-box's frozen 30-day pass. H1 derives its ratio as:
  - XES3G5M ≈ 0.59
  - Eedi ≈ 0.63
  - ASSISTments ≈ 0.06
- **The band is still supported once the corpora are chosen.**
  - On the two corpora whose level analysis passed its floor beyond the next answer (XES3G5M and Eedi; H1 §1d
    dynamic-level), the estimates are 0.59–0.63 frozen and 0.65–0.77 from M3. [0.55, 0.85] covers all of them.
  - ASSISTments' 0.06 is excluded on that floor, and the exclusion must be stated.
  - No interval is published on any of these ratios, so the band's width is a judgement, not a CI.

### Findings for (a)

The source is XES3G5M exposure. Its reading is "+1 to +1.7 logits within half an hour, nothing after three days";
the bins are withheld until the exposure study is published. The ≤ 0.20 band has four problems.

- **It depends on the reference bin.** H1 derives the ratio as 0.15–0.28, depending on which "≤ 1 day" bin is
  the denominator. The harness denominator pools 0–1 day, so it depends on how lags are distributed inside that day.
- **The numerator falls on a bin boundary.** A lag of exactly 3 days sits between the 1–3 day bin and the 3–7 day bin.
- **The scales differ.** The source is in logits and the harness uses accuracy differences. A ratio of logit
  advantages is not a ratio of accuracy advantages near ceiling.
- **The second corpus disagrees.** ASSISTments keeps much of its same-day advantage at 1–3 days, a far higher
  ratio. Its item-over-skill contrast (V3) is null, so it has no separable item memory, but the band then rests
  on one platform that re-serves items.

### Verdict

**RE-STATE (b), REPORT-ONLY (a).**
- **(b) keeps [0.55, 0.85].** Change its source to "graph-state M3 (0.65–0.77) and grey-box frozen 30-day pass
  (0.59 XES3G5M, 0.63 Eedi; derived in H1 §1e). ASSISTments (0.06) is excluded because its level floor fails
  beyond the next answer." Note that this is a grain match, not an identity: the source uses a model state and
  the harness uses a windowed mean.
- **(a) is report-only.** If a band is wanted later, re-derive it on the harness's own scale: accuracy, a lag of
  exactly 3 days, and the harness's lag mix inside 0–1 day, computed on XES3G5M itself. Do not take it from logit
  bins. The H1 range of 0.15–0.28 is the only sourced reading, and it is from one corpus.

---

## RG1: the share of rapid guesses made by the bottom third

**Band.** The verdict is `RG1_bottom_share ≥ 0.50` (patterns.py line 2268). The key is not in `BANDS`.

**Statistic.** The bottom third on the prior maths score (`pre_maths`) is taken from all learners. The statistic
is that third's share of all rapid guesses made on the platform.

**Sources.** The pattern ID is used for four different things in the strands:
- K35 RG1: low *value* leads to rapid guessing. Hofverberg 2022 reports 22% against 6–10% in the bottom 5% of
  value. It is sign-only.
- K42 RG1: the share of disengaged learners.
- K49 RG1 and K41 ES13: lower *attainers* rapid-guess more. This is the harness's construct.

K41 ES13 and K49 RG1 rest on three samples, all read at abstract level and all sign-only:
- Welling et al. 2026: NEPS, Grades 2–4, using engaged-response ability.
- Deribo et al. 2021: adults (doi 10.1111/jedm.12290).
- Wise, Pastor & Kong 2009: university students, where SAT was the only examinee predictor.

`DATASETS.md` cites Wise & Kong for the low-stakes design, not for any share.

**Findings.**
- **No source gives a share by attainment third, or a ratio between thirds.** If rapid guessing is unrelated to
  attainment, the null value is 1/3.
- **A share of 0.50 is a specific size.** It means the bottom third rapid-guesses at twice the rate of the other
  two-thirds combined: (0.50 / 0.333) ÷ (0.50 / 0.667) = 2.0. No source sizes this.
- **The design differs.** All the sources are low-stakes *tests*, while the harness counts *practice* attempts
  across a year.
- **The threshold sits at a knife edge.** A ≥ test on a share with no band makes seed noise decide the verdict.

**Verdict: RE-STATE as a sign check.**
- The pass condition becomes `RG1_bottom_share > 1/3`, with the across-seed interval excluding 1/3.
- The size is report-only until a sized source exists. The nearest candidate is the programme's own PISA 2022
  item-timing data (`DATASETS.md`): it would give the bottom-third share on a low-stakes test at age 15. It should
  be labelled a test-to-practice transfer.
- The pattern ID should be renamed or qualified, because K35, K42 and K49 each use RG1 for a different statistic.

---

## G2: gaming the system (share, heavy share, partial correlation)

**Bands.**
- `G2_share`: [0.01, 0.06]
- `G2_heavy`: [0.05, 0.20]
- `G2_partial`: [−[sealed], −[sealed]]

**Statistic** (year 2, maths attempts):
- `G2_share`: the share of attempts that are gaming.
- `G2_heavy`: the share of learners who game on more than 10% of their attempts.
- `G2_partial`: the correlation of gaming rate with the post score, after residualising both on the prior maths
  score only.

**Source.** Baker, Corbett, Koedinger & Wagner (2004). The attribution is correct. Read in full:
- N = 70 middle-school students on one Cognitive Tutor lesson (scatterplots), with a pre-test and a post-test at
  the end of the lesson.
- Behaviour was **time-sampled**: "563 observations … an average of 8.0 observations per student", each 20 seconds.
- Gaming took 3% of observations.
- 17 students (24%) were ever seen gaming. 8 students (11%) were seen gaming on more than 10% of their observations.
- Gaming correlated with the post-test at r = −0.38, F(1,68). Controlling for the pre-test *and general academic
  achievement*, the partial correlation was 0.34, F(1,59). It is printed unsigned, and the context makes it negative.

**Findings.**
- **Share: the band is right, but the unit is not.**
  - The source's 3% has a binomial interval of 1.9–4.8%, which clustering widens. A replication in ASSISTments
    gives 1.5% of 3,075 field observations (Pardos et al. 2014, K9 AF1). [0.01, 0.06] spans both.
  - Both sources count *share of observed time*. The harness counts *share of attempts*. Gaming attempts are fast,
    so an attempt share overstates the time share.
  - **Fix:** weight attempts by response time (`rt`), or keep the band and report the attempt share alone.
- **Heavy share: no defensible band on this statistic.**
  - With about 8 observations per learner, "more than 10%" means one or two sightings. The source's heavy share
    mixes true rate with the noise of sampling eight windows: a learner who truly games 5% of the time is seen at
    least once with probability 1 − 0.95⁸ ≈ 0.34.
  - A year-long attempt share is a different and much less noisy quantity.
  - The source's own interval is wide: 8/70 = 11%, Wilson interval 5.9–21%.
  - **Report-only**, unless the harness reproduces the protocol: sample about 8 windows of 20 s per learner within
    one unit, then apply the threshold.
- **Partial correlation: the band is narrower than the single study allows.**
  - With n ≈ 62 analysed and 2 covariates, the Fisher-z 95% interval on −0.34 is [−0.55, −0.09]. The raw −0.38 at
    n = 70 has the interval [−0.57, −0.16].
  - Pardos et al. 2014 replicates the sign at r −0.30 to −0.43, against an end-of-year state test. That figure is a
    raw correlation, not a partial one.
  - The design differs in two ways. The harness controls only for prior score, not general achievement. Its outcome
    is the end of the year, while the source's is the end of the lesson.
  - A band equal to the single study's interval is the most that can be defended.

**Verdict: RE-STATE.**
- `G2_share` keeps [0.01, 0.06], computed time-weighted (or labelled as an attempt share, and report-only).
- `G2_heavy` is REPORT-ONLY.
- `G2_partial` becomes [−[sealed], −[sealed]]: the Fisher [sealed] interval of Baker et al. 2004, consistent with the sign and
  size in Pardos et al. 2014.

---

## AT2: correlation of failure-ability attributions across maths and verbal

**Band.** `AT2_r` must be ≤ 0.35.

**Statistic.** Across learners, the correlation between each learner's share of failure attributions that are to
ability in maths and the same share in verbal. Each share is a count accumulated over many attributions, so it is
close to error-free.

**Sources.** K4 table row A3 says "weak". It cites Cutrona et al. 1984, F3 4.1 and Tulis et al. 2016. None of them
gives 0.35 for attributions:
- **Cutrona, Russell & Jones (1984)** concerns cross-situational consistency of an *attributional style
  questionnaire* in adults, not domains. Read at abstract level: "only weak evidence".
- **Marsh (1984) and Marsh et al. (1984)** measured attributions by domain with the Sydney Attribution Scale,
  reading and maths, Grade 5, N = 559. The strand says the domain correlations "were not read". A search on
  2026-11-04 did not recover them.
- **Tulis et al. (2016)** reports domain specificity of *error reactions*, unsized.
- **0.35 is Goetz et al. (2007)'s figure for *academic emotions*.** It is the upper bound for non-neighbouring
  subjects in Grade 8: "all coefficients were below .35 in the Grade 8 sample and below .20 in the Grade 11
  sample". Goetz lists attributions among weakly related constructs only in its review section, citing others.

**Findings.**
- **The band is borrowed from a different construct.** It takes the emotions number and applies it to attributions.
- **The age is chosen, not derived.** Grade 11 would give 0.20.
- **The reliability treatment differs.** Goetz's coefficients are observed self-report correlations, attenuated by
  scale reliability. The model's count share is not attenuated. With reliabilities near 0.85, the latent equivalent
  of 0.35 is about 0.41 (derived: 0.35 / 0.85). The cap is therefore too tight even on its own terms.
- **The sources support direction only:** attributions are domain-specific and weaker across domains than
  achievement.

**Verdict: REPORT-ONLY.**
- If an ordinal check is wanted, the sourced one is relative, not absolute: `AT2_r` should be less than the same
  run's correlation between maths and verbal achievement (Goetz: affect is less general than performance; F3: .67
  against .10 for self-concept). It must be labelled as a transfer from emotions and self-concept to attributions.
- A sized band needs Marsh 1984's reading × maths SAS correlations, read from the paper and disattenuated, or the
  programme's own multi-subject data (`DATASETS.md` lists AT2 there).

---

## Sources

- Baker, R. S., Corbett, A. T., Koedinger, K. R., & Wagner, A. Z. (2004). Off-task behavior in the Cognitive Tutor
  classroom: When students "game the system". *Proceedings of CHI 2004*, 383–390.
  https://doi.org/10.1145/985692.985741 (read in full, author PDF)
- Pardos, Z. A., Baker, R. S., San Pedro, M., Gowda, S. M., & Gowda, S. M. (2014). Affective states and state
  tests. *Journal of Learning Analytics*, 1(1), 107–128. https://doi.org/10.18608/jla.2014.11.6 (via K9 1.5)
- Goetz, T., Frenzel, A. C., Pekrun, R., Hall, N. C., & Lüdtke, O. (2007). Between- and within-domain relations of
  students' academic emotions. *Journal of Educational Psychology*, 99(4), 715–733.
  https://doi.org/10.1037/0022-0663.99.4.715 (via F3 4.1, read in full there)
- Marsh, H. W. (1984). *Journal of Educational Psychology*, 76(6), 1291–1308.
  https://doi.org/10.1037/0022-0663.76.6.1291
- Marsh, H. W., Cairns, L., Relich, J., Barnes, J., & Debus, R. L. (1984). *Journal of Educational Psychology*,
  76(1), 3–32. https://doi.org/10.1037/0022-0663.76.1.3 (domain correlations not read)
- Cutrona, C. E., Russell, D., & Jones, R. D. (1984). *Journal of Personality and Social Psychology*, 47(5),
  1043–1058. https://doi.org/10.1037/0022-3514.47.5.1043
- Deribo, T., Kroehne, U., & Goldhammer, F. (2021). Model-based treatment of rapid guessing. *Journal of
  Educational Measurement*, 58(2), 281–303. https://doi.org/10.1111/jedm.12290
- Welling et al. (2026), ERIC EJ1521229, and Wise, Pastor & Kong (2009), ERIC EJ834164: abstracts as quoted in
  K41 §3. Their DOIs were not checked here.
- Programme studies, via H1: the exposure study, `graph-state/` (M3),
  `grey-box/` (S3, frozen 30-day pass) and `dynamic-level/`.
