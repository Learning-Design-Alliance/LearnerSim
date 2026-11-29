# SS3_item_stability_r: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: SS3
- band: [0.0104, 0.045]
- source.citation: [removed by the filter]
- source.locator: [removed by the filter]
- source.read_level: FULL
- estimand.population_age: XES3G5M learners in the 1-in-4 hash subsample (4,438 learners); ages not recorded
- estimand.unit: [removed by the filter]
- estimand.instrument: [removed by the filter]
- estimand.reliability: unspecified: a residual correlation has no reliability coefficient
- estimand.timing_lag: the next answer by the same learner is the same item, in a later session, within 7 days (median gap 6.4 h)
- estimand.contrast: same-item across-session pairs vs the learner-shuffled null
- estimand.controls: [removed by the filter]
- estimand.estimator: pooled Pearson r over pairs; 95% percentile interval, 500 learner-cluster bootstrap resamples (shared.stats.bootstrap), printed
- estimand.observed_or_latent: observed residual (probability scale, standardised)
- age_status: unspecified
- age_note: XES3G5M is a primary-school mathematics platform (TAL Education); learner ages are not in the corpus; not in the age catalogue
- uncertainty.source_se: 95% learner-bootstrap interval [+0.01040, +0.04493] on +0.0281 (500 resamples), 24,528 pairs. One corpus only
- uncertainty.reference_reliability: unspecified: a residual correlation has no test-retest reference; the study's ceiling is its own model-world null (see estimand.estimator)

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: when a learner meets the same item again in a later session (within 7 days), the residuals of the two answers correlate positively (a stable learner x item effect that item and learner x skill effects miss)
- `size`: that same-item correlation is about +0.028 (95% CI +0.010 to +0.045)

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Sep 2026
