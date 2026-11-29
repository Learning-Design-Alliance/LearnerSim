# RE2: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [0.03, 0.13]
- source.citation: Wu 2021; Valentine et al. 2004; Marsh 2024 (Lit K14 l.301)
- source.locator: Wu et al. 2021 abstract: ASC -> achievement beta = 0.08, p < 0.01. Valentine et al. 2004 abstract: 'an average standardized path or regression coefficient of .08 for self-beliefs as a predictor of later achievement, controlling for initial levels of achievement'. Valentine Table 4 values (self-concept .08/.07, k = 35; age < 11 .11/.09; latent .06) are secondary, from K14 2.2. Marsh et al. 2024 CLPM-M1: 'MSC->MACH = 0.128 (SE = 0.011)', p. 23 of 55. Two-wave Years 5-6 analogue derived here from Table 2: MACH2 ~ MACH1 + MSC1 gives MSC1 beta = .108.
- source.read_level: FULL
- estimand.population_age: pooled; Valentine age < 11 stratum .09–.11
- estimand.unit: standardised path or regression coefficient (beta)
- estimand.instrument: test / grades (catalogue code T/G + SR)
- estimand.reliability: Marsh 2024: self-concept alpha .88-.92 (Years 5-9); grades not reported. Valentine 2004: mean internal consistency of self-belief measures M = .82, SD = .12 (SECONDARY, K14 2.2). Wu 2021: not established.
- estimand.timing_lag: Marsh: one year between end-of-year waves. Valentine: delay 6-12 months subgroup .08/.08 (SECONDARY). Wu: not established.
- estimand.contrast: cross-lagged path: prior self-concept -> later achievement, same domain (Marsh, maths; Wu and Valentine pooled over domains)
- estimand.controls: Prior achievement. Marsh also adds gender and Year 4 grades as covariates, with lag1 paths equal over waves.
- estimand.estimator: Marsh: latent CLPM, Mplus MLR. Valentine: meta-analytic fixed/random-effects mean of standardised betas. Wu: meta-analytic pooled beta.
- estimand.observed_or_latent: Mixed. Marsh: latent self-concept, single-indicator grades. Valentine: manifest and latent-variable analyses reported separately; the latent ones are smaller (fixed .06 vs .09) (SECONDARY, K14 2.2). Wu: not established.
- age_status: PART
- age_note: pooled; Valentine age < 11 stratum .09–.11
- uncertainty.source_se: Marsh 2024 CLPM MSC->MACH SE = 0.011; Wu and Valentine not established from the abstracts
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: Prior self-concept positively predicts later same-domain achievement, controlling prior achievement (CLPM statistic).
- `size`: The self-concept-to-achievement cross-lagged coefficient lies between .03 and .13.
- `ordering`: The self-concept-to-achievement path is no larger than the achievement-to-self-concept path (RE2 <= RE1 + .03).

## Literature-note passages (filtered)

### a literature note (line 301)

| # | Statistic | Target | Source |
|---|---|---|---|
| RE2 | SC → achievement, CLPM: test₂ ~ test₁ + SC₁; and RE2 ≤ RE1 + .03 | .03 to .13 | Wu et al. 2021 (.08); Valentine et al. 2004 (.08; age < 11 .09–.11; matched .10–.11; latent .06); Marsh et al. 2024 (.128) (2.2, 2.4, 2.7) |

### a literature note (section 2.2)

Read: FULL for Tables 3 and 4 and pp. 122–125 (scanned copy, DukeSpace); abstract.

- Abstract: "an average standardized path or regression coefficient of .08 for self-beliefs as a predictor of later achievement, controlling for initial levels of achievement."
- Table 4 (fixed / random effects β): self-concept .08 / .07 (k = 35); subject-specific self-beliefs .06 / .05, academic .13 / .12, global .07 / .06; self-belief and achievement matched by domain .11 / .10 (k = 41), not matched .06 / .05 (k = 40); age < 11: .11 / .09 (k = 23); 11–15: .09 / .08 (k = 26); delay 6–12 months .08 / .08; standardized tests .10 / .08, grades .08 / .08.
- Table 3 and text: latent-variable analyses gave smaller coefficients than manifest ones (fixed .06 against .09; random .06 against .10; "not significant, however, in the random effects analysis"). Mean internal consistency of the self-belief measures "M = .82, SD = .12"; it did not moderate the effect size. More stable achievement measures (stability ≥ .62) gave smaller effects (.07 against .10).




## Primary papers to read (fetch these; the excerpt is not a substitute)

- Wu 2021
- Valentine et al. 2004
- Marsh 2024
- Wu et al. 2021
- Marsh et al. 2024
