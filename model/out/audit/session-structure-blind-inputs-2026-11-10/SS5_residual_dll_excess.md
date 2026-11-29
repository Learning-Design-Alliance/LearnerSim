# SS5_residual_dll_excess: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: SS5
- band: [-0.002, 0.0032]
- source.citation: [removed by the filter]
- source.locator: [removed by the filter]
- source.read_level: FULL
- estimand.population_age: XES3G5M learners in the 1-in-4 hash subsample (fold 0: 270,300 held-out answers of 4,438 learners); ages not recorded
- estimand.unit: nats per answer: excess held-out log loss over its expectation under p, real minus model worlds
- estimand.instrument: [removed by the filter]
- estimand.reliability: unspecified: not a reliability-bearing statistic
- estimand.timing_lag: [removed by the filter]
- estimand.contrast: [removed by the filter]
- estimand.controls: model worlds share the fit, the iteration cap and the covariates; posterior-drawn effects (CHANGE 1)
- estimand.estimator: [removed by the filter]
- estimand.observed_or_latent: observed answers against a model probability
- age_status: unspecified
- age_note: XES3G5M is a primary-school mathematics platform (TAL Education); learner ages are not in the corpus; not in the age catalogue
- uncertainty.source_se: 95% learner-bootstrap interval [-0.00197, +0.00312] on +0.00066 nats per answer (500 resamples), 270,300 held-out answers. One corpus only
- uncertainty.reference_reliability: unspecified: a residual correlation has no test-retest reference; the study's ceiling is its own model-world null (see estimand.estimator)

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `no-effect`: given the fitted answer probabilities, held-out answers show no log-loss misfit beyond what answers drawn at random from those same fitted probabilities show (excess about +0.0007 nats per answer, 95% CI -0.0020 to +0.0031)

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Sep 2026
