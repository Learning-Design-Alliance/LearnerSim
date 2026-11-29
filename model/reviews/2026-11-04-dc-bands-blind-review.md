# Blind target review: dimensional-comparison bands DC1–DC4 for a test-scored, four-domain harness at ages 8–10

Date: 2026-11-04 (written 2026-11-03). Reviewer: claude/unspecified, blind to the simulator's output.

**Blindness.** Read: `explore_selfconcept.py` (`stats` and the readout code around it), `targets.py` (`V8F_SC_ROWS` and the lines around it), `a literature note` and `K53-dimensional-comparison-tests-and-levels.md`, and the accepted manuscript of Guo et al. (2018) (ACU Research Bank, public DSpace API; Results text only, Table 2 is not in the text). Not opened: `out/`, `STATUS.md`, `a working note not in this repository`, [`PREREGISTRATION.md`](../PREREGISTRATION.md), `TRIAGE-LOG.md`, anything else under `reviews/`, anything in any of the programme's private research folders. Nothing in this review knows what the simulator produces.

DOIs checked at api.crossref.org this session: Guo et al. 2018 (10.1016/j.learninstruc.2018.07.007), Arens & Preckel 2018 (10.1016/j.cedpsych.2018.06.003), Ehm, Lindberg & Hasselhorn 2014 (10.1007/s10212-013-0198-x). The rest are as verified in K14/K53. Arens & Preckel 2018 has a green copy at peDOCS (OpenAlex), but the host reset every connection again on 2026-11-03. Neither elementary-school I/E paper has an abstract in OpenAlex. Both stay unread, and they are the two sources most likely to change the verdicts below.

## What the statistics are

`stats()` runs, for each domain d of {maths, science, verbal, history}, an OLS of z-scored SC_d on all four z-scored domain tests. The paths are **total, student-level paths**: the regression is pooled over classes, with no class mean and no centring. Near partner: maths↔science, verbal↔history. The far set is the other two domains. Each row is a mean over the four target domains:

- DC1 = mean near coefficient; DC2_far = mean over d of the mean of its two far coefficients; DC2_gap = DC1 − DC2_far;
- DC3 = mean over d of **per-domain** ratios (near/matching, far-mean/matching). This is a mean of ratios, not the ratio of means that K53 tabulates;
- DC4 = mean SC correlation of the two near pairs minus the mean of the four far-pair correlations.

Harness: one ≈40-item test per domain (reliability ≈ .85), year 1, learners 8–10, self-concept observed at reliability .85 (plus a latent readout).

## 1. What the evidence supports, row by row

### Weighting

Each source is scored on four axes: instrument (test or grade), age, number of domains in the regression, and level (total or within-class). Only one source is close on age and instrument: **Guo, Marsh, Parker & Dicke (2018)**. It covers Grade 4 (about age 10), IRT test scores, three domains (reading, maths, integrated science), 67,386 students in 15 countries, and within-class student-level paths. Everything else is two or more axes away:

| Source | Instrument | Age | Domains | Level | Weight here |
|---|---|---|---|---|---|
| Guo et al. 2018 | tests | 10 | 3 | within-class (L2 cross paths ≈ 0) | **primary; carries every age-10 number** |
| Marsh, Abduljabbar et al. 2015 | tests | Gr 4 & 8 | 2 (maths–science) | total | direction and age trend only; 2-domain inflates cross paths; SC averaged with intrinsic motivation |
| Marsh, Kuyper et al. 2014 | tests and marks | 14.7 | 3 | total | instrument contrast in one sample; age far off |
| Wolff & Möller 2022 (IPD) | tests and grades | 11–17 | 2 | total | instrument and age direction |
| Marsh, Lüdtke et al. 2015 | grades | 14–15 | 5–6 | total | **source of the current bands**; instrument and age both off |
| Möller et al. 2020; Jansen et al. 2015 | mixed | mixed; Gr 9 | many; 5 | — | direction only (abstracts) |

### The fact that decides most rows: at age 10, science is not maths's near partner

In Guo et al. (2018), the student-level paths at age 10 on tests are as follows. Matching paths: reading .422, maths .422, science .191. Cross paths: reading→maths −.088, science→maths +.032, maths→reading −.064, science→reading +.035, maths→science −.087, reading→science **+.140**. Maths→science is a contrast. Science→maths is about zero. Reading→science is an assimilation, about three-quarters of science's own matching path. TIMSS Grade 4 science is integrated science (45% life science). K14 §1.4 already found that maths–science is a near pair only where "science" behaves like physics, and that biology sits with the verbal subjects. At ages 8–10 there is no physics. So the harness's `FAMILY` classification files the one positive cross-domain path in the age-10 data (verbal→science) as **far**, and files a contrast (maths→science) as **near**. History has no age-10 source at all. In adolescent grades it sits mid-continuum (Marsh et al. 2015 S2: history–physics SC r .250, history–German .208), so verbal–history is not an established near pair at any age in these sources.

### Applying the harness's own definitions to Guo's paths (derived)

History is absent, so history's coefficients are set to 0 here. That is an assumption, and it is stated as one.

| Target SC | matching | near (harness) | far mean (harness) | near/match | far/match |
|---|---|---|---|---|---|
| maths | .422 | science +.032 | (verbal −.088, history 0) −.044 | +.076 | −.104 |
| science | .191 | maths −.087 | (verbal +.140, history 0) +.070 | −.455 | +.366 |
| verbal | .422 | history (0, no source) | (maths −.064, science +.035) −.0145 | 0 | −.034 |
| mean of 3 | | **DC1 −.018** | **DC2_far +.004** | **DC3n −.126** | **DC3f +.076** |

DC2_gap would be −.022. If history were treated like a second verbal subject, the verbal row would change, but no source gives a verbal–verbal path at age 10. **One study carries every number in this table.** The direction of each pair is still corroborated elsewhere: maths↔verbal is a contrast in every source, and Jansen et al. (Gr 9) and Guo et al. agree that science achievement barely moves maths self-concept.

### Level and measurement corrections (direction only)

- **Level.** Guo's student-level paths are within-class, and their class-level cross paths are "trivial" (constrained to zero). So total cross paths ≈ within cross paths. Total matching paths are smaller than within ones, because the class-level matching (BFLPE) paths are negative: maths −.323, reading −.222, science −.161. Total-level |cross/matching| ratios are therefore somewhat **larger** than Guo's. The size of the correction depends on the class share of achievement variance, which the sources read here do not give.
- **Instrument at a fixed age.** Tests give a smaller matching path than grades, and a far cross path of about the same size (Marsh et al. 2014: matching .408 against .759; far −.182 against −.167). So |far/matching| on tests is roughly twice the grade value (−.45 against −.22; IPD −.44 against −.29). The near path is more positive on tests (+.061 against −.086).
- **Domains.** In grade data, far/matching runs about −.1 in 5–6-domain models against −.2 to −.25 in 2-domain models (Marsh et al. 2015). The harness has four domains and two far predictors per target, so its far coefficients should sit at or below Guo's 3-domain values in magnitude.
- **Observed readout** (an inference, not from a source). Noise in the z-scored dependent variable at reliability .85 scales every path by about √.85 ≈ .92, leaves the DC3 ratios unchanged, and scales the DC4 correlations by about .85. Error in the predictor tests (≈ .85) biases a multiple regression on correlated predictors: it moves weight from the own test to the others, so matching paths fall and cross paths rise toward positive. Its size depends on the harness's achievement correlations, which this review does not know. Guo's values are latent SC on plausible values, so they are nearer the latent readout.
- **DC3's mean of ratios.** Science's matching path at age 10 (.191) is less than half the others. A per-domain ratio with a small denominator dominates the mean (−.455 and +.366 above), so DC3 as computed is unstable in exactly the domain whose age-10 structure is least settled.

### Bands the evidence supports

| Row | Evidence-supported value at ages 8–10, tests, 4 domains, total level | Carried by |
|---|---|---|
| DC1_near | Maths–science pair mean −.028 (derived: +.032, −.087); verbal–history no source; no source puts a DCT-near path above +.09 at any age, and age-10 paths are about half adolescent ones. **−.06 to +.08** | Guo 2018 alone at age 10 |
| DC2_far (as defined) | Pooled over the harness's far set ≈ 0 (−.08 to +.05 depending on history): maths↔verbal −.064/−.088, science↔verbal +.035/+.140. No band with a sign is supported | Guo 2018 alone |
| DC2_far, maths↔verbal pair only (suggested split) | −.064, −.088 within-class; total-level the same (L2 ≈ 0); 4-domain dilution ≤ 3-domain. **−.12 to −.03** | Guo 2018; sign in every source |
| DC2_gap | Maths SC +.12, science SC −.23, verbal SC unknown: sign not established | Guo 2018 alone |
| DC3_near_ratio | Maths +.08, science −.46; mean of ratios −.13 (derived), dominated by science's .191 | Guo 2018 alone |
| DC3_far_ratio (as defined) | +.08 pooled (derived), because reading→science is +.73 of matching | Guo 2018 alone |
| DC3_far_ratio, maths↔verbal only (suggested split) | Within-class −.15 to −.21; total level larger in magnitude (BFLPE); 4-domain dilution smaller; tests double the grade ratio. **−.30 to −.10** | Guo 2018; direction from Marsh 2014, IPD, TIMSS 2007 |
| DC4 | SC r among maths/reading/science .249–.374, maths–reading .256, so maths–science minus maths–reading lies in −.007 to +.118 (derived; Table 2 not in the AM text). Far-pair r is positive at this age (.23–.32; Möller 2020 via Wan; Wan et al. 2021), not negative as at 14–15. **−.05 to +.15** (latent); the observed readout is about .85 × that | Guo 2018 for the near–far split; Wan/Möller for the level |

## 2. Which current bands are grade-based

All five path-based rows rest on Marsh, Lüdtke et al. (2015). That source uses **midterm grades** as achievement, at ages 14–15, in 5–6-domain models (K53 Q2; K14 §1.4). So DC1_near (−.03, .10), DC2_far (−.15, −.03), DC2_gap (.04, .22), DC3_near_ratio (−.05, .15) and DC3_far_ratio (−.25, −.05) are grade-based. DC1 also cites Möller et al. 2020 (mixed instruments) and Jansen et al. 2015 (both instruments, direction only). DC3_far_ratio is where the mismatch matters most, because tests about double |far/matching| at a fixed age (K53 reading 1). Coincidentally, DC2_far's grade-based absolute value overlaps the age-10 test value for the maths–verbal pair.

DC4 (.15, .55) does not depend on the achievement instrument. It is **adolescent** (ages 14–15), and that is where its mismatch lies. K14 itself said "at age 10 expect the low end", and the age-10 evidence lies below the band. Its second clause ("near-pair r above every far-pair r") is not supported at age 10.

Level: the current bands are total paths (Marsh 2015 is single-level), so they match the harness on level. The age-10 test source does not (within-class).

## 3. Verdicts

| Row | Current | Verdict |
|---|---|---|
| DC1_near | −.03 to +.10 | **RE-STATE to −.06 to +.08.** One age-10 study, and half the statistic (verbal–history) has no source |
| DC2_far | −.15 to −.03 | **REPORT-ONLY** as defined: the harness's far set mixes a contrast (maths↔verbal) with an age-10 assimilation (science↔verbal). If split, maths↔verbal far path **−.12 to −.03** is supported |
| DC2_gap | +.04 to +.22 | **REPORT-ONLY**: the sign is not established at age 10 under the harness's classification |
| DC3_near_ratio | −.05 to +.15 | **REPORT-ONLY**: grade-based, one study at age 10, and the mean of per-domain ratios is dominated by science's small matching path |
| DC3_far_ratio | −.25 to −.05 | **REPORT-ONLY** as defined (grade-based; the pooled age-10 value is positive). If split, maths↔verbal far/matching **−.30 to −.10** is supported |
| DC4_near_minus_far | +.15 to +.55 | **RE-STATE to −.05 to +.15** (latent readout; observed ≈ .85 × latent), and drop "near-pair r above every far-pair r" |

None of the six current bands STANDS as written for this harness.

Common caveat: every age-10 number above comes from one study. Its science is integrated science, and its student-level paths are within-class. Reading Arens & Preckel (2018) and Ehm et al. (2014), the elementary I/E studies, is the next step before any of these become counted tests. A suggested split row is a recommendation, not a registration. Moving a band is the registration's call, made before any output is read.
