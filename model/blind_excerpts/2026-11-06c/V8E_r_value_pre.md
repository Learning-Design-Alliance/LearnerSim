# V8E_r_value_pre: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: [removed by the filter]
- band: [0.12, 0.3]
- source.citation: Garon-Carrier et al. 2016, Child Development 87(1), 165-175, doi 10.1111/cdev.12458; Lepper, Corpus & Iyengar 2005, JEP 97(2), 184-196, doi 10.1037/0022-0663.97.2.184; TIMSS 2019 Grade 4
- source.locator: Garon-Carrier Grade 1/2/4 r (K25 1.2 and addendum); Lepper Table 2 (CAT5 math .28, n 136); TIMSS 2019 Methods ch. 16 App. 16A pp. 16.92-16.95 (liking with maths, median r .21)
- source.read_level: SECONDARY
- estimand.population_age: Grade 4, about age 10 (Garon-Carrier .22 [.17, .27]; TIMSS G4 median .21); Grade 2 .11 sets the floor; Lepper pools Grades 3-8
- estimand.unit: Pearson r
- estimand.instrument: value: self-report (ESMS 3 items; Lepper 17-item intrinsic, school-general; TIMSS Students Like Learning Mathematics 9 items); achievement: standardised test (NKT, CAT, CAT5; TIMSS plausible values)
- estimand.reliability: value alpha .75-.81 (ESMS, quoted), .90 (Lepper), median .92 (TIMSS); test alpha .76-.81 (CAT), TIMSS 2015 G4 booklet median .83
- estimand.timing_lag: concurrent (Lepper: test in the next academic period)
- estimand.contrast: between learners
- estimand.controls: none
- estimand.estimator: Pearson correlation (TIMSS: within country, plausible values)
- estimand.observed_or_latent: observed on both sides (TIMSS achievement near latent)
- age_status: ON
- age_note: ages about 6–14
- uncertainty.source_se: Garon-Carrier G4 .22 [.17, .27]; Lepper .28 [.12, .43] at n 136 (derived, value-family review)
- uncertainty.reference_reliability: value alpha .75-.92; test alpha .76-.83

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: Maths intrinsic value correlates positively with a concurrent maths test at about age 9-10.
- `size`: The correlation of value with a concurrent maths test is .12 to .30.

## Literature-note passages (filtered)

### a literature note (section 1.2)

**1.2 Garon-Carrier, G., Boivin, M., Guay, F., Kovas, Y., Dionne, G., Lemelin, J.-P., Séguin, J. R., Vitaro, F., & Tremblay, R. E. (2016). Intrinsic motivation and achievement in mathematics in elementary school: A longitudinal investigation of their association. *Child Development*, 87(1), 165–175. https://doi.org/10.1111/cdev.12458**
Read: FULL. N = 1,478 Québec children, Grades 1, 2 and 4 (ages 7–10); maths intrinsic motivation (enjoyment and interest, α .75–.81) against directly assessed achievement.
- Table 2 (p. 168), observed concurrent r: Grade 1 **.13**, Grade 2 **.11**, Grade 4 **.22**. Lagged r: achievement G1 → motivation G4 .15; motivation G1 → achievement G4 .11.
- Figure 2 (p. 171), latent CLPM with achievement adjusted for general cognitive ability: achievement → motivation **.09** (G1→2) and **.14** (G2→4); motivation → achievement **−.01** and **.02** (both ns). Stability: achievement .76, .74; motivation .31, .42. Latent concurrent residual correlations .20, .08, .18. Equal cross paths were rejected (Δχ²(2) = 10.17).




### a literature note (addendum )

# K25 addendum: Garon-Carrier 2016's ability adjustment

Garon-Carrier, G., Boivin, M., Guay, F., Kovas, Y., Dionne, G., Lemelin, J.-P., Séguin, J. R., Vitaro, F., & Tremblay, R. E. (2016). Intrinsic motivation and achievement in mathematics in elementary school: A longitudinal investigation of their association. *Child Development*, 87(1), 165–175. https://doi.org/10.1111/cdev.12458

Read: **FULL** (published PDF, selfdeterminationtheory.org; checked against the Goldsmiths accepted manuscript, research.gold.ac.uk/id/eprint/20661, whose wording on every point below is the same). Adds to K25 1.2.

## 1. Ability measure

One subtest at one age. The paper reports no reliability for it.

> "Nonverbal cognitive abilities were assessed during a laboratory visit when the participants were 6 years old using the Block Design subtest of the Wechsler Preschool and Primary Scale of Intelligence–Revised (WPPSI–R; Wechsler, 1989). The Block Design is highly correlated with the full WPPSI–R scale (r = .62). The scores were adjusted for age as instructed in the test manual." (p. 168)

Observed r with maths achievement: **.35** (G1), **.36** (G2), **.27** (G4) (p. 168). The paper does not report its r with motivation. The text calls it "nonverbal cognitive abilities" and "fluid cognitive skills" (p. 167); only the Figure 2 caption says "general cognitive abilities".

## 2. How the adjustment entered the CLPM

It was a covariate of **achievement only**, at **every wave** (G1, G2, G4), and never of motivation:



> "Achievement in mathematics was controlled for general cognitive abilities." (Figure 2 caption, p. 171)

Ability does not appear in Figures 1 or 2, and its coefficients are not reported. The text does not say whether latent achievement was regressed on Block Design or the indicators were residualised first. It also does not say whether ability → motivation was fixed at 0. So whether the .09 and .14 paths are net of an ability → motivation route cannot be told from the paper. *(My reading, not stated.)*

## 3. The achievement → motivation paths

- **Standardised.** Figure 2: "Standardized solution of the nonconstrained model; all significant paths unless indicated otherwise".
- **Latent.** Both constructs are latent. Motivation has 3 items per wave, with correlated uniquenesses for matching items. Achievement uses subscale indicators: NKT Levels 1–2 at G1; CAT +, −, × at G2; CAT +, −, ×, ÷ at G4.
- **Paths.** Achievement → motivation **.09** (G1→2) and **.14** (G2→4). Motivation → achievement **−.01 ns** and **.02 ns**. Stabilities: achievement .76, .74; motivation .31, .42. Latent concurrent/residual correlations **.20, .08, .18**.
- **Fit** (Table 3, p. 170). Retained nonconstrained model: χ²(133) = 371.76, CFI = .97, TLI = .96, RMSEA = .033 [.029, .037]. Cross-paths constrained equal: χ²(135) = 381.93, Δχ²(2) = 10.17, p = .00. Sex-invariant model: Δχ²(26) = 36.26, p = .08, CFI .97, TLI .96, RMSEA .034 [.030, .038] (p. 170).
- The text gives no SEs, CIs or alpha level for the paths. Equal stabilities for motivation (c = d): Δχ²(1) = 0.55, p = .46. Time-invariant motivation loadings: Δχ²(4) = 3.92, p = .42. For both, the authors write "results available from the authors".

## 4. Paths without the ability adjustment

**None reported.** "In all models" (§2) means no unadjusted CLPM was published. The only unadjusted figures are the observed zero-order correlations in Table 2 (p. 168), all p < .01:

|  | IM G1 | IM G2 | IM G4 | AM G1 | AM G2 |
|---|---|---|---|---|---|
| IM G2 | .30 |  |  |  |  |
| IM G4 | .18 | .39 |  |  |  |
| AM G1 | **.13** | .11 | .15 |  |  |
| AM G2 | .08 | **.11** | .15 | .53 |  |
| AM G4 | .11 | .10 | **.22** | .47 | .50 |

(IM = intrinsic motivation, AM = achievement; bold = concurrent.) An ability-free comparison has to be rebuilt from this matrix. It is not a published target.

## 5. Motivation measure

Three items from the Elementary School Motivation Scale (Guay et al., 2010): "I like mathematics"; "Mathematics interest me a lot"; "I do mathematics even when I am not obliged to do so". They use a 4-point scale, "1 (never enjoying) to 4 (always enjoying)" (pp. 167–168).

α is **not** reported by wave for this sample. The paper quotes the source study instead: "The internal consistency of the scale ranged from 0.75 to 0.81, from Grades 1 to 3 (Guay et al., 2010)" (p. 168). For comparison, achievement α in this sample: NKT .79 (G1); CAT .76 (G2) and .81 (G4).

The Figure 2 standardised loadings in the PDF text layer read .90/.87/.38 (G1), .89/.91/.46 (G2) and .89/.94/.50 (G4). These are probably the motivation items in the order above, so the "not obliged" item is weak. *(My reading of the figure's layout; the paper does not label them.)*

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Garon-Carrier et al. 2016
- Lepper, Corpus & Iyengar 2005
- TIMSS 2019
- Garon-Carrier 2016
- Wechsler, 1989
- Guay et al., 2010
- doi:10.1037/0022-0663.97.2.184
- doi:10.1111/cdev.12458
- doi:10.1111/cdev.12458**
