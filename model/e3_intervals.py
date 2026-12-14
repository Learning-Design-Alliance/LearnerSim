"""E3's interval layer for a learner's weeks-out accuracy: INFL, an adaptive additive inflation estimated from E3's own
forecast errors (the e3-assimilation dispersion study, read once 14 Dec 2026, verdict ADOPT-INFL). Off by default.

WHAT IT IS. E3 forecasts each answer as independent given its state. For a learner's accuracy x = y / n over n answers
after a long gap (>= LONG_GAP_DAYS since the learner's previous answer on the component), with pbar = sum p / n the
mean of E3's forecasts, E3's own (RAW) interval is the independence interval

    v = pbar (1 - pbar) / n,                     RAW   pbar +- z sqrt(v),                       clipped to [0, 1]

and INFL adds the error a learner's answers share, tau2 on the logit scale (by the delta method):

    INFL  pbar +- z sqrt(v + (pbar (1 - pbar))^2 tau2),   tau2 >= 0 (a negative estimate is floored at 0).

tau2 is estimated from the innovations (y - p) / n of learners whose outcomes are known (shared_tau2):

    tau2_l = (e^2 - v) / (pbar (1 - pbar))^2,  e = (y - p) / n;   tau2 = max(mean over learners with n >= N_MIN, 0)

and in the study it was cross-fitted (crossfit_tau2: each fold's tau2 from the other folds), so no learner's own outcome
set its interval. The inflation factor (INFL half-width / RAW half-width) is sqrt(1 + n pbar (1 - pbar) tau2) >= 1.
It is a layer on E3's forecasts only: E3's state update, its forecasts and every other output are unchanged (this
module imports nothing of the estimator, and the point forecast pbar is the same with or without it).

CONSTANTS. model/e3_infl.json, every value copied by script from the study's registered constants and its reading
(alpha .10, z, N_MIN 5, the pbar clip, the long-gap edge, and the per-corpus tau2 read on E3 as flown, the GAP arm);
none is typed here. TAU2 holds the per-corpus point estimates over all five folds; a new corpus or a simulated one
estimates its own with shared_tau2 on held-out learners.

THE SWITCH. INFL = 0 (off): accuracy_interval returns RAW whatever tau2 is passed, so every output is as before. A new
switch merges off (CONTRIBUTING.md) and joins the release base only through the monthly validation. On (INFL = 1, or
accuracy_interval(..., infl=True)) it needs a tau2: a corpus's from TAU2, or one estimated by shared_tau2.

INVARIANTS (checks/test_e3_infl.py, Hypothesis): FACTOR >= 1; NESTS (RAW inside INFL, and INFL monotone in tau2);
POINT (pbar unchanged); RAW-AT-ZERO (tau2 0, a negative tau2, or the switch off gives RAW bit for bit); BOUNDS
(0 <= lo <= pbar <= hi <= 1); ESTIMATOR (shared_tau2 >= 0, invariant to learner order, recovers a planted tau2); and
REPRODUCES (the study's interval scores, coverages and IS(RAW) - IS(INFL) on assist17 and bridge06 from its input
aggregates, where those are available: they derive from licensed corpora and never enter this repository).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CONST_FILE = HERE / "e3_infl.json"
CONST = json.loads(CONST_FILE.read_text())

INFL = 0                                  # the switch: 0 off (RAW intervals, the current behaviour), 1 on
ALPHA = CONST["alpha"]                    # the intervals are 1 - ALPHA (90%)
Z = CONST["z"]                            # the two-sided normal quantile at 1 - ALPHA / 2
N_MIN = CONST["n_min"]                    # learners with fewer answers in the stratum do not enter shared_tau2
PBAR_CLIP = CONST["pbar_clip"]            # pbar is clipped to [PBAR_CLIP, 1 - PBAR_CLIP] before v is formed
LONG_GAP_DAYS = CONST["long_gap_days"]    # the weeks-out stratum: gap since the previous answer on the component
TAU2 = {c: d["tau2"] for c, d in CONST["corpora"].items()}   # per corpus, E3 as flown (GAP arm), all folds


def parts(p_sum, n, y=None):
    """pbar (clipped), v = pbar (1 - pbar) / n, and with outcomes y the residual e = (y - p) / n and accuracy y / n."""
    n = np.asarray(n, float)
    p_sum = np.asarray(p_sum, float)
    pb = np.clip(p_sum / n, PBAR_CLIP, 1 - PBAR_CLIP)
    v = pb * (1 - pb) / n
    if y is None:
        return pb, v
    y = np.asarray(y, float)
    return pb, v, (y - p_sum) / n, y / n


def tau2_learner(p_sum, n, y):
    """Each learner's shared-error estimate (e^2 - v) / (pbar (1 - pbar))^2 (unbiased for the logit-scale shared
    variance under the delta method; negative values are kept so the mean is unbiased)."""
    pb, v, e, _ = parts(p_sum, n, y)
    return (e * e - v) / (pb * (1 - pb)) ** 2


def shared_tau2(p_sum, n, y, n_min=None):
    """INFL's estimate from E3's innovations: the mean of tau2_learner over learners with n >= n_min, floored at 0."""
    n = np.asarray(n, float)
    k = n >= (N_MIN if n_min is None else n_min)
    if not k.any():
        return 0.0
    t = tau2_learner(np.asarray(p_sum, float)[k], n[k], np.asarray(y, float)[k])
    return max(float(np.mean(t)), 0.0)


def crossfit_tau2(p_sum, n, y, fold):
    """{fold: tau2 from the other folds' learners} (the study's cross-fitting; learners already restricted to n >= N_MIN
    by the caller, as the study's loader did)."""
    fold = np.asarray(fold)
    t = tau2_learner(p_sum, n, y)
    return {f: max(float(np.mean(t[fold != f])), 0.0) for f in np.unique(fold).tolist()}


def half_width(pb, v, tau2=0.0, z=None):
    """z sqrt(v + (pbar (1 - pbar))^2 tau2), tau2 floored at 0; at tau2 0 it is z sqrt(v) bit for bit."""
    t = max(float(tau2), 0.0)
    return (Z if z is None else z) * np.sqrt(v + (pb * (1 - pb)) ** 2 * t)


def inflation_factor(p_sum, n, tau2):
    """INFL's half-width over RAW's: sqrt(1 + n pbar (1 - pbar) tau2) >= 1."""
    pb, v = parts(p_sum, n)
    return half_width(pb, v, tau2) / half_width(pb, v, 0.0)


def accuracy_interval(p_sum, n, tau2=None, infl=None, z=None):
    """(pbar, lo, hi) for a learner's observed accuracy over n answers whose E3 forecasts sum to p_sum.

    infl None reads the module switch INFL. Off, the interval is RAW and tau2 is ignored. On, tau2 is required: a
    corpus's TAU2 entry or a shared_tau2 estimate (a negative value is floored at 0)."""
    on = INFL if infl is None else infl
    pb, v = parts(p_sum, n)
    if on:
        if tau2 is None:
            raise ValueError("INFL is on: pass tau2 (TAU2[corpus], or shared_tau2 on held-out learners)")
        w = half_width(pb, v, tau2, z)
    else:
        w = half_width(pb, v, 0.0, z)
    return pb, np.clip(pb - w, 0, 1), np.clip(pb + w, 0, 1)


def interval_score(lo, hi, x, alpha=None):
    """Gneiting & Raftery (2007) interval score: (hi - lo) + (2 / alpha) ((lo - x)+ + (x - hi)+); lower is better."""
    a = ALPHA if alpha is None else alpha
    return (hi - lo) + (2 / a) * np.maximum(lo - x, 0) + (2 / a) * np.maximum(x - hi, 0)


def crossfit_intervals(p_sum, n, y, fold):
    """The study's RAW and INFL intervals for each learner (n >= N_MIN), INFL's tau2 cross-fitted over folds.
    Returns ({"RAW": (lo, hi), "INFL": (lo, hi)}, x)."""
    p_sum, n, y, fold = (np.asarray(a) for a in (p_sum, n, y, fold))
    pb, v, _, x = parts(p_sum, n, y)
    th = crossfit_tau2(p_sum, n, y, fold)
    res = {k: (np.empty(len(pb)), np.empty(len(pb))) for k in ("RAW", "INFL")}
    for f, t in th.items():
        te = fold == f
        for a, tt in (("RAW", 0.0), ("INFL", t)):
            w = half_width(pb[te], v[te], tt)
            res[a][0][te] = np.clip(pb[te] - w, 0, 1)
            res[a][1][te] = np.clip(pb[te] + w, 0, 1)
    return res, x
