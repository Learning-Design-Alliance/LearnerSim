# B1_test: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: B1
- band: [0.05, 0.3]
- source.citation: Korpershoek, H., Canrinus, E. T., Fokkens-Bruinsma, M., & de Boer, H. (2020). The relationships between school belonging and students' motivational, social-emotional, behavioural, and academic outcomes in secondary education: A meta-analytic review. Research Papers in Education, 35(6), 641-680. https://doi.org/10.1080/02671522.2019.1615116
- source.locator: Table 2 (repository copy p. 19): academic achievement r = .18 [.15, .21], 54 studies, Q 1628.0 (53); Table 3: school grades .18 [.16, .20] (67 tests), standardised test scores .12 [.06, .19] (19 tests), mastery approach goals .34 [.23, .44] (8 tests); Table 6: middle school .19 (n = 21), high school .17 (n = 32); trim-and-fill adjusted academic r = .215
- source.read_level: FULL
- estimand.population_age: secondary education, grades 6/7-12 (inclusion criterion 2)
- estimand.unit: Pearson r (Fisher z mean back-transformed)
- estimand.instrument: self-reported school belonging (mostly PSSM, Goodenow 1993; Table 1); achievement = school grades and standardised tests
- estimand.reliability: unspecified: not reported in source. No reliability coefficient is given for the belonging or achievement measures, and effect sizes are not corrected for it. The Limitations say 'results from highly unreliable instruments were excluded', but no reliability criterion or threshold is among the three stated selection criteria ((1) belonging related to outcomes; (2) regular secondary classrooms; (3) quantitative, at least 30 students). Table 1 lists each study's belonging instrument (many different scales; PSSM, Goodenow 1993, in about 20 of 82 studies) and outcome category, with no reliability.
- estimand.timing_lag: cross-sectional designs (Discussion)
- estimand.contrast: correlation across students
- estimand.controls: none
- estimand.estimator: inverse-variance weighted mean of Fisher z, back-transformed; random effects named for trim-and-fill only
- estimand.observed_or_latent: observed (no correction for unreliability)
- age_status: OFF
- age_note: secondary education
- uncertainty.source_se: 95% CI [.15, .21] (Table 2); tests [.06, .19] (Table 3); SE not printed
- uncertainty.reference_reliability: unspecified: not reported

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: belonging correlates positively with achievement
- `size`: r in [0.05, 0.30]

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- doi:10.1080/02671522.2019.1615116
