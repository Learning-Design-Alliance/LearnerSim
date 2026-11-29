# P13_summer_loss: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: P13
- band: [0.05, 0.35]
- source.citation: K15 §1.9 (PR "Correction to P13 after review K15", l.1714)
- source.locator: unspecified
- source.read_level: unspecified
- estimand.population_age: grades 3–5 maths, ages 9–10 (NWEA, Renaissance)
- estimand.unit: unspecified
- estimand.instrument: test (catalogue code T)
- estimand.reliability: unspecified
- estimand.timing_lag: unspecified
- estimand.contrast: unspecified
- estimand.controls: unspecified
- estimand.estimator: unspecified
- estimand.observed_or_latent: unspecified
- age_status: ON
- age_note: grades 3–5 maths, ages 9–10 (NWEA, Renaissance)
- uncertainty.source_se: unspecified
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

- Cooper et al. 1996
- Hippel & Hamrock 2019
- NWEA 2008
- Workman et al. 2023
- NWEA 2011
- Renaissance 2013
- NWEA 2017
- Hippel et al. 2018
- doi:10.15195/v6.a3
- doi:10.3102/00346543066003227
