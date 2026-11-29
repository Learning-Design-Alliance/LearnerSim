# P10_spurt: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: P10
- band: [0.05, inf]
- source.citation: van der Maas, H. L. J., & Molenaar, P. C. M. (1992). Stagewise cognitive development: An application of catastrophe theory. Psychological Review, 99(3), 395-417. https://doi.org/10.1037/0033-295X.99.3.395
- source.locator: p. 400, Table 1 (Gilmore's catastrophe flags: 'Sudden jumps' related to 'Spurts in longitudinal data'); p. 401 (a sudden jump is distinct from a developmental acceleration); p. 404, Figure 9 (Bentler 1970 data, 560 children, conservation scores)
- source.read_level: FULL
- estimand.population_age: theory paper with no sample of its own; worked data example: 560 children aged 4-8 (Bentler 1970), cross-sectional
- estimand.unit: unspecified: not reported in source: a sudden jump is defined qualitatively as 'a large change in the value of the behavioral variable because of a small change in the value of a control variable'; detection uses a developmental test whose items form a Guttman-type scale (the 'yardstick') against age (the 'clock'); no size or unit of a spurt is given
- estimand.instrument: developmental tasks (conservation in the example)
- estimand.reliability: unspecified: not reported in source: no reliability coefficient; the paper says only that discriminating a discontinuity from an acceleration needs 'reliable frequently repeated measurements' (p. 405)
- estimand.timing_lag: unspecified: not reported in source: 'longitudinal design', with age as the clock; no measurement interval, window or lag given
- estimand.contrast: before versus after a stage transition (qualitative criterion)
- estimand.controls: unspecified: not reported in source as statistical controls; the paper's discriminating checks are (a) the co-occurrence of the other catastrophe flags, which 'will not occur in the case of an acceleration' (p. 401), and (b) optimal test conditions, under which spurts 'will only become manifest' (K. W. Fischer et al. 1984, p. 405)
- estimand.estimator: unspecified: not reported in source for spurt size; methods named: K. W. Fischer's scalogram method in longitudinal designs and Wilson's (1989) latent trait model for spurts (p. 405); Cobb's estimation methods are given for fitting the cusp model, not a spurt statistic (pp. 399-400)
- estimand.observed_or_latent: observed behaviour as evidence of a latent transition
- age_status: PART
- age_note: theory paper; data ages 4-8
- uncertainty.source_se: unspecified: the source gives no estimate
- uncertainty.reference_reliability: unspecified: not reported

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: a spurt in accuracy at a stage transition

## The pattern's source (citation only)

- van der Maas & Molenaar 1992

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Bentler 1970
- Maas & Molenaar 1992
- doi:10.1037/0033-295X.99.3.395
