# BF2_ratio: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [-0.7, -0.25]
- source.citation: Derived from two sources: Fang, J., Huang, X., Zhang, M., Huang, F., Li, Z., & Yuan, Q. (2018). The big-fish-little-pond effect on academic self-concept: A meta-analysis. Frontiers in Psychology, 9, 1569; and the matching achievement -> self-concept paths of the I/E meta-analyses: Moller, J., Pohlmann, B., Koller, O., & Marsh, H. W. (2009). A meta-analytic path analysis of the internal/external frame of reference model of academic achievement and academic self-concept. Review of Educational Research, 79(3), 1129-1167 (and Marsh et al. 2015, Moller et al. 2020, via K14 1.3-1.4). Marsh & Hau (2003, American Psychologist 58(5), 364-376) for BF1.
- source.locator: Fang 2018 Results, overall model (pooled beta -.28 [-.32, -.24]); I/E matching paths .5-.6 (K14 1.3-1.4, 3.2).
- source.read_level: FULL
- estimand.population_age: as BF1
- estimand.unit: dimensionless ratio, contextual coefficient over individual coefficient. No source prints it; it is derived across sources.
- estimand.instrument: numerator: as BF1 (instrument type not coded; mostly large-scale assessments). Denominator: I/E meta-analysis achievement measures (Moller 2009; instrument detail not read).
- estimand.reliability: unspecified: not reported in source (Fang 2018); Moller 2009 not read beyond abstract
- estimand.timing_lag: unspecified: not reported in source (as BF1)
- estimand.contrast: Numerator: class/school-average achievement holding individual achievement constant (Fang). Denominator: matching achievement -> self-concept paths from the I/E model, maths .61 and verbal .49 (Moller 2009 abstract, 69 data sets, N = 125,308), where the path holds the other domain's achievement constant, not the class average.
- estimand.controls: Numerator: individual achievement. Denominator: other-domain achievement (I/E model). Different control sets.
- estimand.estimator: ratio of two pooled estimates from different meta-analyses (Fang: random-effects on Fisher Z; Moller: meta-analytic path analysis). No source estimates the ratio or its SE within one model.
- estimand.observed_or_latent: unspecified: not reported in source (Fang); Moller 2009 not read beyond abstract
- age_status: PART
- age_note: as BF1
- uncertainty.source_se: unspecified
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: The contextual (class-mean) coefficient is opposite in sign to the individual coefficient in the same model.
- `size`: The ratio of contextual to individual coefficient lies between -.25 and -.70, not about -1.

## Literature-note passages (filtered)

### a literature note (section 1.3)

**1.3 Möller, J., Pohlmann, B., Köller, O., & Marsh, H. W. (2009). A meta-analytic path analysis of the internal/external frame of reference model of academic achievement and academic self-concept. *Review of Educational Research*, 79(3), 1129–1167. https://doi.org/10.3102/0034654309337522**
With: **Möller, J., Zitzmann, S., Helm, F., Machts, N., & Wolff, F. (2020). A meta-analysis of relations between achievement and self-concept. *Review of Educational Research*, 90(3), 376–419. https://doi.org/10.3102/0034654320919354**
Read: ABS (both). Möller 2024 (1.1, FULL) for the 2020 numbers. Wan et al.'s preprint (4.3) for the age breakdowns (secondary).

- 2020 maths and first language, as summarised by Möller (2024): "k = 118 independent datasets and N = 213,121 participants; the average correlation between achievements in math and L1 was highly positive (r = 0.56, 2009: r = 0.67). The average self-concept correlation was remarkably lower (r = 0.07, 2009: r = 0.10)". Paths: maths achievement → maths self-concept β = 0.57, verbal → verbal β = 0.46; maths → verbal self-concept β = −0.17, verbal → maths self-concept β = −0.20.
- 2020 across subject pairs (abstract, k = 505 data sets): cross paths "were strongest when the subjects were dissimilar with regard to the math-verbal continuum, reduced but still significantly negative when both subjects belonged to the verbal domain, and near-zero when both subjects belonged to the math/science domain." Möller (2024): "Between similar subjects, they found lower contrastive or nonsignificant dimensional comparison effects, but no significant assimilation effects"; "From achievement in one subject of the math/science domain to self-concept in another subject of that domain, the overall effects were not negative."
- Age: the 2020 abstract reports "stronger dimensional comparison effects ... for older rather than younger students". The self-concept correlation falls with age: in 2009, r ≈ .27 before Year 7, ≈ .01 in Years 7–9 and ≈ .09 after; in 2020, r ≈ .23 in elementary against ≈ .09 in secondary school (both secondary, from Wan et al.'s preprint).
- Grades against tests: the 2020 abstract reports stronger dimensional comparison effects "for grades than for standardized test scores". Möller (2024) says the opposite of the same paper: it "did not find significant differences in the dimensional comparison effect sizes between the k = 72 studies measuring achievement as teacher judgments and the k = 67 studies measuring achievement as test scores", while own paths were stronger and achievement correlations weaker with grades.




### a literature note (section 1.4)

**1.4 Marsh, H. W., Lüdtke, O., Nagengast, B., Trautwein, U., Abduljabbar, A. S., Abdelfattah, F., & Jansen, M. (2015). Dimensional comparison theory: Paradoxical relations between self-beliefs and achievements in multiple domains. *Learning and Instruction*, 35, 16–32. https://doi.org/10.1016/j.learninstruc.2014.08.005**
Read: FULL (accepted manuscript, ACU Research Bank: Studies 1 and 2, results and discussion of near and far paths).

- Study 1: 1,140 German students in 51 classes, Grades 7 (59%) and 10 (41%), ages 12–18 (M = 14.24); five subjects (German, English, second foreign language, biology, mathematics); self-concept α between .79 and .85; achievement = midterm grades; latent multilevel SEM.
  - Self-concept correlations "(rs varying from .021 to .344) were systematically smaller than correlations among the five corresponding achievement measures (rs varying from .423 to .566)". Maths with German .021, English .085, second foreign language .041; German with second foreign language .344; biology with German .258 and with maths .257.
  - Five-domain model: matching paths Mn = .700; "the mean of the 8 near coefficients is not significantly different from zero (Mn = −.014, SE = .017), whilst the mean of the 12 'far' coefficients is significantly negative (Mn = −.080, SE = .010)"; difference .066 (SE .017). Classic two-domain model: matching Mn = .656, far Mn = −.162.
  - "there were no instances of statistically significant assimilation effects".
- Study 2: 511 students (M age 14.7, Grades 8–9, three German school tracks), six subjects (maths, physics, biology, German, English, history), grades as achievement.
  - Self-concept correlations: maths–physics .451, German–English .319; "the four correlations relating math and physics self-concept to German and English self-concepts were all negative (rs varying from −.223 to −.096)". History correlated .250 with physics and .208 with German; biology .190–.264 with German, English and history, .160 with physics and .076 with maths.
  - Six-domain model: matching Mn = .587; "the mean of the 12 near coefficients is significantly positive ... (self-concept: Mn = .048, SE = .017 ...). In contrast, the mean of the 18 'far' coefficients is significantly negative ... (Mn = −.055, SE = .010)". Restricted to maths, physics, German and English: far −.116, near .086.
  - Classic two-domain model: matching Mn = .614, far Mn = −.143.
  - Homework self-efficacy shows the same near/far ordering but a much smaller gap between matching (.313) and far paths.




## Primary papers to read (fetch these; the excerpt is not a substitute)

- Marsh et al. 2015
- Moller et al. 2020
- Marsh & Hau (2003
- Fang 2018
- Möller 2024
- Möller (2024
- doi:10.1016/j.learninstruc.2014.08.005**
- doi:10.3102/0034654309337522**
- doi:10.3102/0034654320919354**
