# V8E_r_value_beta: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [0.59, 0.85]
- source.citation: K39 EY1: Paschke 2025; Arens 2019
- source.locator: Paschke et al. 2025 (Child Development 96(6), 2201-2220), Table 4: same-wave competence belief x intrinsic motivation r; CLPM .47-.80 across waves and models, RI-CLPM within-person .33-.77; Dataset 1 (Grades 2-3) CLPM .56-.80, Dataset 2 seven-wave CLPM .53-.72. Arens, Schmidt & Preckel 2019 (J Educ Psychol 111(4), 663-684), Table 2, math self-concept x math intrinsic value latent factor r at the same wave: Grade 5 .644, 6 .669, 7 .624, 8 .642, 9 .716.
- source.read_level: FULL
- estimand.population_age: Germany, ages 8.0 and 8.8; Grade 5
- estimand.unit: Pearson r between latent factors (standardized factor correlations)
- estimand.instrument: self-report (catalogue code SR (latent))
- estimand.reliability: Arens math self-concept alpha .921-.959, math intrinsic value alpha .846-.877 (Grades 5-9). Paschke Dataset 1 omega .99-1.00 (intrinsic) and .99 (competence) as reported, Dataset 2 omega .78-.90 and .80-.90. Correlations are latent (disattenuated).
- estimand.timing_lag: Concurrent (same wave). Arens: end of each school year (May-July), Grades 5-9, from 2008. Paschke: Dataset 1 four waves 3-4 months apart (June 2002-May 2003); Dataset 2 seven waves ~4 months apart (July 2009-July 2011).
- estimand.contrast: Between persons (Arens factor correlations; Paschke CLPM); within-person occasion deviations in Paschke RI-CLPM
- estimand.controls: None for Arens Table 2 (CFA factor correlations, Model 1). Paschke: gender as time-varying covariate; CLPM/RI-CLPM concurrent correlations are residual correlations after the lagged paths at waves 2+
- estimand.estimator: Arens: CFA in Mplus 8.0, MLR, type = complex (97 schools as clusters), with MULTIPLE IMPUTATION for missing data (twenty imputed data sets combined by Little and Rubin formulas), not FIML. Paschke: multi-indicator CLPM and RI-CLPM in Mplus 8.501, MLR, FIML; Dataset 1 with type = complex (classes), Dataset 2 without (clustering caused nonconvergence).
- estimand.observed_or_latent: latent
- age_status: ON
- age_note: Germany, ages 8.0 and 8.8; Grade 5
- uncertainty.source_se: unspecified
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: Latent maths self-concept and maths intrinsic value correlate positively at ages 8-11.
- `size`: The latent self-concept - intrinsic value correlation is .59 to .85.

## Literature-note passages (filtered)

### a literature note (row EY1)

| Target | Statistic | Size (CI) | Population / setting | Source | Model form | Band (rule) | Status | Design-match notes |
|---|---|---|---|---|---|---|---|---|
| EY1 latent EV coupling at 8–11 | latent r(competence beliefs, intrinsic value) | .74 (.66–.82), .80 (.74–.86); .72 (.62–.82); .644 | Germany ages 8.8, 8.0; Grade 5 | Paschke 2025 (FULL); Arens 2019 (FULL) | [removed by the filter] | [removed by the filter] | [removed by the filter] | [removed by the filter] |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Paschke 2025
- Arens 2019
- Paschke et al. 2025
- Arens, Schmidt & Preckel 2019
