# SS1_session_carry_r: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: SS1
- band: [0.0279, 0.0452]
- source.citation: [removed by the filter]
- source.locator: [removed by the filter]
- source.read_level: FULL
- estimand.population_age: XES3G5M learners in the 1-in-4 hash subsample (4,438 learners); ages not recorded
- estimand.unit: [removed by the filter]
- estimand.instrument: [removed by the filter]
- estimand.reliability: [removed by the filter]
- estimand.timing_lag: consecutive qualifying sessions of one learner (session = answers with gaps <= 30 min; qualifying = >= 5 answers); the calendar gap between them is not printed for this statistic
- estimand.contrast: lag-1 session pairs vs the learner-shuffled null (a random other qualifying session of the same learner)
- estimand.controls: [removed by the filter]
- estimand.estimator: pooled Pearson r over session pairs (heavy learners weigh more); 95% percentile interval, 500 learner-cluster bootstrap resamples (shared.stats.bootstrap), printed
- estimand.observed_or_latent: observed residual (probability scale, standardised)
- age_status: unspecified
- age_note: XES3G5M is a primary-school mathematics platform (TAL Education); learner ages are not in the corpus; not in the age catalogue
- uncertainty.source_se: 95% learner-bootstrap interval [+0.02795, +0.04518] on +0.0370 (500 resamples), 91,925 session pairs. One corpus only: the replication corpus is reserved, so no between-corpus spread enters the band
- uncertainty.reference_reliability: unspecified: a residual correlation has no test-retest reference; the study's ceiling is its own model-world null (see estimand.estimator)

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: a learner's session-level surprise (the session's mean standardised residual) correlates positively with the same learner's next session's
- `size`: that session-to-session correlation is small, below .05 (about +0.037, 95% CI +0.028 to +0.045): state barely carries across sessions

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Sep 2026
