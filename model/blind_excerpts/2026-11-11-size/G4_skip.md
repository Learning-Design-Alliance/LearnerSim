# G4_skip: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: G4
- band: [-0.35, -0.1]
- source.citation: Schwinger, M., Wirthwein, L., Lemmer, G., & Steinmayr, R. (2014). Academic self-handicapping and achievement: A meta-analysis. Journal of Educational Psychology, 106(3), 744-761. https://doi.org/10.1037/a0035832
- source.locator: abstract: 36 field studies, 49 effect sizes, N = 25,550, random-effects r = -.23 (p < .001, range -.46 to .02)
- source.read_level: FULL
- estimand.population_age: pooled; school type (elementary, middle, high school, university) is a moderator (abstract); per-level values not read
- estimand.unit: Pearson r
- estimand.instrument: self-report self-handicapping scales (type of scale moderates); achievement measure unspecified: not in abstract
- estimand.reliability: Cronbach's alpha of the self-handicapping scale, used as a continuous moderator in a WLS meta-regression: unstandardized b = -0.67, z = -3.0, p < .01 (higher reliability, more negative r). The range or mean of the alphas is not printed in what was read (Table 1 lists N, school type, gender, questionnaire, achievement indicator only). In the multiple meta-regression with school type and questionnaire (k = 36), reliability did not retain significance; school type b = -0.09 and questionnaire b = -0.17 did. No reliability of the achievement measures is given. Coding reliability: kappa .68-1.00 (school type .68) [Method p. 5 ('Reliability of the Self-Handicapping Scale'); Results p. 9; multiple regression p. 10; Table 2]
- estimand.timing_lag: [removed by the filter]
- estimand.contrast: correlation across students
- estimand.controls: none
- estimand.estimator: random-effects mean r
- estimand.observed_or_latent: observed: r = -.23 is a random-effects (REML) mean of Fisher-z correlations converted back to r; it is NOT corrected for attenuation (no correction is described anywhere; reliability enters only as a moderator). Two outliers were winsorized to 2 SD. Overall: r = -.23, 95% CI [-.25, -.20], p < .001, range -.46 to .02, k = 49, N = 25,550; Q = 156.50, I2 = 70.32% [Effect Size Calculation p. 6-7; Results p. 8]
- age_status: PART
- age_note: pooled; the scales behind it are used at ages 9–16
- uncertainty.source_se: unspecified: abstract gives p < .001 and the range only
- uncertainty.reference_reliability: unspecified: not in the abstract (K54 gives alpha about .84 from other studies, not this meta-analysis)

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: self-handicapping correlates negatively with achievement
- `size`: r in [-0.35, -0.10]

## The pattern's source (citation only)

- Schwinger et al. 2014 (−.23); Fritz et al. 2023 (.19, −.17)

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Schwinger et al. 2014
- Fritz et al. 2023
- doi:10.1037/a0035832
