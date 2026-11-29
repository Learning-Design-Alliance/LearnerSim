# Row 424: graded outcomes in the observation and evaluation mechanisms

David, 25 Nov 2026: assessment reliability and grader variability (human or AI; binary, categorical or partial-credit
schemes), with their uncertainty, belong in the model, in the simulator's observation mechanism and in the engine's
evaluation mechanism. Built here as switches that leave today's model byte for byte at their defaults. **Nothing is
calibrated or adopted**: the settings are fitted in the final calibration pass, with row 408's and row 412's changes.
DEVELOPMENT EVIDENCE ON SPENT SEEDS.

## The switches

| switch | default | file | what it does |
| --- | --- | --- | --- |
| `SCHEME` | `"off"` | `model/grading.py` | `off`: `grade_log` returns the world's log as the same object, no draw. `binary`, `categorical`, `partial`: replaces the log's `correct` with the graded evidence on [0, 1] and keeps the world's outcome as `correct_true` |
| `CATS` | 5 | `model/grading.py` | categorical: ordered categories, reported as c / (CATS - 1) |
| `POINTS` | 4 | `model/grading.py` | partial credit: points, reported as points / POINTS |
| `ASSESS_REL` | 1.0 | `model/grading.py` | the assessment's parallel-forms reliability: construct-irrelevant error shared by every grader of a response |
| `GRADER_REL` | 1.0 | `model/grading.py` | the grader's inter-grader reliability: Cohen's kappa (binary) or quadratic-weighted kappa on reported grades (categorical, partial) between two independent graders of the same response |
| `GRADER_BIAS` | 0.0 | `model/grading.py` | severity (+ lenient), SDs of the assessed quality (categorical, partial) |
| `WRONG_Q` | 0.5 | `model/grading.py` | a wrong answer's mean partial quality when no state margin `eta` is passed (0.5: uniform) |
| `GRADE_EPS0`, `GRADE_EPS1` | 0.0 | `model/e3_core.py` (`set_grading`) | E3 reads a binary grade through its false-pass / false-fail channel: c and d mapped to eps0 + (1 - eps0 - eps1) c, d |
| `GRADE_VAR` | 0.0 | `model/e3_core.py` (`set_grading`) | the variance assessment and grader error add to a graded answer on [0, 1]: E3's score and information scaled by P(1 - P) / (P(1 - P) + GRADE_VAR) |

`grading.install_e3(info)` gives E3 the weight a grading run implies (`evidence_weight`): the combined flip for
binary, the assessment, grader and cut variance for categorical and partial. `OVERRIDE="grading.SCHEME=binary,..."`
sets the grading switches. No pinned file was edited: the mechanism sits between `world.logs()` and
`estimator.observe`, and E3's weight is in `e3_core.step` behind a guard that, at zero, takes today's path.

Known limits, for the calibration pass: (1) E3's item calibration stages are not weighted, and they fit c and d on
the graded answers, so a binary channel is partly absorbed there before the step sees it; (2) the variance weight is
a quasi-likelihood approximation that ignores clipping; (3) from a log alone a wrong answer's partial quality carries
no state information (a harness with the world's success logit passes `eta`); (4) the world's own test statistics
(patterns.py) do not pass through this mechanism; routing them through it would need a pinned-file change and is a
D-numbered decision, not proposed here; (5) the world already draws item and response noise, so a published
course-exam reliability is a target for the simulated assessment's total reliability (`grading.alpha`), met by
fitting `ASSESS_REL`, not a value to set.

## Parameters (measured; none is a default)

Every value is in `grading.SOURCES` with its location. The row 413 values are AI grades with NO HUMAN REFERENCE:
model-coded, read at lowered confidence (the programme's rule for model-coded constructs, 25 Nov 2026), and each
result resting on them says so.

| value | what | where read | confidence |
| --- | --- | --- | --- |
| quadratic kappa .94 / .86 / .82 / 1.00 (Correctness / Code Elegance / Readability / Documentation); exact .89 / .67 / .73 / 1.00 | AI grader against its own re-grade, n 300, 5 letters | research repository, open-response inference study (row 413), `out/grading-summary.json` `regrade`; its README "Grading" | LOWERED: model-coded, no human reference; a self-agreement, so an upper bound on agreement with a person (a smoke check, not a floor) |
| Spearman .806, AUC .902; pass rate by letter F .003, D .044, C .172, B .787 (A never given); counts 4239 / 3443 / 542 / 7950 | AI Correctness letter against unit tests, 16,174 CS1 Java first submissions | as above, `ai_correctness_vs_tests` | LOWERED: model-coded; the reference is a rule set (unit tests), not a person |
| exact agreement .947 (2,075,847 of 2,192,288), within one mark .994, mark-difference SD .275 marks, mean -.002 | examiners against the definitive mark, 2015 physics seed items (GCSE and GCE, items mostly <= 6 marks) | Ofqual (2016), *Marking consistency metrics*, Table 1, p. 14 (computed here from the table's counts) | measured, human; an objective subject |
| marking SD 0.98-3.39% of maximum mark; P(definitive grade) .85-.96 weighted, .59-.93 integration | 18 physics specifications | Ofqual (2016), Table 3, p. 32 | measured (Ofqual's derivation from item data) |
| probable error 4.5 points of 100 (papers A, B: 4.0, 4.8), SD about 6.7 | 142 English teachers grading the same papers | Starch & Elliott (1912), *School Review* 20(7), 442-457, p. 456; A and B in Starch & Elliott (1913), p. 257. doi:10.1086/435971 | measured, human; one paper's grader spread (includes schools' standards), not a reliability coefficient |
| probable error 7.5 points of 100, SD about 11.1 | 128 mathematics teachers grading one geometry final | Starch & Elliott (1913), *School Review* 21(4), 254-259, Fig. 3, p. 256. doi:10.1086/436086 | measured, as above |
| KR-20 .92-.94 | six 80-item MCQ final exams, medical-school courses, 61-80 students each | Abdulghani et al. (2015), *Scientific Reports* 5, 9556, Table 1, p. 2. doi:10.1038/srep09556 | measured; the high end (long machine-scored MCQ); a target for a simulated assessment's total reliability, not a setting |

Not read (for David): Frisbie (1988), *Reliability of scores from teacher-made tests*, Educational Measurement: Issues
and Practice 7(1), 25-35, doi:10.1111/j.1745-3992.1988.tb00422.x (typical classroom-test reliability; publisher not
reachable); Brimi (2011), *Reliability of grading high school work in English*, Practical Assessment, Research &
Evaluation 16(17), doi:10.7275/j531-fz38 (open access, host not reachable from the session); Jonsson & Svingby (2007),
*The use of scoring rubrics: reliability, validity and educational consequences*, Educational Research Review 2(2),
130-144, doi:10.1016/j.edurev.2007.05.002 (rubric inter-rater reliability across studies). Until read, nothing from
them is used. The course-exam band therefore rests on one paper at the high end and is to be widened for the
calibration pass.

## The floor (`diag/row424_grading_floor.py`, pre-registered; `diag/out/row424/`)

Run 1 (registered verdict, `floor-run1.json`, `floor-run1.log`): **ROW 424 FLOOR: FAIL (F0, F2)**. After Amendment 1
(F0 only): **ROW 424 FLOOR: FAIL (F2)**. Spent seeds only: 0-2 for F0, 0-9 for the synthetic F1 and F2 streams.

- **F0 IDENTITY: FAIL in run 1 on two instrument bugs**; Amendment 1 (committed after run 1 was seen) fixes only
  those and re-runs F0: **F0 IDENTITY: PASS** (run 2, `floor.json`, `floor.log`), so the amended verdict is
  **ROW 424 FLOOR: FAIL (F2)**.
  (a) the identity test passed in both runs; (c) e3_smoke IDENTITY passed ("IDENTITY  passed: 0 floats within 1e-9
  relative, not exactly"); (b) the fast tier printed "IDENTITY  PASS: every statistic equals the reference (376
  scalars; all exactly)", which the check did not match; (d) on seeds 1 and 2 the E3 job JSONs differed only in their
  wall-clock "seconds".
- **F1 OBSERVATION RECOVERS STATED RELIABILITY: PASS.** Two graders agree at the stated reliability under every
  scheme (binary .503 / .703 / .822 / .941 for .50 / .70 / .82 / .94; categorical .501 / .702 / .822 / .940; partial
  .499 / .703 / .822 / .941; SEs .0002-.0016), rising at every step; two forms agree at the stated assessment
  reliability (.60 / .80 / .93 read .601 / .801 / .931 binary, .598 / .799 / .930 categorical and partial); deranged
  second grader max |kappa| .014; the exact grader reproduces the truth; severity moves the mean grade the right way
  (+.5 SD: +.107 categorical, +.112 partial; -.5 SD: -.125, -.136); with the state margin given, a wrong answer's
  partial credit correlates .538 with it, and without it at most |.010|.
- **F2 E3 WEIGHT OFFSETS PLANTED GRADING NOISE: FAIL (ZERO categorical, F2 categorical, rel 0.82, F2 categorical,
  rel 0.5, DOSE categorical, ZERO partial, F2 partial, rel 0.82, F2 partial, rel 0.5, DOSE partial).**
  - Binary, both cells: **E3 WEIGHT RECOVERS GRADING NOISE (binary, rel 0.82)**: E_noise +0.316 (SE .007), D_on
    -0.286 (SE .003), R 0.905, specific +0.055 (SE .001); **E3 WEIGHT RECOVERS GRADING NOISE (binary, rel 0.5)**:
    +1.277, -1.176, R 0.921, specific +0.371. ZERO and DOSE hold. The planted flips make the unweighted filter
    overconfident (z^2 1.02 clean, 1.33 and 2.30 noisy) and the channel brings it back (1.05, 1.12); the same weight
    on clean grades makes it underconfident (0.86, 0.65), so the gain is specific to the noise.
  - Categorical and partial, all cells: **E3 WEIGHT DOES NOT RECOVER (categorical, rel 0.82: i, iii, iv)**, (categorical,
    rel 0.5: i, iii, iv), (partial, rel 0.82: i, iii, iv), (partial, rel 0.5: i, iii, iv). Why (read after the run,
    not registered): E3's step reads a graded fraction as a fractional Bernoulli under its 4PL curve, and partial
    credit on wrong answers raises the grade's mean above that curve, so the unweighted filter is already far from
    calibrated on clean grades (z^2 4.60 categorical, 4.76 partial, against 1.02 binary). Grader noise, clipped at the
    top for right answers, lowers grades and so moves z^2 down (E_noise negative), the registered "visible" check
    fails, and the readout cannot tell the weight's effect from that bias. ZERO failed because the cut's quantisation
    variance makes the graded weight non-zero even with an exact grader: the registered ZERO leg was mis-specified for
    graded schemes. The weight does lower z^2 and raise LPD on noisy grades, but its LPD gain is larger on clean grades (specific
    -0.097, -0.283 categorical; -0.128, -0.334 partial): it is acting on the baseline's bias, not on the noise.
  - What this licenses: the binary channel is a validated evidence weight on data from the observation model; the
    graded weight is NOT validated, and E3 needs a likelihood for graded evidence (a response curve for the grade's
    mean, e.g. c and d fitted to graded data, or an ordinal model) before a graded weight can be read. That is a
    model change for David, not made here.

The grader-reliability settings drawn from row 413 (kappa .82-1.00, AUC .90) are model-coded with no human
reference: a result set from them is read at lowered confidence.
