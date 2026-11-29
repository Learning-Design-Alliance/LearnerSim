# SS2_momentary_lag1_r: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: SS2
- band: [0.0403, 0.0488]
- source.citation: [removed by the filter]
- source.locator: [removed by the filter]
- source.read_level: FULL
- estimand.population_age: XES3G5M learners in the 1-in-4 hash subsample (4,438 learners); ages not recorded
- estimand.unit: [removed by the filter]
- estimand.instrument: [removed by the filter]
- estimand.reliability: unspecified: a residual correlation has no reliability coefficient
- estimand.timing_lag: lag 1 (the next answer) within one session (gaps <= 30 min), restricted to a next answer in a different submission (different timestamp)
- estimand.contrast: consecutive within-session pairs vs the learner-shuffled null
- estimand.controls: [removed by the filter]
- estimand.estimator: pooled Pearson r over pairs; 95% percentile interval, 500 learner-cluster bootstrap resamples (shared.stats.bootstrap), printed
- estimand.observed_or_latent: observed residual (probability scale, standardised)
- age_status: unspecified
- age_note: XES3G5M is a primary-school mathematics platform (TAL Education); learner ages are not in the corpus; not in the age catalogue
- uncertainty.source_se: [removed by the filter]
- uncertainty.reference_reliability: unspecified: a residual correlation has no test-retest reference; the study's ceiling is its own model-world null (see estimand.estimator)

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: within one sitting, consecutive answers' standardised residuals correlate positively (a momentary state), beyond a within-learner shuffled null and beyond null worlds that have no state
- `size`: for consecutive answers submitted separately, the excess lag-1 residual correlation is about +0.045 (95% CI +0.040 to +0.049)

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Sep 2026
