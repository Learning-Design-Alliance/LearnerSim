# BF1_context: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [-0.35, -0.1]
- source.citation: Fang et al. 2018; Marsh & Hau 2003 (Lit K14 l.298)
- source.locator: Fang et al. 2018, Results: overall random-effects beta = -0.28, 95% CI [-0.32, -0.24], Z = -13.84, k = 56 effect sizes from 33 studies, N = 1,276,838, Q(55) = 25,478.88, I2 = 99.78%. Moderator 'age' (Q(3) = 7.86, p < .05): primary -0.21 (k 9), middle -0.28 (k 20), high -0.32 (k 25), college -0.23 (k 2). Marsh & Hau 2003 abstract: school-average achievement effect negative in all 26 countries, M beta = -.20, SD = .08.
- source.read_level: FULL
- estimand.population_age: pooled; Marsh & Hau age 15; "at primary age about 0.2"
- estimand.unit: Multilevel regression coefficient (beta) of class- or school-average achievement on academic self-concept, analysed as Fisher Z and back-transformed. Whether coefficients were standardised in each primary study is not reported in source.
- estimand.instrument: Achievement instrument type not coded (Fang says tool type 'can't be categorized'). 39 of 56 ESs from large-scale assessments (7 PISA, 6 TIMSS, 26 other e.g. TOSCA), 17 from independent data collection. ASC domain coded general (14), STEM (30), verbal (12). Marsh & Hau 2003: the same self-concept instrument and achievement tests across countries.
- estimand.reliability: unspecified: not reported in source (no reliability coded for achievement or self-concept measures)
- estimand.timing_lag: unspecified: not reported in source as a moderator. For repeated measurements the last measurement was chosen (Fang 2018, Outcome Variable). Marsh & Hau 2003 abstract: nationally representative samples of about 4,000 15-year-olds per country, who 'completed the same self-concept instrument and achievement tests'; lag not stated.
- estimand.contrast: class- or school-average achievement, holding individual achievement constant (the 'classic model', inclusion criterion 2). The comparison target (class or school) is coded.
- estimand.controls: individual achievement (by inclusion criterion). Further covariates in the primary studies are not coded or listed.
- estimand.estimator: Random-effects meta-analysis in Comprehensive Meta-Analysis v3 on Fisher Z; mixed-effects models for moderators; dependence among effect sizes from one study or team not modelled (the authors suggest a multilevel approach as future work)
- estimand.observed_or_latent: unspecified: not reported in source (coefficients described only as multilevel regression coefficients; no latent-versus-manifest moderator)
- age_status: PART
- age_note: pooled; Marsh & Hau age 15; "at primary age about 0.2"
- uncertainty.source_se: unspecified
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: Given own achievement, a higher class-mean achievement lowers domain self-concept (BFLPE coefficient negative).
- `size`: The BFLPE coefficient lies between -.10 and -.35 (primary about -.21, pooled -.28).

## Literature-note passages (filtered)

### a literature note (line 298)

| # | Statistic | Target | Source |
|---|---|---|---|
| BF1 | [removed by the filter] | −.10 to −.35 (primary ≈ −.21; pooled −.28 [−.32, −.24]) | Fang et al. 2018; Marsh & Hau 2003 (−.20, SD .08, age 15) (3.1–3.2) |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Fang et al. 2018
- Marsh & Hau 2003
