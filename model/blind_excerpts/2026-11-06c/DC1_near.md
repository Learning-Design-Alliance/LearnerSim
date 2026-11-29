# DC1_near: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [-0.03, 0.1]
- source.citation: Marsh et al. 2015 (+ Möller 2020, Jansen 2015 direction) (K14 row, Lit K14 l.293)
- source.locator: Marsh et al. 2015 Study 1, section 6.2: mean of the 8 near paths -0.014 (SE .017) with no controls, -0.002 with the 4 covariates. Study 2, section 9.2.2: mean of the 12 near self-concept paths +0.048 (SE .017); +0.086 when restricted to the four most extreme scales (German, English, math, physics). Tables 2 and 4 are not in the manuscript.
- source.read_level: FULL
- estimand.population_age: ages 14–15 (Jansen: grade 9)
- estimand.unit: SEM path coefficient from a domain's achievement (grade) to a non-matching latent self-concept factor, averaged over the near (or far) paths with Mplus model constraints. Standardisation is not stated in the manuscript text.
- estimand.instrument: Achievement: grades on the midterm report card, coded so that high = better. Self-concept: 3 parallel-worded items per domain on a 4-point Likert scale in Study 1 (5 domains: German, English, second foreign language, math, biology). Study 2 used 2 self-concept items plus 1 cross-loading homework item per domain (6 domains: German, English, history, biology, math, physics).
- estimand.reliability: Study 1 self-concept: coefficient alpha .79 to .85 across the five domains. Study 2 self-concept reliability is not reported in the manuscript text (KR-20 .92 is given only for the cognitive-ability covariate). Grade reliability: not reported in source.
- estimand.timing_lag: Self-concept surveyed in class near the end of the school year; grades from the midterm report card, used as 'prior achievement'. The exact interval is not reported in source.
- estimand.contrast: Near path: achievement in one domain to self-concept in a different domain of the same category (verbal-verbal or math/science-math/science), holding all other domains' achievement in the same SEM
- estimand.controls: Two versions are reported. With no controls: all domains' achievement in one SEM. With controls: Study 1 adds home language, gender, age and year in school; Study 2 adds gender, age, year in school, track (2 dummies) and cognitive ability. The headline means quoted are the no-control ones.
- estimand.estimator: CFA and SEM in Mplus 7.11, robust ML (MLR), design-based correction for clustering of students in classes (51 classes in Study 1), FIML for missing data; near/far/matching means and differences tested with the 'model constraint' function. Not a multilevel (two-level) model.
- estimand.observed_or_latent: latent self-concept factors (with item method factors for parallel wording); achievement is manifest (single grade per domain)
- age_status: OFF
- age_note: ages 14–15 (Jansen: grade 9)
- uncertainty.source_se: unspecified
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: In a multi-domain regression, a near domain's achievement has a small non-negative effect (assimilation) on self-concept.
- `size`: The near cross path lies between -.03 and +.10 (not +.15 or above).
- `no-effect`: The near cross path is not significantly different from zero (S1, Moller 2020).

## Literature-note passages (filtered)

### a literature note (line 293)

| # | Statistic | Target | Source |
|---|---|---|---|
| DC1 | [removed by the filter] | −.03 to +.10 (about zero to small assimilation; not ≥ +.15) | Marsh et al. 2015 (−.014 S1, +.048 S2, +.086 maths/physics/German/English); Möller et al. 2020 (near-zero, no significant assimilation); Jansen et al. 2015 (small positive) (1.3–1.5) |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Marsh et al. 2015
- Möller 2020
- Jansen 2015
- Möller et al. 2020
- Jansen et al. 2015
