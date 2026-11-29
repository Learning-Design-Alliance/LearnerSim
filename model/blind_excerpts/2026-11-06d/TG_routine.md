# TG_routine: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: TG
- band: [-0.08, 0.08]
- source.citation: Schwartz, D. L., Chase, C. C., Oppezzo, M. A., & Chin, D. B. (2011). Practicing versus inventing with contrasting cases: The effects of telling first on learning and transfer. Journal of Educational Psychology, 103(4), 759-775. https://doi.org/10.1037/a0025140
- source.locator: Table 1 (manuscript p. 53) Word Problems: Exp. 1 ICC 70.1% (SD 23.1) vs T&P 75.2% (20.3), F(1,124) = 1.7, p = .20 (p. 19); Exp. 2 ICC 64.8% (19.6) vs T&P 66.4% (19.5), ANCOVA F(1,111) = 0.21, MSE = 0.03, p = .65, d = .04 (p. 24)
- source.read_level: FULL
- estimand.population_age: adolescents, Grade 8 (ERIC); Exp. 1 N 128, Exp. 2 N 120
- estimand.unit: percent correct on word problems
- estimand.instrument: word-problem test of 3 density and 3 speed problems (e.g. marshmallows packed into soda cans), scored percent correct
- estimand.reliability: [removed by the filter]
- estimand.timing_lag: [removed by the filter]
- estimand.contrast: invent-with-contrasting-cases then told vs tell-and-practice
- estimand.controls: [removed by the filter]
- estimand.estimator: Exp. 1 F test (model not stated); Exp. 2 ANCOVA on cumulative science grade, d = .04; the record's "test statistic not quoted" is now supplied
- estimand.observed_or_latent: observed
- age_status: OFF
- age_note: grade 8
- uncertainty.source_se: no SE printed; SDs 23.1 / 20.3 (Exp. 1), 19.6 / 19.5 (Exp. 2); Exp. 2 MSE 0.03
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `no-effect`: invent-first vs tell-first makes no difference on routine problems (|diff| <= .08)

## The pattern's source (citation only)

- diff\

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- doi:10.1037/a0025140
