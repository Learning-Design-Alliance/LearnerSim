# DV1_r_maths_verbal: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [0.15, 0.35]
- source.citation: Wan et al. 2021; Möller 2009, 2020 (Lit K14 l.305)
- source.locator: Wan et al. 2021 (preprint): Results, "Moderation Effects of Grade Level", pp. 26-27: binned correlations (Table S7, supplemental, not read) "decrease from r = .32, 95% CI [.26, .37] in Grades 1-4, to r = .18, 95% CI [.12, .23] in Grades 5-8, and r = -.01, 95% CI [-.07, .04] in Grades 9-12/13"; these bins pool ALL motivational constructs. Ability self-concept alone: Table 3 p. 69, r = .13 [.08, .18], k = 261; grade slope for ability self-concept b = -.06 [-.07, -.04], Table 5 p. 71. Moeller et al. 2009 (.27 "before Year 7") and 2020 (.23 elementary): not read.
- source.read_level: FULL
- estimand.population_age: Grades 1–4 .32, 5–8 .18; "before Year 7" .27
- estimand.unit: Pearson r between maths and language motivational beliefs, meta-analytic mean back-transformed from Fisher z.
- estimand.instrument: self-report (catalogue code SR)
- estimand.reliability: unspecified: Not reported in source as a pooled value; no correction for unreliability is described. Studies are coded by whether r was computed on latent or observed (mean/sum) scores (197 latent, 229 observed effect sizes, Table 3 p. 69).
- estimand.timing_lag: unspecified: Not reported in source as a lag: r is between the two domains' beliefs, coded cross-sectional (250 effect sizes) or longitudinal (176) by data type; the binned values are by grade level of measurement.
- estimand.contrast: Association across students between their maths and their language belief scores (no group contrast); age bins Grades 1-4 and 5-8.
- estimand.controls: None for the binned values (bivariate r). The grade slope is reported both with all moderators entered (b = -.06, Table 4) and without (b = -.05, Table 7).
- estimand.estimator: Correlated-effects robust variance estimation (RVE) meta-analysis and meta-regression (robumeta in R), Fisher z, working correlation rho = .80, 426 effect sizes in 142 independent samples; results back- transformed to r.
- estimand.observed_or_latent: Mixed: pooled over latent-score and observed-score correlations. Direction of the difference is stated inconsistently in the preprint: Table 4 (reference latent) gives observed b = -.07 [-.13, -.01], while the text on p. 29 says studies using latent scores had LOWER correlations.
- age_status: ON
- age_note: Grades 1–4 .32, 5–8 .18; "before Year 7" .27
- uncertainty.source_se: unspecified
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: Maths and verbal self-concepts correlate positively at ages 9.5-10.5.
- `size`: [clause text removed by the filter; grade the clause id from the source]

## Literature-note passages (filtered)

### a literature note (line 305)

| # | Statistic | Target | Source |
|---|---|---|---|
| DV1 | [removed by the filter] | [removed by the filter] | Wan et al. 2021 (Grades 1–4 .32, 5–8 .18); Möller et al. 2009 (.27 before Year 7) and 2020 (.23 elementary), both secondary (1.3, 4.3) |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Wan et al. 2021
- Möller 2009
- Moeller et al. 2009
- Möller et al. 2009
