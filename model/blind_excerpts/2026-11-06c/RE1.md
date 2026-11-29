# RE1: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [0.08, 0.2]
- source.citation: Wu et al. 2021 meta; Marsh et al. 2024 (Lit K14 l.300)
- source.locator: Wu et al. 2021 abstract: 'achievement significantly predicted ASC ([beta] = 0.16, p < 0.01) ... after controlling for the initial level of outcome variables'. Marsh et al. 2024: CLPM-M1, 'MACH->MSC = 0.102 (SE = 0.011)', section 'Traditional CLPMs (Research Hypothesis 1)', p. 23 of 55. RI-CLPM range 'MACH->MSC was 0.102 in CLPM-M1 but higher in the subsequent models (0.109-0.125)'. Two-wave Years 5-6 path derived here from Table 2 (p. 21 of 55): MSC2 ~ MSC1 + MACH1 gives MACH1 beta = .153 (MSC1 .585).
- source.read_level: FULL
- estimand.population_age: Marsh 2024: PALMA, N = 3370 Bavarian secondary students (50% girls), mean age 11.7 (SD 0.7) at Year 5, five annual waves, Years 5-9 (record's 'ages 11-12 to 15-16' agrees). Three school tracks. Wu 2021: 68 longitudinal studies, ages pooled (the abstract says age moderated the achievement -> ASC path).
- estimand.unit: standardised path or regression coefficient (beta)
- estimand.instrument: test / grades (catalogue code T/G + SR)
- estimand.reliability: Marsh 2024: math self-concept, six items, alpha Year 5 .88, Year 6 .89, Year 7 .89, Year 8 .91, Year 9 .92. Achievement (end-of-year school grade, single indicator) has no reliability reported. Wu 2021: not established (abstract).
- estimand.timing_lag: Marsh 2024: one year (lag1, adjacent annual waves). Questionnaires were given in the first two weeks of July, near the end of each school year, and grades are end-of-year final grades. Wu 2021: lag not established (abstract).
- estimand.contrast: cross-lagged path: prior math achievement (grades) -> later math self-concept, same domain
- estimand.controls: Prior self-concept (autoregression). In Marsh's models, also gender and Year 4 primary-school maths and German grades as covariates. The four lag1 paths are constrained equal across waves. Wu: 'after controlling for the initial level of outcome variables'.
- estimand.estimator: Marsh 2024: latent SEM cross-lagged panel model (CLPM-M1, no random intercepts or lag2), Mplus MLR. Wu 2021: meta-analytic pooled standardised beta over 240 effect sizes from 68 studies (method not established).
- estimand.observed_or_latent: Marsh 2024: latent. Self-concept is a multi-indicator factor. Achievement is a single-indicator latent factor, so it is not corrected for its own unreliability. Wu 2021: not established.
- age_status: PART
- age_note: pooled; Marsh 2024 ages 11–12 to 15–16
- uncertainty.source_se: Marsh 2024 CLPM MACH->MSC SE = 0.011; Wu 2021 not established (p < 0.01 only)
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: Prior achievement positively predicts later same-domain self-concept, controlling prior self-concept (CLPM).
- `size`: The achievement-to-self-concept cross-lagged coefficient lies between .08 and .20.

## Literature-note passages (filtered)

### a literature note (line 300)

| # | Statistic | Target | Source |
|---|---|---|---|
| RE1 | Achievement → SC, CLPM year 1 → 2, same domain: SC₂ ~ SC₁ + test₁ | .08 to .20 | Wu et al. 2021 (.16); Marsh et al. 2024 (CLPM .102, RI-CLPM .125; two-wave .15 derived) (2.4, 2.7) |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Wu et al. 2021
- Marsh et al. 2024
