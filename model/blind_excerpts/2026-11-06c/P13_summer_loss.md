# P13_summer_loss: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: P13
- band: [0.05, 0.35]
- source.citation: Atteberry, A., & McEachin, A. (2021). School's out: The role of summers in understanding achievement disparities. American Educational Research Journal, 58(2), 239-282. Workman, J., von Hippel, P. T., & Merry, J. (2023). Findings on summer learning loss often fail to replicate, even in recent data. Sociological Science, 10, 251-285. Context: Cooper, H., Nye, B., Charlton, K., Lindsay, J., & Greathouse, S. (1996). The effects of summer vacation on achievement test scores. Review of Educational Research, 66(3), 227-268.
- source.locator: K15 1.9 table (grades 3-5 maths): Atteberry & McEachin (NWEA 2008-16) loss 28%, 30%, 34% of the school-year gain, about .32 / .27 / .23 SD (derived in K15); Workman et al. 2023 about .32 SD (NWEA) and .39 (Renaissance), extrapolated; Cooper 1996 about .10 (pooled, raw test dates).
- source.read_level: SECONDARY
- estimand.population_age: grades 3–5 maths, ages 9–10 (NWEA, Renaissance)
- estimand.unit: Atteberry & McEachin: NWEA MAP RIT points (a vertical, interval scale) and the share of the preceding school year's gain lost (grade 3: -4.6 RIT after a 16.5 gain, 28%; grade 4: -4.3 after 14.2, 30%; grade 5: -4.0 after 11.7, 34%). Workman et al.: SD of the first test given in each data set (Table 2, 'Total SDs lost during summer'). Cooper et al.: one tenth of an SD relative to spring scores, or about one month of grade-level equivalent. The band's SD-of-spring-score values (.23-.39) are K15's conversions, not printed by any source.
- estimand.instrument: test (catalogue code T)
- estimand.reliability: Atteberry & McEachin: not reported in source as a coefficient. The authors say raw SDs of summer gains 'almost certainly reflect a great deal of measurement error', and use empirical-Bayes shrinkage. Workman et al.: 'Theta scores were more than 90 percent reliable' (ECLS-K:2011 only). No reliability is given for the NWEA or Renaissance scores. Cooper et al.: not established (abstract only).
- estimand.timing_lag: A summer break, about 3 months (A&M: 'a 3-month period'). Workman et al.: an average summer vacation of 2.65 months. The pure-break estimates are projected or extrapolated to the last and first day of school. A&M say students take the fall test on average about 26 days after the first day of school and the spring test 39 days before the last day, and each score is projected linearly at the student's own school-year rate. Workman et al. extrapolate linearly in a growth model. Cooper et al. compare raw spring and fall test dates (abstract: 'relative to spring test scores').
- estimand.contrast: Within-student change from the end of one school year (spring, projected to the last day) to the start of the next (fall, projected to the first day): mean summer gain/loss. A&M also express it relative to the school-year gain. For grades 3-5 maths, A&M give grade-specific estimates after grades 3, 4 and 5. Workman et al. pool grades 2-5 (NWEA) or 1-5 (Renaissance) into one average summer rate.
- estimand.controls: A&M: none for the mean gains. A two-level random-effects model with grade-semester dummies. Students must have all 10 maths scores in grades 1-5. Workman et al. (average model): a random child intercept, school-clustered SEs and, in the vendor data, a dummy for each cohort. No covariates. Cooper et al.: not established (abstract only).
- estimand.estimator: A&M: the fixed effect (beta) of the summer dummy in a two-level growth model on projected RIT scores (Eq. 1). Student SDs (tau) are empirical-Bayes. Workman et al.: a linear growth model of the standardised score on months in each grade and summer. The summer loss is 2.65 x the average monthly summer rate. Cooper et al.: a meta-analytic mean over 13 studies (abstract).
- estimand.observed_or_latent: Means are of observed IRT scale scores (RIT or theta), projected. There is no correction of the mean for unreliability, and none is needed for a mean. A&M's student-level SDs are empirical-Bayes shrunk, which removes part of the error variance.
- age_status: ON
- age_note: grades 3–5 maths, ages 9–10 (NWEA, Renaissance)
- uncertainty.source_se: A&M Table 3 maths summer beta SE: 0.03 (grades 3 and 4), 0.04 (grade 5) RIT. Workman Table 2 maths total SDs lost SE: Renaissance 0.015, NWEA K-5 0.043, NWEA 2-5 0.014, ECLS-K:2011 0.011. Cooper: not established.
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: Grades 3-5 maths scores fall over the summer break (projected from the last to the first day of school).
- `size`: The summer loss lies between .05 and .35 SD of the pre-break score.

## The pattern's source (citation only)

- about 0.1 SD over 10–12 weeks (Cooper et al. 1996, https://doi.org/10.3102/00346543066003227); possibly smaller once test scales are handled (von Hippel & Hamrock 2019, https://doi.org/10.15195/v6.a3)

## Literature-note passages (filtered)

### a literature note (section 1.9)

**1.9 What the current estimates say for grades 3–5 maths**

| Source (data, years) | Grades | Loss, SD of spring score | Share of school-year gain | Estimator |
|---|---|---|---|---|
| Cooper et al. 1996 (13 studies, mostly 1970s–80s) | 1–8 pooled | ≈ .10 (all subjects) | ≈ 1 month of a 9–10-month year | raw spring–fall, mostly fixed forms |
| Atteberry & McEachin (NWEA 2008–16) | 3, 4, 5 | ≈ .32, .27, .23 (derived) | 28%, 30%, 34% | projected to first/last day |
| Workman et al. 2023 (NWEA 2011–13, 2–5) | 2–5 pooled | ≈ .32 (derived) | ≈ 2.6 of ≈ 9 months | extrapolated |
| Workman et al. 2023 (Renaissance 2013–14) | 1–5 pooled | ≈ .39 (derived) | ≈ 2.6 months | extrapolated |
| Workman et al. 2023, without extrapolation (derived) | as above | ≈ .06 (NWEA), ≈ .19 (Renaissance) |  | test date to test date |
| NWEA 2017–18, cross-cohort means (derived, 2.2) | 2→3, 3→4, 4→5 | ≈ .10, .08, .11 |  | test date to test date |
| von Hippel et al. 2018 (ECLS-K:2011) | after K; after 1 | gain ≈ .10; loss ≈ .06 (derived) | ≈ +5%; ≈ −5% (derived) | extrapolated |
| Workman et al. 2023 (ECLS-K:2011) | K–2 pooled | ≈ .01 (n.s.) | ≈ 3% | extrapolated |

- Mean change at age 9–10: no nationally representative data with fall tests exist for grades 3–5 since the 1970s (Workman et al.: only the Sustaining Effects Study "included any summers after second grade"). The vendor tests that do cover these grades give ≈ .23–.39 SD on the extrapolated (pure-break) estimator and ≈ .06–.19 test date to test date. The national test that shows no loss covers only ages 6–7.
- Spread: the true SD of individual summer change in maths is ≈ .26–.30 spring SD at grades 3–5 (NWEA) and ≈ .3 at age 7 (ECLS-K:2011); per month it is about twice the school-year SD in both. Students do diverge over a summer in this sense. Whether the SD of scores grows over a summer depends on the test (1.8): the spread of summer change is offset by its correlation with level.
- SES and prior achievement: background (SES, race, gender) explains ≈ 1–9% of the variance of summer change (1.3, 1.5, 1.6); school poverty adds at most a week of loss (1.6). Prior-year gain predicts more loss (1.6). The correlation with initial level has no stable sign (+.37 to −.03 in one cohort, 1.3).




## Primary papers to read (fetch these; the excerpt is not a substitute)

- NWEA 2008
- Workman et al. 2023
- Cooper 1996
- Cooper et al. 1996
- Hippel & Hamrock 2019
- NWEA 2011
- Renaissance 2013
- NWEA 2017
- Hippel et al. 2018
- doi:10.15195/v6.a3
- doi:10.3102/00346543066003227
