# AT3_beta: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: AT3
- band: [0.05, 0.3]
- source.citation: Burnette, J. L., O'Boyle, E. H., VanEpps, E. M., Pollack, J. M., & Finkel, E. J. (2013). Mind-sets matter: A meta-analytic review of implicit theories and self-regulation. Psychological Bulletin, 139(3), 655-701. https://doi.org/10.1037/a0029531
- source.locator: Table 2 (in-press copy p. 97), row 'Expectations': k = 43, n = 13,709, r = .157, 95% CI [.126, .188], rc = .196, I2 65.4%
- source.read_level: FULL
- estimand.population_age: pooled, age range 5-42 (abstract)
- estimand.unit: Pearson r (incremental theory with expectations)
- estimand.instrument: implicit-theory self-report; expectations = expected future success, e.g. 'I expect myself to do well in the golf putting test today' (Table 1)
- estimand.reliability: mean Cronbach alpha .80 (predictor), .79 (outcomes) (p. 35)
- estimand.timing_lag: unspecified: not reported in source. The meta-analysis codes no time lag between the implicit-theory measure and the expectations measure. The only design coding is 'method of assessment: 0 = naturally occurring, 1 = experimental induced'. 73% of studies assessed implicit theories as an individual difference. Appendix A gives no timing column (Author, Year, Published, Sample, N, Nationality, Independent variable, Dependent variable, r).
- estimand.contrast: correlation across persons
- estimand.controls: none
- estimand.estimator: random-effects mean r; Hunter & Schmidt rc
- estimand.observed_or_latent: both: r observed .157, rc .196
- age_status: PART
- age_note: pooled
- uncertainty.source_se: 95% CI [.126, .188] (Table 2); SE not printed
- uncertainty.reference_reliability: mean alpha .80 / .79

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: incremental theory correlates positively with expectations
- `size`: r in [0.05, 0.30]

## The pattern's source (citation only)

- K4 A4 (Burnette et al. 2013: helpless −.24, expectancy +.16)

## Literature-note passages (filtered)

### a literature note (row A4)

| # | Statistic | Target | Source |
|---|---|---|---|
| A4 | Mindset prior with downstream states (larger after failure than success) | helpless strategies r ≈ −.24, mastery strategies ≈ +.23, negative emotion ≈ −.23, expectancy ≈ +.16, learning goals ≈ +.19, performance goals ≈ −.15 | Burnette et al. 2013 (4.5) |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Burnette et al. 2013
- doi:10.1037/a0029531
