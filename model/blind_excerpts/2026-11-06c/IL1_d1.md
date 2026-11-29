# IL1_d1: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: IL1
- band: [0.2, 0.7]
- source.citation: Rohrer, D., Dedrick, R. F., & Stershic, S. (2015). Interleaved practice improves mathematics learning. Journal of Educational Psychology, 107(3), 900-908. https://doi.org/10.1037/edu0000001; with Brunmair, M., & Richter, T. (2019). Similarity matters: A meta-analysis of interleaved learning and its moderators. Psychological Bulletin, 145(11), 1029-1052. https://doi.org/10.1037/bul0000209
- source.locator: Rohrer 2015: abstract (ds 0.42 and 0.79); CI [.07, .77] and design from K49 (the article's table/page not recorded there). Brunmair & Richter: mathematical tasks g .34 [.11, .57], k 45 (K49 §2.3; the manuscript's table not recorded)
- source.read_level: ABSTRACT
- estimand.population_age: Grade 7, one Florida middle school, nine classes, n 126 (Rohrer 2015); Brunmair & Richter pooled, mostly adult and perceptual materials
- estimand.unit: test score (proportion correct) difference, interleaved minus blocked, in SD units (Cohen's d)
- estimand.instrument: unannounced classroom test on graph and slope problems (Rohrer 2015)
- estimand.reliability: Cronbach's alpha .89 for the slope problems and .77 for the graph problems, reported separately. Two raters blind to condition independently scored each answer correct or not and resolved the few discrepancies (six in 756), 99.2% agreement (derived: 750/756).
- estimand.timing_lag: 1 day after a review session that followed about 3 months of practice (12 problems of each kind over 10 assignments)
- estimand.contrast: interleaved vs blocked; one kind interleaved and the other blocked, counterbalanced within student; delay (1 vs 30 days) randomised within class
- estimand.controls: a common review session equating the delay from the last practice problem to the test; spacing not equated (the authors say spacing is larger under interleaving)
- estimand.estimator: Cohen's d; which SD forms the denominator in a within-student contrast is not established
- estimand.observed_or_latent: observed
- age_status: OFF
- age_note: grade 7 (Rohrer); meta pooled. On-age study in repo: Taylor & Rohrer 2010, grade 4 / ages 10–11
- uncertainty.source_se: Rohrer 2015 1-day d .42, 95% CI [.07, .77] (K49); Brunmair & Richter maths g .34, 95% CI [.11, .57]
- uncertainty.reference_reliability: unspecified: not in the notes read

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: interleaved practice beats blocked practice on a later test
- `size`: d in [0.2, 0.7] at 1 day
- `interaction`: the benefit grows with delay (30 days > 1 day)

## The pattern's source (citation only)

- L1 IL1 (Rohrer et al. 2015: .42, .79); Brunmair & Richter 2019 maths .34

## Literature-note passages (filtered)

### a literature note (section 2.3)

**2.3 Brunmair, M., & Richter, T. (2019). Similarity matters: A meta-analysis of interleaved learning and its moderators. *Psychological Bulletin*, 145(11), 1029–1052. https://doi.org/10.1037/bul0000209** (DOI from the manuscript's header; volume and pages not checked)





### a literature note (row IL1)

| # | Pattern | Statistic and target | Source | Needs |
|---|---|---|---|---|
| IL1 | Interleaving lowers practice accuracy and raises delayed test accuracy in mathematics | [removed by the filter] | Rohrer et al. 2015; Rohrer et al. 2020; Taylor & Rohrer 2010 | M6, component-level M3 |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Rohrer 2015
- Rohrer et al. 2015
- Brunmair & Richter 2019
- Rohrer et al. 2020
- Taylor & Rohrer 2010
- doi:10.1037/bul0000209
- doi:10.1037/bul0000209**
- doi:10.1037/edu0000001
