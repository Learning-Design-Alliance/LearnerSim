# B1_test band re-derivation from the test row, 7 Nov 2026

Blind re-derivation by a sub-agent (claude/unspecified, an earlier session) with no part in the model's
B1 or belonging work. **No model value for B1_test or belonging was read.** Read: PLAYBOOK.md section 4, BRIEF-TEMPLATE.md,
the source-side fields of the B1_test record in targets.yaml (clauses and blind grader bases, source, estimand,
harness mapping, uncertainty source fields; not decision, status, discriminating, staged or mc_se), the belonging code in
world.py (lines 559-560, 1006-1007, 1312-1315, 2280-2295: how belonging is initialised and updated, no outputs), and the
source paper in full. Prior committed first: `out/ledger/prior-b1-band-1107.json` (in an earlier commit, before the paper was
fetched).

**Verdict: BAND <.05, .25> FROM THE TEST ROW** (harness scale: latent belonging, observed harness test; on the source's
observed scale the same band is [.055, .195]).

## Source

Korpershoek, H., Canrinus, E. T., Fokkens-Bruinsma, M., & de Boer, H. (2020). *Research Papers in Education, 35*(6),
641-680. doi:10.1080/02671522.2019.1615116. Read FULL from the author-paginated online-first copy (NVA, CC BY-NC-ND 4.0);
version-of-record page = printed copy page + 640 (checked: Table 1 at copy pp.12-18 = VoR pp.652-658, Limitations at
copy p.27 = VoR p.667, both as in the mapping record). Locators below give the copy page, then the VoR page.

What the source prints for the row:

| Row | k | r | 95% CI | Locator |
|---|---|---|---|---|
| Standardised test scores | 19 tests | .12 | [.06, .19] | Table 3, p.19 / 659 |
| School grades | 67 tests | .18 | [.16, .20] | Table 3, p.19 / 659 |
| Academic achievement (pooled) | 54 studies | .18 | [.15, .21], Q 1628.0 (53) | Table 2, p.19 / 659 |

No Q, I² or tau is printed for the test row (Table 3 has no heterogeneity column), and Table 1 lists only each study's
outcome *category*, not its r or whether it used a test, so **a random-effects re-pool of the test row is not possible
from the paper**.

## Finding 1: the intervals are random-effects width, not fixed-effect (contradicts the CONTEXT and grader B)

The CONTEXT and blind grader B say the source pools with fixed-effect weights, so its intervals are too narrow.
The paper's own numbers contradict that:

- The pooled academic row's CI [.15, .21] is ±.03 in r over 54 studies of a corpus of 208,796 students (p.18 / 658).
  A fixed-effect SE on Fisher z with even 50,000 students is about .0045 (CI ±.009); the printed SE is about .016.
- Table 5 (p.22 / 662) prints TIMSS belonging-achievement r = .07 over 4 tests as **not significant**; one TIMSS study
  alone has n = 6,928 (Table 1, study 80), whose fixed-effect SE is .012 (z ≈ 5.8). Only a between-test variance term
  makes that non-significant. Same for PISA (.29, 3 tests, n.s.).
- The analyses paragraph (p.18 / 658) says the authors "were unable to correct for the changing within-group variances
  (T-squared) per analysis": T² is the random-effects between-study variance in Comprehensive Meta-Analysis.
  "Inverse of the variance as a weight" (p.11 / 651) is also how CMA describes random-effects weights 1/(v + T²).

So the printed CI is a random-effects confidence interval **for the mean** of the population of studies. It does not need
widening as an interval for the mean. Heterogeneity widens it only when the band is read as the range for **one**
population (a prediction interval), below. (I² ≈ 97% from Table 2's Q = 1628, df 53: (1628 - 53)/1628 = .967.)

## Finding 2: heterogeneity, quantified from the printed interval

Method: the test row's random-effects SE on Fisher z is recovered from the printed bounds, SE = (z(.19) - z(.06))/3.92
= .0337, range [.031, .036] over the rounding of the printed bounds ([.055, .065), [.185, .195)). With k tests,
Var(mean) ≈ (tau² + mean within-test variance)/k, so tau² ≈ k·SE² - v̄. With k = 19 and v̄ between .001 and .003
(n of a few hundred to a few thousand), **tau ≈ .12-.16** on z; if the 19 tests come from as few as 12 studies,
tau ≈ .09-.12. (The pooled academic row gives tau ≈ .11 the same way.) This is an approximation: unequal weights and
the authors' variance adjustments for multiple measures per study make it rough, and the source prints no tau.

95% prediction interval for one new population (Higgins, Thompson & Spiegelhalter 2009: mean ± t(k-2)·sqrt(tau² + SE²),
t(17) = 2.11):

| tau (z) | 95% PI, r | 80% PI, r |
|---|---|---|
| .10 | [-.10, .33] | [-.02, .26] |
| .14 | [-.18, .40] | [-.07, .30] |
| .16 (SE at its upper rounding) | [-.22, .44] | |

Every prediction interval includes zero. A band built from it admits the null (band adequacy `admits-null`) and could
only be a fit band, never an acceptance test.

## Finding 3: reliability

The source's r is observed on both sides and uncorrected (p.27 / 667; no reliability criterion among the inclusion
criteria, pp.8-9 / 648-649). The harness reads **latent** belonging (reliability 1) against an **observed** 40-item maths
test. To put the source on the harness's scale, disattenuate for the source's belonging and test reliability and
re-attenuate for the harness test:

r_harness = r_source · sqrt(rel_T,harness) / sqrt(rel_B,source · rel_T,source)

The source prints none of these reliabilities, so ranges are assumed (stated, not sourced): source belonging scales
(mostly PSSM, ESB) .75-.90; source standardised tests .80-.95; harness test .83-.95 (measured range for the
model's test, P8). The factor is .985 (least favourable) to 1.258 (most), central 1.09.

If the comparer instead attenuates the model's value to the source's observed scale, use the observed-scale band below
and convert the model value with the inverse factor; do not mix scales.

## Finding 4: temporal scope (check)

The source is cross-sectional (Discussion; the record's timing_lag). In the harness, belonging's appraisal has a trait
part drawn independent of attainment (world.py 1006, APP_SD .8) and a weekly state part relaxing toward
BS_REC · class standing (+ teacher and peer terms) with RHO_APP = .15 a week (half-life about 4.3 weeks; world.py
559-560, 2290-2291). So by the end of year 2 the concurrent belonging-standing association is at its equilibrium:
unlike AT4_r, this is not a cumulative build-up the run is too short for. What the harness cannot carry is any
slow component (a trait-level belonging that co-developed with attainment over years of schooling), which the
cross-sectional source would include. Direction: the harness may sit somewhat **below** the source-equivalent value;
not quantifiable from the source. Declared, not blocking.

## Remaining declared mismatches (not quantifiable from this source; directions only)

- **Domain:** harness reads maths belonging against a maths test; the source reads school belonging against mixed-subject
  standardised tests. Domain-matched measures usually correlate more strongly, so the harness's estimand plausibly sits
  **above** the source's. Not quantified here. (In the source, the TIMSS row, which is maths and science, is .07, n.s.,
  4 tests, Table 5: no support from within the source for a higher domain-matched value.)
- **Age:** source grades 6/7-12; harness learners 8-11 (age_status OFF). Grade level does not moderate academic
  achievement within secondary (Table 4 Q-between 0.42 (2), p.22 / 662; Table 6 middle school .19, high school .17,
  p.24 / 664), which supports transfer across secondary grades only, not to primary ages.
- **Region:** 42 of the academic-achievement tests are USA/Canada (Table 6); Europe .06 (n.s., 4).

## The band

The harness is one simulated population built to be typical, scored on one statistic per registration with Monte Carlo
error, so the band asks whether its value is a plausible **mean** for the estimand. Take the printed random-effects
CI for the test row, widened to the edges of its rounding, and convert to the harness scale with the least- and
most-favourable reliability factors:

- observed (source) scale: **[.055, .195]**
- harness scale (latent belonging, harness test): .055 × .985 = .054 to .195 × 1.258 = .245, printed **[.05, .25]**
  (central-factor version [.06, .21])

The 95% prediction interval, roughly [-.18, .40] on the harness scale before reliability, is the range for one
population drawn from the source's spread. It is printed beside the band as a report-only context range: a value
inside the PI but outside [.05, .25] is an unusual population, not a refuted one; a value outside the PI is outside
the source's observed spread.

### Proposed band_derivations entry (not applied; targets.yaml not edited)

```yaml
- key: B1_test
  clause: size
  band: [0.05, 0.25]
  band_observed_scale: [0.055, 0.195]
  blind: true
  derived_by: claude/unspecified (sub-agent of an earlier session)
  derived_at: 2026-11-07
  model_values_seen: none
  prior: out/ledger/prior-b1-band-1107.json
  source_row: "Korpershoek et al. 2020, Table 3: standardised test scores r = .12 [.06, .19], 19 tests (copy p.19 / VoR p.659)"
  method: >
    Printed random-effects 95% CI for the test-row mean (random-effects width shown by the source's own numbers:
    TIMSS .07 n.s. over 4 tests with one n = 6,928, Table 5; T-squared named on p.18 / 658), widened to the edges of
    its printed rounding [.055, .195), converted to the harness scale by
    r_h = r_s * sqrt(relT_h / (relB_s * relT_s)) at its least and most favourable values
    (relB_s .75-.90, relT_s .80-.95: assumed, not printed; relT_h .83-.95:), factor .985-1.258.
  heterogeneity: >
    I-squared about .97 (Table 2 Q 1628.0, df 53); test-row tau not printed, implied about .12-.16 on z from the CI
    width (k = 19; .09-.12 if the tests come from 12 studies). 95% prediction interval for one population about
    [-.10, .33] to [-.18, .40]: admits the null, printed beside the band as report-only context.
  temporal_scope: >
    Cross-sectional source; harness belonging state equilibrates with standing within weeks (RHO_APP .15), so the
    concurrent association is matched; any slow trait-level co-development is absent from the harness (direction: harness low).
  declared_mismatches: [domain (maths belonging, maths test vs school belonging, mixed tests; direction: harness high),
                        age (8-11 vs grades 6/7-12; OFF), observed vs latent (handled by the conversion)]
  band_adequacy: adequate   # excludes 0
  locators:
    - "Table 3 p.19 / 659 (test row)"
    - "Table 2 p.19 / 659 (Q 1628.0, 53)"
    - "Analyses pp.11, 18 / 651, 658 (inverse-variance weights; T-squared)"
    - "Table 5 p.22 / 662 (TIMSS .07 n.s., PISA .29 n.s.); Table 1 study 80 n = 6,928"
    - "Table 4 p.22 / 662, Table 6 p.24 / 664 (grade level)"
    - "Limitations p.27 / 667 (no reliability correction)"
```

## Priors against outcomes

| Prior | p | Outcome |
|---|---|---|
| paper lists per-study test-row r (re-pool possible) | .45 | no |
| test-row Q or I² printed | .50 | no |
| band lower bound above 0 | .75 | yes |
| 95% PI includes 0 | .70 | yes |
| band within .04 of predicted [.04, .24] | .40 | yes ([.054, .245]) |
| verdict is a BAND | .75 | yes |
| temporal scope forces NO DEFENSIBLE BAND | .15 | no |

Not predicted: that the source's intervals are random-effects width, which reverses the premise that they are too
narrow as intervals for the mean.
