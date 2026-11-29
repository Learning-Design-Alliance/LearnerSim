# V8E_stab_value: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [0.43, 0.8]
- source.citation: K40 VS9, four sources: Paschke, P., Steinmayr, R., Mertens, A., Neubauer, A. B., & Spinath, B. (2025). Re-examination of the reciprocal relation between intrinsic motivation and competence beliefs in math using the random-intercept cross-lagged panel framework. Child Development, 96(6), 2201-2220. Lichtenfeld, S., Pekrun, R., Marsh, H. W., Nett, U. E., & Reiss, K. (2023). Achievement emotions and elementary school children's academic performance: Longitudinal models of developmental ordering. Journal of Educational Psychology, 115(4), 552-570. Arens, A. K., Schmidt, I., & Preckel, F. (2019). Longitudinal relations among self-concept, intrinsic value, and attainment value across secondary school years in three academic domains. Journal of Educational Psychology, 111(4), 663-684. Lazarides, R., Gaspard, H., & Dicke, A.-L. (2019). Dynamics of classroom motivation: Teacher enthusiasm and the development of math interest and teacher support. Learning and Instruction, 60, 126-137.
- source.locator: Paschke 2025 CLPM 1-year .51, .75 (Grades 2->3, 3->4); Lichtenfeld 2023 Table 4 enjoyment autoregression .59, .62; Arens 2019 Table 2 adjacent-year latent r .541 (Grade 5->6); Lazarides 2019 interest beta .48 (Grades 5->6).
- source.read_level: FULL
- estimand.population_age: band pooled over ages 8-12; Arens point at ages about 11-15 (end of Grades 5-9)
- estimand.unit: Pearson r (lag 1 year)
- estimand.instrument: self-report (catalogue code SR)
- estimand.reliability: Arens math intrinsic value alpha .877/.865/.853/.864/.846 (t1-t5); Lazarides maths interest alpha .66 (G5), .74 (G6); Paschke intrinsic motivation omega .99-1.00 (Dataset 1, as reported), .78-.90 (Dataset 2); Lichtenfeld 2023: not read in this pass
- estimand.timing_lag: 1 year, end-of-year waves
- estimand.contrast: within learners over time
- estimand.controls: Arens .541: none (Table 2 standardized factor correlation INT t1 x INT t2, Model 1; the CFA estimated under type = complex, with imputed data). Lazarides .48: student-level stability path (Table 3, Within, Interest G5 -> Level G6, beta .48, SE .06) in a multilevel latent change model with class-level change; manifest within r .40 (Table 2). Paschke .51 and .75: Table 5, Dataset 2 three-wave (W1-W4, W4-W7) intrinsic-value autoregressive coefficients of the CLPM AUTOREGRESSIVE model (the last column; the CLPM cross-lagged version gives .40 and .62). The autoregressive model has no cross-lagged paths, so nothing is partialled except the contemporaneous residual correlation and the gender covariate. Lichtenfeld: not read.
- estimand.estimator: [removed by the filter]
- estimand.observed_or_latent: latent (Arens)
- age_status: ON
- age_note: Germany G2–6, ages 8–12; Garon-Carrier's .31 at 7–8 excluded
- uncertainty.source_se: unspecified
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: Maths intrinsic value is positively stable from one school year to the next at ages 8-12.
- `size`: The 1-year stability of latent value is .43 to .80.

## Literature-note passages (filtered)

### a literature note (row VS9)

| Target | Statistic | Size (CI) | Population / setting | Source | Model form | Band (rule) | Status | Design-match notes |
|---|---|---|---|---|---|---|---|---|
| VS9 year-to-year stability of value, ages 8–12 | latent AR or r, 1 year | .51, .75; .59, .62; .54; .48 | Germany G2–6 | Paschke 2025; Lichtenfeld 2023; Arens 2019; Lazarides 2019 (K22) | [removed by the filter] | [removed by the filter] | [removed by the filter] | [removed by the filter] |

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Paschke 2025
- Lichtenfeld 2023
- Arens 2019
- Lazarides 2019
