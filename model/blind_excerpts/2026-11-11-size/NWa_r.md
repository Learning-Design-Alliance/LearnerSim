# NWa_r: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: NW-a
- band: [0.15, 0.35]
- source.citation: Kim, K. H. (2005). Can only intelligent people be creative? A meta-analysis. Journal of Secondary Gifted Education, 16(2-3), 57-66. https://doi.org/10.4219/jsge-2005-473; Gerwig, A., Miroshnik, K., Forthmann, B., Benedek, M., Karwowski, M., & Holling, H. (2021). The relationship between intelligence and divergent thinking: A meta-analytic update. Journal of Intelligence, 9(2), 23. https://doi.org/10.3390/jintelligence9020023
- source.locator: Kim: abstract (r = .174, 95% CI .165-.183). Gerwig: abstract; section 4.1 (r = .25 [.21, .30]); Eq. 3 (attenuation correction); Table 5 (fluency .20, originality .31, composite .37); section 4.3.11 and Figure 3 (age)
- source.read_level: ABSTRACT
- estimand.population_age: Kim: 21 studies, 45,880 participants, ages not given in the abstract. Gerwig: 112 studies, N 34,610, ages 4.0-72.9 (M 20.4, SD 12.2); 40.5% school students
- estimand.unit: correlation across people (r)
- estimand.instrument: intelligence test score (g, gf or gc) against a divergent-thinking test score (fluency, originality or composite)
- estimand.reliability: Gerwig: per-study DT and intelligence reliabilities, missing values imputed as .78 (DT) and .79 (intelligence). Kim: unspecified
- estimand.timing_lag: concurrent (same-session or same-study testing)
- estimand.contrast: none (correlation)
- estimand.controls: none
- estimand.estimator: Kim: mean of 447 r, uncorrected. Gerwig: three-level meta-analysis (metafor, REML) of 849 r, each divided by sqrt(product of reliabilities)
- estimand.observed_or_latent: Kim observed; Gerwig disattenuated (latent-like)
- age_status: PART
- age_note: pooled
- uncertainty.source_se: Kim 95% CI .165-.183; Gerwig 95% CI .21-.30 (overall), fluency .15-.25
- uncertainty.reference_reliability: Gerwig imputes .78 for DT and .79 for intelligence where unreported; Kim unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: intelligence correlates positively with divergent thinking
- `size`: r in [0.15, 0.35]

## The pattern's source (citation only)

- K2-a (Kim 2005 .17; Gerwig et al. 2021 .25)

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Kim 2005
- Gerwig et al. 2021
- doi:10.3390/jintelligence9020023
- doi:10.4219/jsge-2005-473
