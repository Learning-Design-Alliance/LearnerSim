# K55a_near_d: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: K55-a
- band: [-0.15, 0.68]
- source.citation: Fuchs, L. S., Powell, S. R., Seethaler, P. M., Cirino, P. T., Fletcher, J. M., Fuchs, D., Hamlett, C. L., & Zumeta, R. O. (2009). Remediating number combination and word problem deficits among students with mathematics difficulties: A randomized control trial. Journal of Educational Psychology, 101(3), 561-576. https://doi.org/10.1037/a0014701
- source.locator: Fuchs et al. 2009, Table 5, number-combination tutoring vs control, Procedural calculations +0.27 [-0.15, 0.68] (K55 1.1)
- source.read_level: SECONDARY
- estimand.population_age: third graders with mathematics difficulty at 2 sites; N = 133 randomised: control 47, number-combination tutoring 44, word-problem tutoring 42
- estimand.unit: standardised mean difference ("effect size" in Table 5) of the procedural-calculations score, number-combination tutoring minus control; whether pretest-adjusted, and which SD, not established from the record read
- estimand.instrument: a procedural-calculations test (multi-digit calculation, which uses number combinations as a part, per the note); its items, format and scoring not read
- estimand.reliability: unspecified: Fuchs 2009 full text not read by the drafter; the note does not quote the test's reliability
- estimand.timing_lag: post-test at the end of 16 weeks of tutoring (3 sessions a week, 20-30 min each); the exact lag after the last session not read
- estimand.contrast: number-combination tutoring ("Math Flash": every session on number combinations, no direct work on procedural calculation or word problems) vs no tutoring; procedural calculation was being taught in class to every arm
- estimand.controls: randomisation (RCT); any covariate adjustment not established from the record read
- estimand.estimator: unspecified: the effect-size formula and the CI method are not in the record read (paper not in the papers folder)
- estimand.observed_or_latent: observed test score
- age_status: unspecified
- age_note: grade 3 (about 8-9), selected for mathematics difficulty; not yet in the age catalogue
- uncertainty.source_se: 95% CI [-0.15, 0.68] on +0.27 (Table 5, as the note quotes it); n = 44 vs 47
- uncertainty.reference_reliability: unspecified: the test's reliability is not in the record read

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: teaching number combinations alone, with no direct work on procedural calculation, raises third graders' procedural-calculation scores above a no-tutoring control
- `size`: the effect of number-combination tutoring on procedural calculation is about +0.27 SD, 95% CI -0.15 to 0.68

## Literature-note passages (filtered)

### a literature note (section 1.1)

**1.1 Fuchs, L. S., Powell, S. R., Seethaler, P. M., Cirino, P. T., Fletcher, J. M., Fuchs, D., Hamlett, C. L., & Zumeta, R. O. (2009). Remediating number combination and word problem deficits among students with mathematics difficulties: A randomized control trial. *Journal of Educational Psychology*, 101(3), 561–576. https://doi.org/10.1037/a0014701**
Read: FULL (PMC2768320, author manuscript). The author list is from the PMC page. Crossref's first three authors match.

- **Design.** RCT. N = 133 third graders with mathematics difficulty, at 2 sites. Arms: control (no tutoring, n = 47); number-combination tutoring "Math Flash" (n = 44); word-problem tutoring "Pirate Math" (n = 42). Tutoring ran 16 weeks, 3 sessions a week, 20–30 min per session.
- **What each arm taught.** NC tutoring spent every session on number combinations. It did no direct work on procedural calculations or word problems. WP tutoring taught one lesson on procedural calculation, with 2 min of practice each session.
- **Abstract.** "Math Flash enhanced fluency with NCs with transfer to procedural computation but without transfer to algebra or word problems."
- **Table 5, NC tutoring vs control:**

| Measure | Effect size [CI] |
| --- | --- |
| Number combinations (taught) | +0.55 [0.14, 0.97] |
| Procedural calculations (untaught) | +0.27 [−0.15, 0.68] |
| Find X | +0.11 [−0.30, 0.52] |
| Number Sentences | +0.01 [−0.40, 0.41] |
| KeyMath | +0.12 [−0.29, 0.53] |
| Iowa | −0.10 [−0.51, 0.31] |
| Vanderbilt Story Problems | −0.04 [−0.45, 0.37] |

- **WP tutoring vs control** on procedural calculations: +0.53 [0.11, 0.96].
- **Authors' reading.** "even without direct work on procedural calculations, NC tutoring effected better outcomes on procedural calculations compared with the control group, indicating that transfer occurred."
- **A target measure at floor.** The Iowa test "was not administered at pretest because it would have produced a floor effect at that time." Taught NCs did not move it: −0.10.
- **Ratio (derived).** On the untaught neighbour (procedural calculation), the transfer effect was 0.27 / 0.53 ≈ 0.51 of the effect from brief direct teaching. On word problems, which share less with NCs, it was ≈ 0.




## Primary papers to read (fetch these; the excerpt is not a substitute)

- Fuchs et al. 2009
- doi:10.1037/a0014701
