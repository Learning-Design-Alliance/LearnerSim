"""Graded outcomes: the observation mechanism from a learner's answer to the graded evidence an engine receives.

Row 424 (David, 25 Nov 2026): assessment reliability and grader variability (human or AI; binary, categorical or
partial-credit schemes) are part of the model, in the simulator's observation mechanism and in E3's evaluation
mechanism. This module is the observation side; E3's side is e3_core.set_grading (the evidence weight), and
`install_e3()` here hands it the weight that this module's settings imply. BUILT AS SWITCHES, NOT CALIBRATED: every
setting's default leaves the model as it was (SCHEME "off": the world's answer log passes through unchanged, as the
same object, with no random draw; e3_core's weight at its defaults is today's step, byte for byte;
checks/test_grading_identity.py). The settings are fitted in the final calibration pass, not here.

WHERE IT SITS. Between the world's answer log (world.logs) and an engine's input (estimator.observe): a harness that
wants graded evidence calls `grade_log(log, rng)` on the log and gives the result to the engine. Nothing in world.py
or patterns.py changes, so a world run's outputs are untouched by construction; the grades use their own random
stream (the caller's `rng`), never the world's.

THE MODEL. An answer's TRUE QUALITY Q in [0, 1] is 1 when the world scored it right (log "correct") and, when wrong,
a partial quality below 1: Q = U ** gamma, U = Phi(Y*) / Phi(0), Y* ~ N(eta, 1) truncated below 0, gamma = 1 / WRONG_Q
- 1, so that with eta 0 (no state information given) a wrong answer's mean quality is WRONG_Q. `eta`, when a harness
has it, is the answer's latent margin (for example the world's success logit for that learner and item); with it a
wrong answer from a stronger learner is nearer right, which is the only way partial credit can carry state
information beyond right/wrong. From a log alone (eta None) a wrong answer's partial quality carries none.
Then two errors, each set by a reliability defined the way it is measured, as the correlation between two
independent replications:
  ASSESS_REL  the assessment's reliability (two parallel forms of the assessment): construct-irrelevant error in the
              response the assessment elicits, shared by every grader of that response.
  GRADER_REL  the grader's reliability (two independent graders of the same response): for a binary scheme Cohen's
              kappa, for categorical and partial credit the quadratic-weighted kappa on the reported grades.
  GRADER_BIAS the grader's severity (+ lenient, - severe), in SDs of the assessed quality (categorical, partial).
Binary scheme: the true grade is the world's right/wrong; each error is a symmetric flip whose rate is solved so that
two replications agree at the stated kappa given the batch's prevalence (closed form, below). Categorical (CATS
ordered categories, reported as c / (CATS - 1)) and partial credit (POINTS points, reported as points / POINTS): the
assessed quality Q_A = Q + e_A, var(e_A) = var(Q) (1 - ASSESS_REL) / ASSESS_REL; the grader reads Q_A + bias +
e_G, clipped to [0, 1] and cut (categorical) or rounded (partial); sd(e_G) is solved on the batch (bisection, a
fixed-seed solver stream of its own, at most SOLVE_N rows) so that two graders' quadratic-weighted kappa equals
GRADER_REL after the cut, because published grader agreement is read on reported grades.

SCALAR (row 427). A continuous score on [0, 1] (a percentage, a model's 0-1 score), distinct from partial credit's
discrete points: the assessed quality plus the grader's error, clipped to [0, 1] and NOT cut, so there is no
quantisation. The grader's variability is stated either as an SD in score units (GRADER_SD; e.g. Brimi 2011's 9.56
points of 100 is .0956) or, when GRADER_SD is 0, as an intraclass correlation (GRADER_REL: the Pearson correlation of
two graders' scores of the same responses).

WRONG_Q AND QUANTISATION, stated. In the anchored mode a right answer's quality is 1 and a wrong one's is drawn below 1
(mean WRONG_Q with no eta), so every partial, categorical or scalar grade of a right answer is full marks before the
grader's error, and the cut (categorical: CATS equal bands; partial: rounding to POINTS) adds a quantisation variance of
step^2 / 12 that row 424's evidence weight counted; scalar has none. In the irt mode (GRADE_MODEL "irt", respond(),
below) WRONG_Q is not used: grades are drawn from each scheme's own likelihood given the state margin, the discrete
schemes are modelled as discrete outcomes (no quantisation variance anywhere), and E3 reads them with the same
likelihood (e3_core.grade_lik). A world log carries only right/wrong, so the irt mode needs the margin from a harness.

THE WORLD'S OWN NOISE IS NOT ASSESS_REL. The world already draws each answer (item sampling and response noise), so
a simulated test has a reliability of its own before any of this. A published course-exam reliability (KR-20,
alpha) is therefore a TARGET for the simulated assessment's total reliability (`alpha()` on its item scores), which
the calibration pass meets by fitting ASSESS_REL; it is not a value to plug in. GRADER_REL can be set from a
measured inter-grader agreement directly, since the world has no grader.

PARAMETERS. Only measured values, each with its location, in SOURCES below; none is set as a default. Values from
the research repository's open-response inference study (row 413) are AI grades with NO HUMAN REFERENCE: model-coded,
read at lowered confidence (the programme's rule for model-coded constructs, 25 Nov 2026), and their re-grade agreement is the grader's agreement with itself (a smoke
check, not a detection floor).
"""
from __future__ import annotations

import math
import os

import numpy as np

SCHEME = "off"       # off | binary | categorical | partial | scalar. off: the log passes through unchanged (today's model)
CATS = 5             # categorical: ordered categories (Menagerie's letters F..A in row 413)
POINTS = 4           # partial credit: points per answer
ASSESS_REL = 1.0     # the assessment's parallel-forms reliability (1: no error beyond the world's own draw)
GRADER_REL = 1.0     # the grader's inter-grader reliability (1: an exact grader)
GRADER_BIAS = 0.0    # the grader's severity, SDs of the assessed quality (categorical, partial)
WRONG_Q = 0.5        # a wrong answer's mean partial quality when no eta is given (0.5: uniform on [0, 1))
GRADER_SD = 0.0      # scalar: the grader's SD in score units (0: set from GRADER_REL as an intraclass correlation)
CAT_STEP = 1.0       # irt mode, categorical: logit spacing of the cut points below the top cut at 0 (judgement)
SCALAR_SD0 = 0.10    # irt mode, scalar: the response's own score spread before grading, score units (judgement)
GRADE_MODEL = "anchored"  # anchored (row 424: graded from the world's right/wrong) | irt (row 427: respond())
SOLVE_N = 20_000     # rows the grader-noise solve reads
SOLVE_SEED = 424     # the solver's own stream (no draw from the caller's)

SCHEMES = ("off", "binary", "categorical", "partial", "scalar")

# Measured values for the calibration pass. Nothing here is a default. conf: "lowered" (model-coded, no human
# reference), "measured" (human or rule-set data read from the primary source), with where it was read.
SOURCES = {
    "ai_regrade_qwk": {
        "value": {"Correctness": 0.9416543386216395, "Code Elegance": 0.8649361612324575,
                  "Readability": 0.8230633802816901, "Documentation": 1.0},
        "what": "AI grader against its own re-grade (n 300, second seed), quadratic-weighted kappa, 5 letters",
        "where": "the research repository's open-response inference study (row 413), out/grading-summary.json, "
                 "regrade.quadratic_kappa; README.md 'Grading'",
        "conf": "lowered: model-coded, no human reference; a self-agreement, so an upper bound on the grader's "
                "reliability against a human reading, not an estimate of it"},
    "ai_regrade_exact": {
        "value": {"Correctness": 0.89, "Code Elegance": 0.67, "Readability": 0.73, "Documentation": 1.0},
        "what": "the same re-grade, exact letter agreement",
        "where": "as above, regrade.exact_agreement", "conf": "lowered (as above)"},
    "ai_vs_tests": {
        "value": {"spearman_letter_vs_score": 0.8063419838639968, "auc_letter_for_pass": 0.9022456569096915,
                  "pass_rate_by_letter_FDCBA": [0.003066761028544468, 0.04414754574498984, 0.17158671586715868,
                                                0.7869182389937107, None],
                  "letter_counts_FDCBA": [4239, 3443, 542, 7950, 0]},
        "what": "AI Correctness letter against the unit tests (16,174 first submissions, CS1 Java)",
        "where": "as above, ai_correctness_vs_tests; README.md 'Grading'",
        "conf": "lowered: model-coded; the reference is a rule set (unit tests), not a human reading"},
    "human_item_marking_physics": {
        "value": {"exact_agreement": 2075847 / 2192288, "within_one_mark": 0.9937617685267629,
                  "mark_diff_sd": 0.27497695959339885, "mark_diff_mean": -0.0016877344582463618},
        "what": "examiner's mark against the definitive mark, 2015 physics seed items (GCSE and GCE, all boards; "
                "items mostly <= 6 marks), 2,192,288 marks",
        "where": "Ofqual (2016), Marking consistency metrics, 14 November 2016, Table 1, p. 14 (computed here from the "
                 "table's 2015 counts)",
        "conf": "measured: human examiners against a senior examiner's definitive mark; an objective subject"},
    "human_spec_marking_physics": {
        "value": {"marking_sd_pct_max": [0.98, 3.39], "p_definitive_grade_weighted": [0.85, 0.96],
                  "p_definitive_grade_integration": [0.59, 0.93]},
        "what": "marking SD (% of maximum mark) and probability of the definitive grade, 18 physics specifications",
        "where": "Ofqual (2016), Marking consistency metrics, Table 3, p. 32",
        "conf": "measured (model-derived from the item data by Ofqual's own method)"},
    "human_paper_grading_english": {
        "value": {"probable_error_points_of_100": 4.5, "papers_A_B": [4.0, 4.8],
                  "sd_points_of_100": 4.5 / 0.6745},
        "what": "142 high-school English teachers grading the same two papers on their own schools' standards",
        "where": "Starch & Elliott (1912), Reliability of the grading of high-school work in English, School Review "
                 "20(7), 442-457, p. 456; papers A and B per Starch & Elliott (1913), p. 257. doi:10.1086/435971",
        "conf": "measured: grader spread on one paper (includes schools' differing standards); not a reliability "
                "coefficient, since there is no between-student variance in it"},
    "human_paper_grading_geometry": {
        "value": {"probable_error_points_of_100": 7.5, "sd_points_of_100": 7.5 / 0.6745},
        "what": "one geometry final-examination paper graded by 128 mathematics teachers; the probable error of 7.5 is "
                "Starch & Elliott's figure for 118 of them",
        "where": "Starch & Elliott (1913), Reliability of grading work in mathematics, School Review 21(4), 254-259, "
                 "Fig. 3, p. 256. doi:10.1086/436086",
        "conf": "measured, as above"},
    "human_essay_grade_spread": {
        "value": {"n_teachers": 73, "mean": 81.1599, "sd_points_of_100": 9.55938, "min": 50, "max": 96,
                  "letters_ABCDF": [10, 18, 30, 9, 6]},
        "what": "73 high-school English teachers in one district, trained in 6+1 Traits, grading the same paper on a "
                "100-point scale",
        "where": "Brimi (2011), Reliability of grading high school work in English, Practical Assessment, Research & "
                 "Evaluation 16(17), Table 1 and 'Distribution of Scores', p. 6. doi:10.7275/j531-fz38",
        "conf": "measured, human; one paper, so a grader SD for a scalar score (.0956 of the scale) and a letter spread, "
                "not a reliability coefficient"},
    "human_rubric_interrater": {
        "value": {"exact_agreement_pct": {"range": [4, 100], "most": [55, 75]}, "adjacent_agreement_pct": "> 90 in most",
                  "cohen_kappa": [0.20, 0.63], "rater_correlation": {"range": [0.27, 0.98], "most": [0.55, 0.75]},
                  "rater_alpha": {"range": [0.50, 0.92], "most": "> .70"},
                  "g_coefficient": {"range": [0.15, 0.98], "most": [0.50, 0.80]},
                  "dependability": [0.06, 0.96]},
        "what": "inter-rater reliability of rubric scoring across the reviewed studies (75 articles; 27 report consensus, "
                "24 consistency, 19 measurement estimates)",
        "where": "Jonsson & Svingby (2007), The use of scoring rubrics: reliability, validity and educational "
                 "consequences, Educational Research Review 2(2), 130-144, Table 1 and section 3.1.2, pp. 134-135. "
                 "doi:10.1016/j.edurev.2007.05.002",
        "conf": "measured, human; a review's ranges (the authors warn some studies manipulated conditions), so a band "
                "for GRADER_REL under categorical and partial schemes, not a point"},
    "teacher_made_test_reliability": {
        "value": {"typical": 0.50, "standardized_tests": [0.85, 0.95]},
        "what": "reliability of scores from teacher-made tests 'average about .50'; published standardized tests .85-.95",
        "where": "Frisbie (1988), Reliability of scores from teacher-made tests (NCME ITEMS module), Educational "
                 "Measurement: Issues and Practice 7(1), 25-35, abstract p. 25 and 'Interpreting Reliability "
                 "Coefficients' p. 29. doi:10.1111/j.1745-3992.1988.tb00422.x",
        "conf": "an expert summary of observed values, no data table behind it in the module; with Abdulghani et al. "
                "it widens the course-exam band to about .50 (typical classroom test) to .94 (long MCQ final)"},
    "course_exam_kr20": {
        "value": {"kr20": [0.92, 0.94], "items": 80, "students_per_exam": [61, 80]},
        "what": "six 80-item MCQ final examinations of medical-school courses (respiratory, cardiovascular, renal; "
                "two years)",
        "where": "Abdulghani et al. (2015), Faculty development programs improve the quality of Multiple Choice "
                 "Questions items' writing, Scientific Reports 5, 9556, Table 1, p. 2. doi:10.1038/srep09556",
        "conf": "measured; the high end (long, machine-scored MCQ exams); a TARGET for a simulated assessment's total "
                "reliability, not a setting"},
}


def _apply_overrides():
    """OVERRIDE="grading.NAME=value,..." sets this module's switches, as world.apply_overrides does for a prefixed
    name (world skips names prefixed with another module)."""
    g = globals()
    for pair in filter(None, os.environ.get("OVERRIDE", "").split(",")):
        name, val = pair.split("=")
        if not name.startswith("grading."):
            continue
        name = name.split(".", 1)[1]
        old = g[name]  # an unknown name is an error
        g[name] = type(old)(val) if not isinstance(old, bool) else val in ("1", "True", "true")


_apply_overrides()


def _check():
    if SCHEME not in SCHEMES:
        raise ValueError(f"SCHEME {SCHEME!r} not in {SCHEMES}")
    for name, v in (("ASSESS_REL", ASSESS_REL), ("GRADER_REL", GRADER_REL)):
        if not 0 < v <= 1:
            raise ValueError(f"{name} {v} not in (0, 1]")
    if not 0 < WRONG_Q < 1:
        raise ValueError(f"WRONG_Q {WRONG_Q} not in (0, 1)")
    if CATS < 2 or POINTS < 1:
        raise ValueError("CATS >= 2 and POINTS >= 1")
    if GRADE_MODEL not in ("anchored", "irt"):
        raise ValueError(f"GRADE_MODEL {GRADE_MODEL!r} not in ('anchored', 'irt')")
    if GRADER_SD < 0 or CAT_STEP <= 0 or SCALAR_SD0 <= 0:
        raise ValueError("GRADER_SD >= 0, CAT_STEP > 0 and SCALAR_SD0 > 0")


def is_default() -> bool:
    return SCHEME == "off"


# ---------------------------------------------------------------- the binary flip and its agreement
def kappa_two(prev: float, eps: float) -> float:
    """Cohen's kappa between two independent replications of a binary truth of prevalence prev, each flipped with
    probability eps (equal marginals, so kappa is the phi correlation)."""
    px = prev + eps * (1 - 2 * prev)
    den = px * (1 - px)
    return float(prev * (1 - prev) * (1 - 2 * eps) ** 2 / den) if den > 0 else 1.0


def flip_for(rel: float, prev: float) -> float:
    """The symmetric flip rate whose two replications agree at kappa rel (bisection; kappa falls with eps on [0, .5))."""
    if rel >= 1 or prev <= 0 or prev >= 1:
        return 0.0
    lo, hi = 0.0, 0.5
    for _ in range(60):
        mid = (lo + hi) / 2
        if kappa_two(prev, mid) > rel:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- agreement statistics
def cohen_kappa(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    po = np.mean(a == b)
    pa, pb = a.mean(), b.mean()
    pe = pa * pb + (1 - pa) * (1 - pb)
    return float((po - pe) / (1 - pe)) if pe < 1 else 1.0


def qwk(a, b, n_cat: int) -> float:
    """Quadratic-weighted kappa of two integer gradings in 0..n_cat-1."""
    a, b = np.asarray(a, np.int64), np.asarray(b, np.int64)
    O = np.zeros((n_cat, n_cat))
    np.add.at(O, (a, b), 1.0)
    O /= O.sum()
    E = np.outer(O.sum(1), O.sum(0))
    i = np.arange(n_cat)
    Wt = (i[:, None] - i[None, :]) ** 2 / (n_cat - 1) ** 2
    den = (Wt * E).sum()
    return float(1 - (Wt * O).sum() / den) if den > 0 else 1.0


def alpha(scores) -> float:
    """Cronbach's alpha (KR-20 for 0/1 items) of a learners x items score matrix: the simulated assessment's total
    reliability, the quantity a published course-exam reliability is compared with."""
    X = np.asarray(scores, float)
    k = X.shape[1]
    tv = X.sum(1).var(ddof=1)
    return float(k / (k - 1) * (1 - X.var(0, ddof=1).sum() / tv)) if tv > 0 else float("nan")


# ---------------------------------------------------------------- the graded schemes
def true_quality(y, rng, eta=None):
    """Q in [0, 1]: 1 for a right answer; a wrong answer's partial quality (module docstring)."""
    y = np.asarray(y).astype(bool)
    q = np.ones(len(y))
    w = ~y
    n = int(w.sum())
    if n:
        e = np.zeros(n) if eta is None else np.asarray(eta, float)[w]
        # Y* ~ N(e, 1) truncated to (-inf, 0) by inversion: u ~ U(0, Phi(-e)), Y* = e + Phi^-1(u)
        from scipy.special import ndtr, ndtri
        u = rng.random(n) * ndtr(-e)
        ystar = e + ndtri(np.clip(u, 1e-300, None))
        U = np.clip(ndtr(ystar) / 0.5, 0.0, 1.0 - 1e-12)
        q[w] = U ** (1.0 / WRONG_Q - 1.0)
    return q


def _report(x, scheme):
    x = np.clip(x, 0.0, 1.0)
    if scheme == "categorical":
        c = np.minimum(np.floor(x * CATS), CATS - 1)
        return c, c / (CATS - 1)
    p = np.rint(x * POINTS)
    return p, p / POINTS


def _n_levels(scheme):
    return CATS if scheme == "categorical" else POINTS + 1


def grader_sd(qa, scheme, bias_sd=None):
    """sd(e_G) such that two graders' quadratic-weighted kappa on the reported grades is GRADER_REL (bisection on a
    fixed-seed subsample; common random numbers across the search)."""
    if GRADER_REL >= 1:
        return 0.0
    r = np.random.default_rng(SOLVE_SEED)
    qa = np.asarray(qa, float)
    if len(qa) > SOLVE_N:
        qa = qa[r.choice(len(qa), SOLVE_N, replace=False)]
    s = qa.std()
    bias = GRADER_BIAS * s if bias_sd is None else bias_sd
    z1, z2 = r.standard_normal(len(qa)), r.standard_normal(len(qa))
    L = _n_levels(scheme)
    def k_at(sd):
        a, _ = _report(qa + bias + sd * z1, scheme)
        b, _ = _report(qa + bias + sd * z2, scheme)
        return qwk(a, b, L)
    lo, hi = 0.0, max(s, 1e-3)
    while k_at(hi) > GRADER_REL and hi < 1e3:
        hi *= 2
    for _ in range(50):
        mid = (lo + hi) / 2
        if k_at(mid) > GRADER_REL:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def scalar_grader_sd(qa, bias):
    """The scalar grader's SD such that two graders' clipped scores correlate GRADER_REL (an ICC on the reported
    scale). The plain formula var(qa) (1 - rel) / rel ignores the clipping at 0 and 1, which raised the realised
    reliability (.70 stated read .79; independent review, 26 Nov). Bisection on a fixed-seed subsample."""
    if GRADER_REL >= 1:
        return 0.0
    r = np.random.default_rng(SOLVE_SEED)
    qa = np.asarray(qa, float)
    if len(qa) > SOLVE_N:
        qa = qa[r.choice(len(qa), SOLVE_N, replace=False)]
    z1, z2 = r.standard_normal(len(qa)), r.standard_normal(len(qa))

    def rel_at(sd):
        a, b = np.clip(qa + bias + sd * z1, 0, 1), np.clip(qa + bias + sd * z2, 0, 1)
        return float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else 1.0
    lo, hi = 0.0, max(float(qa.std()), 1e-3)
    while rel_at(hi) > GRADER_REL and hi < 1e3:
        hi *= 2
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if rel_at(mid) > GRADER_REL else (lo, mid)
    return (lo + hi) / 2


def grade(y, rng, eta=None, scheme=None, quality=None, assessed=None):
    """The graded evidence for answers whose world outcome is y (0/1), in [0, 1]; also the grade's parts.
    Returns (x, info): x the reported grade on [0, 1] (binary 0/1; categorical c / (CATS - 1); partial
    points / POINTS); info the true quality, the assessed quality, and the error scales used (for E3's weight).
    Replication (a second form, a second grader): `quality` reuses a true quality (categorical, partial) so only the
    assessment and grader errors are redrawn; `assessed` reuses an assessed response (info["assessed"]) so only the
    grader's error is redrawn."""
    _check()
    scheme = SCHEME if scheme is None else scheme
    y = np.asarray(y).astype(bool)
    if scheme == "off":
        return y.astype(float), {"scheme": "off"}
    if scheme == "binary":
        prev = float(y.mean()) if len(y) else 0.5
        eA = flip_for(ASSESS_REL, prev)
        if assessed is not None:
            ya = np.asarray(assessed).astype(bool)
        else:
            ya = y ^ (rng.random(len(y)) < eA)
        prev_a = float(ya.mean()) if len(y) else 0.5
        eG = flip_for(GRADER_REL, prev_a)
        x = ya ^ (rng.random(len(y)) < eG)
        eps = eA * (1 - eG) + (1 - eA) * eG
        return x.astype(float), {"scheme": scheme, "eps_assess": eA, "eps_grader": eG, "eps": eps,
                                 "assessed": ya.astype(float)}
    q = true_quality(y, rng, eta) if quality is None else np.asarray(quality, float)
    vq = float(q.var())
    sA = math.sqrt(vq * (1 - ASSESS_REL) / ASSESS_REL) if ASSESS_REL < 1 else 0.0
    if assessed is not None:
        qa = np.asarray(assessed, float)
    else:
        qa = q + sA * rng.standard_normal(len(q)) if sA > 0 else q
    sa = float(qa.std())
    if scheme == "scalar":   # row 427: a continuous score, no cut; the grader's SD stated or from an ICC
        sG = GRADER_SD if GRADER_SD > 0 else scalar_grader_sd(qa, GRADER_BIAS * sa)
        obs = qa + GRADER_BIAS * sa + (sG * rng.standard_normal(len(q)) if sG > 0 else 0.0)
        x = np.clip(obs, 0.0, 1.0)
        return x, {"scheme": scheme, "sd_assess": sA, "sd_grader": sG, "quant_var": 0.0, "true": q,
                   "assessed": qa, "level": None, "wrong_mean": float(x[~y].mean()) if (~y).any() else WRONG_Q,
                   "right_mean": float(x[y].mean()) if y.any() else 1.0}
    sG = grader_sd(qa, scheme)
    obs = qa + GRADER_BIAS * sa + (sG * rng.standard_normal(len(q)) if sG > 0 else 0.0)
    level, x = _report(obs, scheme)
    step = 1.0 / (CATS - 1) if scheme == "categorical" else 1.0 / POINTS
    # quantisation variance: step^2 / 12 assumes the latent is uniform within each bin, an upper bound; measured on the
    # anchored grades it is about half that (.0025 against .0052 at 5 categories; independent review, 26 Nov)
    return x, {"scheme": scheme, "sd_assess": sA, "sd_grader": sG, "quant_var": step * step / 12.0, "true": q,
               "assessed": qa, "level": level, "wrong_mean": float(x[~y].mean()) if (~y).any() else WRONG_Q,
                   "right_mean": float(x[y].mean()) if y.any() else 1.0}


def grade_log(log: dict, rng, eta=None):
    """A world.logs() dict with "correct" replaced by the graded evidence (float in [0, 1]) and the world's own
    outcome kept as "correct_true". SCHEME "off": the same dict object, unchanged, and no draw from rng."""
    _check()
    if SCHEME == "off":
        return log
    out = dict(log)
    if GRADE_MODEL == "irt":   # row 427: graded from the state margin; needs eta (the world's log does not carry it)
        if eta is None:
            raise ValueError("GRADE_MODEL irt needs eta, the answer's state margin")
        x, info = respond(eta, rng)
    else:
        x, info = grade(log["correct"], rng, eta)
    out["correct_true"] = np.asarray(log["correct"])
    out["correct"] = x
    grade_log.last = info
    return out


# ---------------------------------------------------------------- E3's evidence weight
def evidence_weight(info: dict):
    """(eps0, eps1, var, floor, ceil) for e3_core.set_grading from a grade() info dict: binary, the combined symmetric flip (a
    channel on E3's response probability); categorical and partial, the variance the assessment and grader errors and
    the cut add to the [0, 1] grade (clipping ignored). off: (0, 0, 0), E3 unchanged."""
    s = info.get("scheme", "off")
    if s == "off":
        return 0.0, 0.0, 0.0, 0.0, 1.0
    if s == "binary":
        return info["eps"], info["eps"], 0.0, 0.0, 1.0
    # a wrong answer's grade is not 0: its mean is the floor E3's expected grade starts from (independent review)
    floor = info.get("wrong_mean", WRONG_Q)
    ceil = info.get("right_mean", 1.0)
    if ceil <= floor:   # grades no better for right than wrong answers: no signal to map onto
        ceil = min(1.0, floor + 1e-6)
    return 0.0, 0.0, info["sd_assess"] ** 2 + info["sd_grader"] ** 2 + info["quant_var"], floor, ceil


def install_e3(info: dict):
    """Give E3 the evidence weight this grading implies (e3_core.set_grading)."""
    import e3_core
    e3_core.set_grading(*evidence_weight(info))


# ---------------------------------------------------------------- row 427: graded responses from the state (irt mode)
# respond(eta) draws each scheme's grade from the same model E3 reads it with (e3_core.grade_lik), so that the
# observation and evaluation mechanisms share one likelihood per scheme. eta is the answer's state margin a (s - b).
# The response's own noise is logistic (the 2PL's); assessment error is a normal shift of the answer's latent,
# shared by every grader and every criterion of that answer; grader error is a normal shift per grading (per criterion
# for partial credit), or for binary a flip of the reported right/wrong. Reliabilities are set as in the anchored mode
# (two forms share the response and differ in the assessment draw; two graders share the assessed response), and the
# latent SDs that achieve them are solved on the batch with a fixed-seed solver stream, then handed to E3.

def cut_points(cats=None, step=None):
    """The categorical scheme's cut points on the latent, low to high: the top cut at 0 (the top category is the
    answer a right/wrong scheme would score right), the others CAT_STEP apart below it."""
    cats = CATS if cats is None else cats
    step = CAT_STEP if step is None else step
    return -step * np.arange(cats - 2, -1, -1, dtype=float)


def _sigmoid(z):
    return 0.5 * (1.0 + np.tanh(0.5 * z))


def _irt_draw(eta, scheme, sA, sG, z, bias=0.0):
    """One grading of the answers from fixed standard draws z (dict): returns (reported on [0, 1], level or None,
    assessed). z["e"]: the response's logistic noise ((n,) or (n, POINTS)); z["A"]: assessment N(0,1) (n,);
    z["G"]: grader N(0,1) ((n,) or (n, POINTS)); scalar adds z["R"], the response's own score spread."""
    if scheme == "categorical":
        ra = eta + z["e"] + sA * z["A"]
        obs = ra + bias + sG * z["G"]
        lev = (obs[:, None] > cut_points()[None, :]).sum(1)
        return lev / (CATS - 1), lev, ra
    if scheme == "partial":
        ra = eta[:, None] + z["e"] + sA * z["A"][:, None]
        obs = ra + bias + sG * z["G"]
        pts = (obs > 0).sum(1)
        return pts / POINTS, pts, ra
    if scheme == "scalar":
        sa = _sigmoid(eta + sA * z["A"]) + SCALAR_SD0 * z["R"]
        obs = np.clip(sa + bias + sG * z["G"], 0.0, 1.0)
        return obs, None, sa
    raise ValueError(scheme)


def _std_draws(r, n, scheme):
    m = POINTS if scheme == "partial" else None
    shape = (n, m) if m else (n,)
    u = np.clip(r.random(shape), 1e-12, 1 - 1e-12)
    return {"e": np.log(u / (1 - u)), "A": r.standard_normal(n), "G": r.standard_normal(shape),
            "R": r.standard_normal(n)}


def _agreement(scheme, x1, l1, x2, l2):
    if scheme == "scalar":
        return float(np.corrcoef(x1, x2)[0, 1])
    return qwk(l1, l2, CATS if scheme == "categorical" else POINTS + 1)


def _bisect(f, target, hi=1.0):
    """The SD at which agreement f(sd), falling in sd, equals target."""
    lo = 0.0
    while f(hi) > target and hi < 1e3:
        hi *= 2
    for _ in range(50):
        mid = (lo + hi) / 2
        if f(mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def irt_noise(eta, scheme):
    """The latent assessment SD (and grader SD, or flip rate for binary) that give ASSESS_REL and GRADER_REL on this
    batch of margins; fixed-seed solver stream, at most SOLVE_N rows."""
    r = np.random.default_rng(SOLVE_SEED)
    eta = np.asarray(eta, float)
    if len(eta) > SOLVE_N:
        eta = eta[r.choice(len(eta), SOLVE_N, replace=False)]
    n = len(eta)
    if scheme == "binary":
        u = np.clip(r.random(n), 1e-12, 1 - 1e-12)
        resp = eta + np.log(u / (1 - u))
        zA1, zA2 = r.standard_normal(n), r.standard_normal(n)
        sA = 0.0 if ASSESS_REL >= 1 else _bisect(
            lambda sd: cohen_kappa(resp + sd * zA1 > 0, resp + sd * zA2 > 0), ASSESS_REL)
        prev = float((resp + sA * zA1 > 0).mean())
        return sA, flip_for(GRADER_REL, prev)
    z1, z2 = _std_draws(r, n, scheme), _std_draws(r, n, scheme)
    shared = dict(z1)
    if ASSESS_REL >= 1:
        sA = 0.0
    else:
        def fa(sd):
            zb = dict(z1, A=z2["A"])
            x1, l1, _ = _irt_draw(eta, scheme, sd, 0.0, z1)
            x2, l2, _ = _irt_draw(eta, scheme, sd, 0.0, zb)
            return _agreement(scheme, x1, l1, x2, l2)
        sA = _bisect(fa, ASSESS_REL)
    if scheme == "scalar" and GRADER_SD > 0:
        return sA, GRADER_SD
    if GRADER_REL >= 1:
        return sA, 0.0
    def fg(sd):
        zb = dict(shared, G=z2["G"])
        x1, l1, _ = _irt_draw(eta, scheme, sA, sd, shared)
        x2, l2, _ = _irt_draw(eta, scheme, sA, sd, zb)
        return _agreement(scheme, x1, l1, x2, l2)
    return sA, _bisect(fg, GRADER_REL, hi=0.1 if scheme == "scalar" else 1.0)


def respond(eta, rng, scheme=None, noise=None, draws=None):
    """The graded evidence for answers with state margins eta (irt mode): (x on [0, 1], info). info carries the
    scheme's likelihood parameters for E3 (install_e3_lik). noise=(sA, sG) skips the solve; draws=(dict of standard
    draws) replays a response (replicate forms or graders are made by swapping the "A" or "G" draws)."""
    _check()
    scheme = SCHEME if scheme is None else scheme
    eta = np.asarray(eta, float)
    n = len(eta)
    if scheme == "off":
        raise ValueError("respond needs a scheme")
    sA, sG = irt_noise(eta, scheme) if noise is None else noise
    info = {"scheme": scheme, "model": "irt", "sd_assess": float(sA)}
    if scheme == "binary":
        z = draws if draws is not None else {"e": None, "A": rng.standard_normal(n), "F": rng.random(n)}
        if z.get("e") is None:
            u = np.clip(rng.random(n), 1e-12, 1 - 1e-12)
            z = dict(z, e=np.log(u / (1 - u)))
        ya = eta + z["e"] + sA * z["A"] > 0
        x = ya ^ (z["F"] < sG)
        info.update(eps_grader=float(sG), assessed=ya.astype(float), draws=z)
        return x.astype(float), info
    z = draws if draws is not None else _std_draws(rng, n, scheme)
    sd_score = 1.0
    if scheme == "scalar":
        sd_score = float(_sigmoid(eta).std()) or 1.0
    bias = GRADER_BIAS * sd_score
    x, lev, ra = _irt_draw(eta, scheme, sA, sG, z, bias)
    info.update(sd_grader=float(sG), level=lev, assessed=ra, draws=z, cats=CATS, cat_step=CAT_STEP, points=POINTS,
                sd0=SCALAR_SD0, bias=float(bias))
    return x, info


def lik_params(info: dict) -> dict:
    """E3's likelihood parameters (e3_core.set_grading_lik) from a respond() info dict."""
    s = info["scheme"]
    if s == "binary":
        return {"scheme": s, "sd_assess": info["sd_assess"], "eps0": info["eps_grader"], "eps1": info["eps_grader"]}
    out = {"scheme": s, "sd_assess": info["sd_assess"], "sd_grader": info["sd_grader"]}
    if info.get("bias"):
        out["bias"] = info["bias"]     # the grader's severity, which respond() drew with (independent review, 26 Nov)
    if s == "categorical":
        out.update(cats=info["cats"], cat_step=info["cat_step"])
    elif s == "partial":
        out.update(points=info["points"])
    elif s == "scalar":
        out.update(sd0=info["sd0"])
    return out


def install_e3_lik(info: dict, ignore_noise=False):
    """Give E3 this scheme's likelihood with the noise respond() used (ignore_noise: the same likelihood with the
    assessment and grader noise set to zero, the arm that reads the scheme right but trusts every grade)."""
    import e3_core
    p = lik_params(info)
    if ignore_noise:
        p = {k: (0.0 if k in ("sd_assess", "sd_grader", "eps0", "eps1") else v) for k, v in p.items()}
    e3_core.set_grading_lik(**p)
