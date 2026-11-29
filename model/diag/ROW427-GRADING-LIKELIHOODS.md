# Row 427: each grading scheme read with its own likelihood

David, 25 Nov 2026: the grading types are part of the model. Building on row 424 (`ROW424-GRADING-NOISE.md`), E3
now reads each scheme a designer can choose (binary, categorical, partial credit and a new SCALAR scheme) with its own
likelihood, with assessment and grader noise inside it, and the observation mechanism can draw each scheme from that
same likelihood. All of it sits behind switches that are byte-identical at their defaults. **Nothing is calibrated or
adopted**: settings are fitted in the final calibration pass. DEVELOPMENT EVIDENCE ON SPENT SEEDS.

## The switches

| switch | default | file | what it does |
| --- | --- | --- | --- |
| `GRADE_LIK` (`set_grading_lik`) | `"off"` | `model/e3_core.py` | `binary`, `categorical`, `partial`, `scalar`: E3's step becomes an assumed-density step by quadrature under that scheme's likelihood. Off, `step()` takes today's path |
| `GRADE_LIK_PAR` | `{}` | `model/e3_core.py` | the likelihood's parameters: `sd_assess`, `sd_grader` (latent SDs), `eps0`/`eps1` (binary grader), `cats`/`cat_step`, `points`, `sd0` |
| `SCHEME` | `"off"` | `model/grading.py` | gains `scalar` |
| `GRADE_MODEL` | `"anchored"` | `model/grading.py` | `anchored`: row 424's mechanism, graded from the world's right/wrong. `irt`: `respond(eta)` draws each scheme from E3's own likelihood given the state margin (needs `eta`, which a world log does not carry) |
| `GRADER_SD` | 0.0 | `model/grading.py` | scalar: the grader's SD in score units (0: set from `GRADER_REL` as an intraclass correlation) |
| `CAT_STEP` | 1.0 | `model/grading.py` | irt categorical: logit spacing of the cut points below the top cut at 0 (judgement; fitted later) |
| `SCALAR_SD0` | 0.10 | `model/grading.py` | irt scalar: the response's own score spread before grading (judgement; fitted later) |

`grading.install_e3_lik(info)` hands E3 the noise `respond()` solved for the stated reliabilities;
`ignore_noise=True` gives the same likelihood with the noise at zero. Row 424's weight (`set_grading`) and a scheme
likelihood are alternatives; setting both raises. No pinned file was edited.

## The likelihoods, and why each

eta = a (S - b) is the answer's state margin; u_A ~ N(0, sd_assess^2) shifts an answer's latent and is shared by every
grader and every criterion of it; u_G ~ N(0, sd_grader^2) shifts each grading; the response's own noise is logistic.

- **Binary**: P = eps0 + (1 - eps0 - eps1) [c + (d - c) E sigmoid(eta + u_A)]. The 4PL with the assessment shift
  integrated out and the grader's false-pass and false-fail channel on top; row 424's channel is the case sd_assess = 0.
- **Categorical**: Samejima's graded response model (Samejima 1969, Psychometrika Monograph 17).
  P(level >= k) = E sigmoid(eta + u_A + u_G - tau_k), with the top cut at 0 so the top category is what a right/wrong
  scheme scores right. A letter grade is one judgement placed on one ordered scale (a cumulative or "difference"
  model), not a sequence of steps, so the GRM is used rather than the partial-credit family. Noise enters as the
  latent shift it is.
- **Partial credit**: the binomial-trials model (Andrich 1978, Br J Math Stat Psychol 31, 84-98; Rasch's binomial
  model). Each of POINTS criteria is met when its own latent is positive. Criteria are independent given the answer's
  shared assessment shift, so P(points = k) = E_A Binomial(k; POINTS, E_G sigmoid(eta + u_A + u_G)).
  - A point here is a criterion met: a unit test passed or a rubric line satisfied. That is what row 413's Score is
    (the fraction of unit tests passed).
  - The shared shift gives the overdispersion that a common cause produces.
  - Full credit means every criterion is met, a stricter event than a categorical top grade. So partial credit is not
    the categorical model with more levels.
- **Scalar**: a censored normal (Tobit; Tobin 1958, Econometrica 26, 24-36) on [0, 1].
  x = clip(sigmoid(eta + u_A) + e, 0, 1), with e ~ N(0, sd0^2 + sd_grader^2), integrated over u_A. A beta likelihood
  (Ferrari & Cribari-Neto 2004) was not chosen because percentages and model scores take the bounds exactly (a perfect
  score is common), and a beta density cannot hold them.

**The step.** Assumed-density filtering by quadrature: 40 Gauss-Hermite nodes on the predictive N(Sm, v) and 16 nodes
for each inner noise expectation. The site is returned in `step()`'s form (precision J, value Sm + g / J). With no
noise, the binary step matches a brute-force grid posterior within 1e-3 (identity test). Today's closed-form step
approximates the same posterior and clips in the tails, by up to 1.28 in the posterior mean on random rows, so it is not
the reference.

**WRONG_Q and quantisation, stated.**
- Anchored mode (row 424): a right answer is full marks before grader error. A wrong answer's quality has mean
  `WRONG_Q` when no `eta` is given. The cut adds step^2 / 12, which row 424's weight counted; scalar has no cut.
- Irt mode: `WRONG_Q` is not used. Discrete schemes are discrete outcomes in both the draw and the likelihood, so no
  quantisation term exists.

**Limits for the calibration pass.**
1. The irt mode needs the state margin from a harness. A world log carries only right/wrong.
2. Grader severity (`GRADER_BIAS`) is in the generator, not in the likelihoods.
3. The item calibration stages are not run under these likelihoods (the floor uses known items).
4. `CAT_STEP` and `SCALAR_SD0` are judgement.
5. The world's own test statistics (`patterns.py`, pinned) do not pass through any of this.

## Parameters (read from the primary sources; none is a default)

Each value is recorded in `grading.SOURCES` with its location.

| value | what | where read | confidence |
| --- | --- | --- | --- |
| SD 9.56 points of 100 (.0956 of the scale); mean 81.16, range 50-96; letters A 10, B 18, C 30, D 9, F 6 | 73 English teachers in one district, trained in 6+1 Traits, grading one paper | Brimi (2011), PARE 16(17), Table 1 and "Distribution of Scores", p. 6. doi:10.7275/j531-fz38 | measured, human; a scalar grader SD (one paper), not a reliability coefficient |
| exact agreement 4-100%, mostly 55-75%; adjacent > 90% in most; kappa .20-.63; rater correlations .27-.98, mostly .55-.75; rater alpha .50-.92, mostly > .70; G coefficients .15-.98, mostly .50-.80; dependability .06-.96 | rubric inter-rater reliability across reviewed studies | Jonsson & Svingby (2007), Educational Research Review 2(2), 130-144, Table 1 and section 3.1.2, pp. 134-135. doi:10.1016/j.edurev.2007.05.002 | measured, human; a review's ranges (the authors warn some studies manipulated conditions): a GRADER_REL band of about .55-.75 for categorical and partial, not a point |
| teacher-made tests "average about .50"; standardized tests .85-.95 | reliability of course and classroom test scores | Frisbie (1988), EM:IP 7(1), 25-35 (NCME ITEMS module), abstract p. 25 and "Interpreting Reliability Coefficients" p. 29. doi:10.1111/j.1745-3992.1988.tb00422.x | an expert summary of observed values, with no data table behind it in the module |
| KR-20 .92-.94 | six 80-item MCQ course finals | Abdulghani et al. (2015), Sci Rep 5:9556, Table 1, p. 2 (row 424) | measured; the high end |
| row 424's values: Ofqual (2016) Tables 1 and 3; Starch & Elliott (1912, 1913); row 413's AI grader (re-grade quadratic kappa .82-1.00, AUC .90 against unit tests) | | `ROW424-GRADING-NOISE.md` | the row 413 values are LOWERED: model-coded, no human reference |

**The course-exam reliability band widens.** Row 424 had only .92-.94, from long MCQ finals. Frisbie's .50 for
typical teacher-made tests sets the lower end, so the band for a simulated course assessment's total reliability
(`grading.alpha`) is about .50 to .94. Frisbie's figure is a summary without its data, so the lower edge is soft.

**Grader reliability for rubric-scored work** sits well below row 413's AI self-agreement: Jonsson & Svingby find rater
correlations mostly .55-.75 and kappa .20-.63. The AI values are self-agreement with no human reference, so they are
an upper bound, not a substitute for this band.

## The floor (`diag/row427_grading_lik_floor.py`, pre-registered; `diag/out/row427/`)

**Verdicts.**
- Run 1, the registered verdict (`floor-run1.json`, `floor-run1.log`): **ROW 427 FLOOR: FAIL (F2)**, with
  `SCHEME categorical: NOT READABLE ((iii))` and `SCHEME partial: NOT READABLE ((iii))`.
- After Amendment 1 (committed after run 1 was seen; F2 re-run, F0 and F1 stand from run 1): **ROW 427 FLOOR: PASS**.
  - The amendment changed only (iii)'s correlation tolerance. The fixed .03 was F1's tolerance for 40,000-answer
    cells; at 4,000 learners a null correlation's SE is .016.
  - The new rule: every seed's |corr| below 3 / sqrt(n) = .047, and the seed mean within 3 SE of zero.
  - Run 1's maxima were .036 (categorical) and .042 (partial). The seed means are -.001, -.007, -.002 and -.009 (SE
    about .005). Every other F2 number reproduced run 1 exactly.
- Spent seeds only: 0-2 for F0, 0-9 for the synthetic streams.

**F0 IDENTITY: PASS.**
- Both identity tests pass.
- Fast tier: "IDENTITY  PASS: every statistic equals the reference".
- e3_smoke: IDENTITY passed.
- The E3 smoke world at seeds 1 and 2 is identical to the commit before `GRADE_LIK` once the wall-clock "seconds" is
  removed.

**F1 IRT OBSERVATION DELIVERS STATED RELIABILITY: PASS.**

Two graders agree at the stated reliability under every scheme:

| GRADER_REL | binary | categorical | partial | scalar |
| --- | --- | --- | --- | --- |
| .50 | .500 | .500 | .501 | .501 |
| .70 | .700 | .697 | .701 | .700 |
| .82 | .821 | .818 | .822 | .820 |
| .94 | .941 | .940 | .940 | .940 |

- Two forms agree at the stated assessment reliability: at .60 they read .599-.602, at .80 .797-.801, and at .93
  .929-.930, across the four schemes.
- Agreement rises at every step.
- A deranged second grader reads at most |.018|.
- The scalar grader SD is recovered to 0.985 and 0.960 of the stated .05 and .0956 (interior scores).

**F2 E3 READS EACH SCHEME: PASS** (after Amendment 1).

(i) Calibration on clean grades under each scheme's own likelihood (row 424's failed check):

| scheme | own likelihood: z^2, 90% coverage | row 424's reading of the same grades: z^2 |
| --- | --- | --- |
| binary | 1.017, .898 | 1.02 |
| categorical | 1.008, .899 | 7.67 |
| partial | 1.016, .898 | 0.39 |
| scalar | 1.050, .895 | 0.29 |

String: `<SCHEME>: CALIBRATED ON CLEAN GRADES` for all four.

(ii) Planted noise, z^2 when the noise is ignored versus carried; every cell reads `E3 READS <SCHEME> NOISE`:

| cell | binary | categorical | partial | scalar |
| --- | --- | --- | --- | --- |
| grader .82 | 1.35 -> 1.04 | 1.22 -> 1.00 | 1.31 -> 1.01 | 3.02 -> 1.07 |
| grader .50 | 2.35 -> 1.09 | 2.19 -> 1.00 | 4.90 -> 1.00 | 39.4 -> 1.09 |
| assessment .80 | 1.07 -> 1.01 | 1.26 -> 1.00 | 1.33 -> 1.00 | 3.76 -> 1.03 |
| assessment .60 | 1.31 -> 1.00 | 1.78 -> 1.00 | 2.19 -> 0.99 | 9.49 -> 1.04 |

- The LPD gain is positive in every cell, by more than 3 SE.
- DOSE holds for every scheme and kind: ignoring noise costs more at the lower reliability.
- Scalar's grader .50 cell is noisy across seeds (E +38.3, SE 10.9) because the ignore arm blows up on some seeds. The
  arm that carries the noise stays at about 1.09.

(iii) Deranged control: the gain over the prior is positive on real grades (+0.84, +1.02, +1.51, +1.82 nats) and
strongly negative on deranged grades (-3.6, -5.2, -17.2, -36.4). `DERANGED CONTROL PASSES` for all four schemes, after
Amendment 1.

ZERO (redefined, fixing row 424's flaw): at reliability 1 the solved noise is exactly zero and the carrying arm is
byte-identical to the ignoring arm, for every scheme.

**What this licenses.** On data drawn from each scheme's own model:
- E3 is calibrated under all four schemes.
- E3 carries planted grader and assessment noise the right way, by the right amount, and only where the noise is.

It says nothing yet about which scheme or settings fit real courses (the calibration pass). Settings drawn from row
413's AI grader stay at lowered confidence.
