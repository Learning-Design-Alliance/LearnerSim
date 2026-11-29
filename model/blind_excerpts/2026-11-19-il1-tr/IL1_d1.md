# IL1_d1: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: IL1
- band: [0.51, 1.91]
- source.citation: Taylor, K., & Rohrer, D. (2010). The effects of interleaved practice. Applied Cognitive Psychology, 24(6), 837-848. https://doi.org/10.1002/acp.1598 (the dir and size clauses); with Rohrer, D., Dedrick, R. F., & Stershic, S. (2015). Interleaved practice improves mathematics learning. Journal of Educational Psychology, 107(3), 900-908. https://doi.org/10.1037/edu0000001 (the dir and interaction clauses); and Brunmair, M., & Richter, T. (2019). Similarity matters: A meta-analysis of interleaved learning and its moderators. Psychological Bulletin, 145(11), 1029-1052. https://doi.org/10.1037/bul0000209 (the between-study spread in the band, tau^2 .23)
- source.locator: Taylor & Rohrer 2010: Method, Participants p. 840 (24 fourth graders, ages 10-11, M 10.5); Procedure pp. 840-842 (one practice session: a tutorial, 8 partial and 3 full problems of each of four kinds with feedback, spacing equated by filler tasks; tests one day later); Results, Tests p. 842: Test 1, interleaved 77% vs blocked 38%, t(22) = 2.96, p < .01, Cohen's d = 1.21. Brunmair & Richter 2019 p. 1041: mathematics tau^2 .23. Rohrer et al. 2015 Results p. 905 (the interaction clause)
- source.read_level: FULL
- estimand.population_age: Taylor & Rohrer 2010: 24 fourth-grade students (12 boys, 12 girls) aged 10 or 11 (M 10.5, SD 0.51), one elementary school in St. Petersburg, Florida (p. 840)
- estimand.unit: Test 1 proportion correct, interleaved minus blocked group, in SD units (Cohen's d)
- estimand.instrument: Test 1, one day after practice: four novel problems, one per kind, each needing the formula chosen and b substituted, no feedback, 2 minutes (p. 842)
- estimand.reliability: unspecified: not reported in Taylor & Rohrer 2010 (a four-problem test)
- estimand.timing_lag: 1 day after one practice session
- estimand.contrast: interleaved vs blocked practice, between groups (random assignment before the practice session, 12 a group)
- estimand.controls: the same tutorials, examples, practice and test problems in both groups; the spacing gap between problems of one kind equated by 30-s and 75-s filler tasks (pp. 841-842)
- estimand.estimator: [removed by the filter]
- estimand.observed_or_latent: observed
- age_status: OFF
- age_note: [removed by the filter]
- uncertainty.source_se: [removed by the filter]
- uncertainty.reference_reliability: unspecified: not reported (four-problem test)

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: interleaved practice beats blocked practice on a later test
- `size`: d in [0.51, 1.91] at 1 day
- `interaction`: the benefit grows with delay (30 days > 1 day)

## The pattern's source (citation only)

- L1 IL1 (Rohrer et al. 2015: .42, .79); Brunmair & Richter 2019 maths .34

## Literature-note passages (filtered)

### a literature note (row IL1)

| # | Pattern | Statistic and target | Source | Needs |
|---|---|---|---|---|
| IL1 | Interleaving lowers practice accuracy and raises delayed test accuracy in mathematics | [removed by the filter] | Rohrer et al. 2015; Rohrer et al. 2020; Taylor & Rohrer 2010 | M6, component-level M3 |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Taylor & Rohrer 2010
- Brunmair & Richter 2019
- Rohrer et al. 2015
- Rohrer et al. 2020
- doi:10.1002/acp.1598
- doi:10.1037/bul0000209
- doi:10.1037/edu0000001
