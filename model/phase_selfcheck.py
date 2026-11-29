"""
Phase self-check: does the whole-model simulator (world.py) produce phase-like (catastrophe) behaviour in
individual learners, or is it effectively smooth? (Pre-registered 2026-11-10, before any world or floor run.)

Why. Most targets are means, correlations and effect sizes; averaging individual jumps at different times gives a
smooth mean curve, so those targets cannot tell stagewise from smooth change. Whether the model itself is stagewise
at the learner level decides whether distributional targets, a bimodal-persistence check and a stage-model rival are
worth building. Catastrophe flags: van der Maas & Molenaar 1992 (Psychological Review 99, 395-417, Table 1) and 1996
(chapter, Experiment 2); Hosenfeld, van der Maas & van den Boom 1997 (JECP 64, 367-395). No corpus is read. No
held-out target statistic is computed: nothing here is aligned on chunk formation (chunk_day / pK), no composite
item is scored, and P10's harness functions are not called. Only component-level trajectory statistics are defined.

AMENDMENT 1 (2026-11-10, before any floor or world run; from the cross-family review
reviews/2026-11-10-adversary-phase-selfcheck.md, openai/gpt-6-sol). Where it conflicts with the text above, this wins.
 A1.1 Lesson-day step (review 1). Instruction-triggered splits are no longer excluded by definition. New secondary
      latent flag F0 "lesson split": BC with the KDE gate of the lesson-day step s_1 - s_0 across learners; high fires.
      Floor: alternative class where a share pi of learners get 1/8 of the lesson step (an all-or-none encoding), the
      rest as the smooth classes. F1-F6 still exclude the lesson day.
 A1.2 F1 (review 2: cancellation in the net rise). J = largest daily rise / sum of the positive daily rises over
      t = 2..45; a trajectory is kept when that sum is >= 0.05. Observed J_obs likewise uses the sum of positive
      week-to-week rises (>= 0.15).
 A1.3 F3 (review 2: the max over times depends on the times chosen). I = mean, not max, over the listed times.
 A1.4 F2, F6 (review 2: two smooth subgroups give two modes). A third smooth null, Smooth-H (half the learners at
      k = 0.02, half at k = 0.12, otherwise Smooth-A), is run and its firing rate is reported for every detector; it
      does not set thresholds. Verdict rule tightened: STAGEWISE now requires the latent jump F1 (USED and firing) plus
      >= 1 other USED latent flag (primary or secondary, F0 included) firing. Bimodality or inaccessibility without a
      jump is MIXED at most.
 A1.5 Class R (review 3). Observed thresholds stay calibrated on the linear readout; each observed detector also
      reports the threshold it would need to stay quiet on class R and whether the world exceeds that ("beyond
      readout"). READOUT-ONLY STEPS still needs the known0 check to name the readout.
 A1.6 F4 observed (review 3: filling empty days). A window is kept only when >= 6 of its 7 days have an attempt;
      the one empty day takes the mean of its two neighbours (or the one neighbour at an end). No window-mean fill.
 A1.7 F5 (review 2-3: history confounded). Renamed "path dependence"; it compares relearning with first learning
      at matched x and cannot identify bistability: summer, elapsed time, capacity growth and the review schedule
      differ between phases. Reported as a co-occurring flag only; the verdict string never calls it hysteresis.
 A1.8 R (review 3). Calibration uses 200 null replicates per shape (99th percentile from 200); fresh FPR sets and
      power sets stay at 100.
 A1.9 Ablations (review 3). A switch whose removal stops the flags is reported as "switch-dependent", not as the
      cause: it also changes the histories.
 AMENDMENT 2 (same day, before any run; fixes taken from the amendment's own cross-family review,
 reviews/2026-11-10-adversary-phase-selfcheck-amendment1.md):
 A2.1 Smooth-H sets thresholds: the null for every threshold is the most extreme of Smooth-A, Smooth-B and Smooth-H,
      and USED needs FPR <= 0.05 on all three.
 A2.2 F4 observed: a window is kept only when all 7 of its days have an attempt; nothing is interpolated. The share of
      crossings kept is reported.
 A2.3 Separability is a prerequisite to the verdict. The whole flag-and-verdict pipeline (thresholds, the 6-of-12
      and 4-of-5 rules, the verdict rule) is run on 20 synthetic models per rival class, each 5 seeds x 12 components
      x 500 learners at the matched noise: Smooth-A, Smooth-B, Smooth-H, class R (smooth latent, threshold readout),
      lesson split (pi 0.5), stagewise (pi 0.5, linear readout) and stagewise (pi 0.5, threshold readout). STAGEWISE
      may be issued only if the pipeline returns STAGEWISE for <= 1 of 20 models in every smooth class (A, B, H, R,
      lesson split) and for >= 16 of 20 in both stagewise classes; otherwise a world that meets the STAGEWISE rule is
      reported "MIXED (STAGEWISE not separable at this design)". SMOOTH is issued plain only if the pipeline returns
      SMOOTH for <= 4 of 20 stagewise models (each class); otherwise "SMOOTH (low power)". The pipeline's verdict
      distribution for every class is reported (e.g. how often class R reads READOUT-ONLY STEPS).
 A2.4 F5 (path dependence) no longer counts toward STAGEWISE (it is confounded with history, A1.7); reported only.
 Multiplicity: each component-level threshold is a 99th (1st) percentile; a seed needs 6 of 12 components and the
 model 4 of 5 seeds, and A2.3 measures the resulting false-verdict rate directly.
 Not taken, with reasons: an external corpus test (review 4) is a later study, not a self-check of the simulator;
 an abrupt strategy change at constant theta/L (review 1) lives in the chunk route, whose statistics are held out
 (P10), so it is listed as outside this check's reach.

UNITS
- A trajectory is one learner x one followed component. Followed components: positions q = 0, 1, 2 of each of the
  four taught domains (12 per learner; q = 1 carries a misconception fragment, q = 0 and 2 do not). They are
  introduced on school days 0, 45, 90 (d0 = 45 q), practised as the newest component for 45 days, reviewed after, cut
  off by the 84-day summer (school day 180), and reviewed in year 2 (days 180-359).
- Latent state: x = theta / L for the component (L = w.limit()), recorded before school day 0 and after every school
  day. For a component with lesson day d0, s_t = x before day d0 + t (t = 0: before the lesson; t = 1: after the
  lesson day, which includes the lesson and that day's practice; t = 2..45: after each later day of the newest period).
  The first-learning window W1 is t = 0..45.
- Observed state: every short-item attempt on a followed component (recorded by a wrapper round world.attempt that
  reads theta and L before and after the call and the returned correctness; it draws nothing and changes nothing).
  Day i = 0..44 of W1 is school day d0 + i. Weekly accuracy: week j = days 5j..5j+4 (9 weeks). Composite items are
  not used.
- The lesson-day step s_1 - s_0 is a jump at a time the schedule fixes for every learner (an input step, not a
  transition). It is excluded from every flag below and reported separately as "instructional step" (its share of the
  W1 change and the bimodality of its size across learners).

FLAGS (each computed on the latent s and on the observed scores; per component, on the 500 trajectories)
Primary (decide the verdict):
 F1 Sudden jump. Latent: J = max_{t=2..45} (s_t - s_{t-1}) / (s_45 - s_1), trajectories with s_45 - s_1 >= 0.05;
    statistic = share of trajectories with J >= 0.4 (signed: the largest rise relative to the net rise; high fires).
    Observed: weekly accuracy y_j (weeks with >= 3 attempts), J_obs = max_j (y_j - y_{j-1}) over consecutive available
    weeks / (mean(y_7, y_8) - mean(y_0, y_1)), trajectories with denominator >= 0.15; statistic = share with
    J_obs >= 0.6. High fires.
 F2 Bimodality across learners at fixed times. Latent: s_t at t in {1, 5, 10, 20, 30, 45}; observed: accuracy over
    days t-1..t+3 (>= 3 attempts) at the same t (t = 45 uses days 40-44). At each time Sarle's bimodality coefficient
    BC = (g^2 + 1) / (k + 3(n-1)^2 / ((n-2)(n-3))) (g, k bias-corrected skewness and excess kurtosis), counted only
    when a Gaussian KDE at Silverman's bandwidth has >= 2 modes each >= 10% of the highest (else 0). Statistic = max
    over times. High fires. (Hartigan's dip is not installed; BC with the KDE gate replaces it.)
 F3 Inaccessibility. Normalised progress z_t = (s_t - s_1) / (s_45 - s_1) (same exclusion as F1); statistic I = max
    over t in {5, 10, 20, 30} of the share of trajectories with 1/3 <= z_t <= 2/3. Observed: z on weekly accuracy,
    start mean(y_0, y_1), end mean(y_7, y_8), at weeks {1, 2, 4, 6}. Low fires.
Secondary (reported as co-occurring flags; they name and qualify, they do not by themselves make a verdict):
 F4a Anomalous variance and F4b critical slowing down, aligned on each trajectory's latent transition day
    t_c = first t >= 2 with z_t >= 0.5, kept when 10 <= t_c <= 37. Windows: pre = t_c-8..t_c-2, post = t_c+1..t_c+7
    (the crossing step itself is in neither). Latent: residuals of s about a least-squares line in each window;
    F4a = median log(var_pre / var_post), F4b = median (lag-1 autocorrelation pre - post). Observed: daily accuracy on
    the same days (a day with no attempt takes its window's mean); F4a, F4b the same statistics. High fires. (Aligned
    on a component crossing known to the harness, not on chunk formation.)
 F5 Hysteresis, from the world's own removal-and-restoration: practice of a component stops (review only after its
    45 days, then the summer: 84 calendar days with no practice) and is restored by year-2 review. Per short-item
    attempt: x before, latent gain (theta_after - theta_before) / L_before, correctness. First learning = days d0..179;
    relearning = days 180..359. Ten equal-count bins of first-learning x inside the overlap of the two phases' x
    ranges; bins with >= 30 attempts in each phase. H_lat = mean over bins (weights: the smaller count) of
    log(mean gain relearning / mean gain first); H_obs = the same with accuracy differences (relearning - first).
    95% interval: 200 bootstraps over learners. Fires: |H_lat| >= log 1.25, or |H_obs| >= 0.05, with the interval
    excluding 0. Fewer than 3 usable bins: UNANSWERABLE (positivity), not null.
 F6 Divergence. Learners split into quintiles of the pre-lesson state s_0; outcome s_45 (latent) or accuracy on days
    35-44 (observed, >= 4 attempts). Statistic = number of the 5 strata bimodal by F2's rule (BC > 5/9 with the KDE
    gate). High fires.

DETECTION FLOOR (synthetic generator in this file; imports nothing from world.py)
- Trajectories of 46 points as s above. s_0 ~ U(0.05, 0.35); lesson step s_1 = s_0 + gL (1 - s_0), gL ~ U(0.1, 0.4)
  (in every class, so every detector is tested with the excluded lesson step present). Daily increments carry
  multiplicative lognormal noise with coefficient of variation cv (mean 1).
  - Smooth-A (attempt-driven approach): increment k_i (1 - s_{t-1}) m_t, k_i lognormal(log 0.05, 0.6).
  - Smooth-B (logistic): increments of a logistic with amplitude U(0.2, 0.6) of the remaining range, midpoint
    U(2, 44), scale U(4, 12) days, times m_t.
  - Stagewise: drift 0.005 (1 - s) m_t, plus at t* ~ U(10, 37) a one-day step of U(0.25, 0.5) (1 - s); in the 7 days
    before t* the log-noise SD is tripled and AR(1) with phi 0.7 (variance rise and slowing before the step).
  - Divergence class: as stagewise, but the step happens by t = 45 only if s_0 + N(0, 0.03) > 0.2 (else drift only).
  Mixtures: stagewise share pi in {0.2, 0.5, 1.0} with Smooth-A as the rest.
- Readouts (observed): attempts per day Poisson(lambda); p = 0.25 + 0.7 s (linear readout, class S) or the threshold
  readout p = kn 0.95 + (1 - kn)(0.2 + 0.6 s), kn = 1 / (1 + exp(-12 (s - 0.75))) (class R: smooth latent, step-like
  readout; the world's known state is sigmoid(KN_K (x - AUTOMATED)) with KN_K 12, AUTOMATED 0.75).
- Hysteresis generator: Smooth-A first learning (45 days, Poisson(lambda) attempts, per-attempt gain
  0.04 r_i (1 - x) m, r_i lognormal(0, 0.5)), summer decay of the gain above s_0 by 0.7, relearning 180 days of
  Poisson(0.3) attempts. Null: the same gain law and readout in both phases. Effect: relearning gain x 1.5 (latent),
  accuracy + 0.08 (observed).
- Calibration and power. R = 100 replicate populations of n = 500 per class (the world's per-component n). Each
  detector's threshold = the 99th (1st for F3) percentile of its statistic over the smooth null replicates, taking
  the more extreme of Smooth-A and Smooth-B (observed: linear readout S on both shapes), and never laxer than the
  fixed values above (F1 latent 0.10 share, F1 observed 0.10, F2 5/9, F6 1 stratum). FPR = share of a fresh set of
  100 smooth replicates (each shape) beyond the threshold; power = share of stagewise replicates beyond it at each pi
  (divergence class for F6; savings effect for F5). A detector is USED only if power >= 0.80 at pi = 0.5 and FPR <=
  0.05 on both smooth shapes; otherwise it is reported as FAILED and not used. Power at pi = 0.2 and the class-R
  firing rate (readout steps from a smooth latent) are reported.
- Order: (1) the floor on a grid cv in {0.25, 0.5, 1, 2}, lambda in {1, 2.5}, before any world run (floor-grid.json);
  (2) the world (base, seeds 0-4); (3) noise matching: the world's latent noise summary (median over trajectories of
  sd / mean of the daily increments s_t - s_{t-1}, t = 2..45) is matched to the cv whose Smooth-A summary is closest
  (log scale, cv grid 0.1-8, 15 log-spaced points), and lambda to the world's median W1 attempts per day per
  trajectory; (4) the floor re-run at the matched (cv, lambda) (floor-matched.json). The matched floor's thresholds
  and USED/FAILED status are the ones applied to the world.

DECISION
- A flag fires for a seed when it fires on >= 6 of the 12 followed components; it fires for the model when it fires
  on >= 4 of 5 seeds; it is inconsistent when it fires on 2-3 seeds.
- Verdict strings (fixed now):
  - INSTRUMENT FAILED: no latent primary detector is USED at the matched floor, or two or more base seeds fail to run.
  - STAGEWISE (<mechanism>): >= 2 USED latent primary flags fire for the model (or, if only one latent primary is
    USED, it fires together with >= 1 USED latent secondary flag). The co-occurring secondary flags are listed.
  - MIXED: exactly one USED latent primary flag fires for the model (and the STAGEWISE exception does not apply), or
    any USED latent primary flag is inconsistent.
  - READOUT-ONLY STEPS: no USED latent primary flag fires or is inconsistent, and >= 1 USED observed primary flag
    fires for the model.
  - SMOOTH: no USED latent and no USED observed primary flag fires or is inconsistent.
- Mechanism (STAGEWISE or MIXED): on seeds 0-2, one switch at a time, existing constants only: Q_RUN = 0 (error-run
  quitting off), MIS_PREV = 0 (no misconception fragments, so no hybrids), FLOOR_FRAC = 1 (forgetting off: the floor
  is the peak), and ENC_FLOOR = 1 (every lesson encoded; added because the lesson's encode-or-not draw is the one
  binary event in first learning). A mechanism is located when, with it off, every latent flag that fired stops
  firing on >= 2 of 3 seeds. None located: "STAGEWISE (mechanism not located among ...)".
- READOUT-ONLY STEPS is checked by USE_KNOWN = 0 (the known-state readout off) on seeds 0-2: the readout is located
  if the observed primary flags that fired stop firing on >= 2 of 3 seeds.
- A verdict built on an unsigned comparison is not one: F1, F2, F4, F6 fire high, F3 low; H is signed and reported
  with its sign.

SETTINGS. world.py at its defaults (no OVERRIDE), N_LEARNERS = 500, seeds 0-4 (spent seeds only), 360 school days
(two school years with the summer between). Floor RNG: numpy SeedSequence(4) and its spawns. One core, nice 19,
OMP/BLAS threads 1.

BUDGET. Floor grid: under 20 min. World: 5 base runs, then at most 12 ablation runs (4 switches x 3 seeds), each
expected 2-5 min at N 500; matched floor under 10 min; the A2.3 pipeline check under 40 min. Hard cap 3 h wall in total; at the cap the run stops and the
verdict is written from the completed seeds, marked PARTIAL. No re-run is chosen by its value.

FILES. Per-run arrays in out/phase-selfcheck/runs/ (gitignored); aggregates out/phase-selfcheck/floor-grid.json,
floor-matched.json, RESULT.json.

    nice -n 19 python3 phase_selfcheck.py floor            # grid floor
    nice -n 19 python3 phase_selfcheck.py world --seed 0 [--arm base|q_run0|mis0|forget0|enc1|known0]
    nice -n 19 python3 phase_selfcheck.py analyse          # noise match, matched floor, flags, verdict
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
from scipy import stats as sst

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "phase-selfcheck"
RUNS = OUT / "runs"
T = 46            # s_0..s_45
NDAY = 45         # observed days 0..44
N = 500
R = 100
R_CAL = 200
QS = (0, 1, 2)
TIMES_BIM = (1, 5, 10, 20, 30, 45)
TIMES_INACC = (5, 10, 20, 30)
WEEKS_INACC = (1, 2, 4, 6)
FIXED = {"jump_lat": 0.10, "jump_obs": 0.10, "bimod": 5 / 9, "diverge": 1.0}
ARMS = {"base": {}, "q_run0": {"Q_RUN": 0.0}, "mis0": {"MIS_PREV": 0.0}, "forget0": {"FLOOR_FRAC": 1.0},
        "enc1": {"ENC_FLOOR": 1.0}, "known0": {"USE_KNOWN": 0}}


# ------------------------------------------------------------------ detectors (shared by floor and world)

def sarle_bc(v):
    v = v[np.isfinite(v)]
    n = len(v)
    if n < 20 or np.std(v) < 1e-9:
        return 0.0
    g = sst.skew(v, bias=False)
    k = sst.kurtosis(v, bias=False)
    return float((g ** 2 + 1) / (k + 3 * (n - 1) ** 2 / ((n - 2) * (n - 3))))


def kde_modes(v, grid=256, rel=0.10):
    v = v[np.isfinite(v)]
    if len(v) < 20 or np.std(v) < 1e-9:
        return 1
    h = 1.06 * np.std(v) * len(v) ** -0.2
    xs = np.linspace(v.min() - h, v.max() + h, grid)
    d = np.exp(-0.5 * ((xs[:, None] - v[None, :]) / h) ** 2).sum(1)
    pk = np.flatnonzero((d[1:-1] > d[:-2]) & (d[1:-1] >= d[2:])) + 1
    return int((d[pk] >= rel * d.max()).sum())


def bimodal_bc(v):
    bc = sarle_bc(v)
    return bc if kde_modes(v) >= 2 else 0.0


def lat_progress(S):
    den = S[:, 45] - S[:, 1]
    ok = den >= 0.05
    z = (S - S[:, [1]]) / np.where(ok, den, 1.0)[:, None]
    return z, ok, den


def lat_jump(S):
    inc = np.diff(S[:, 1:], axis=1)
    pos = np.clip(inc, 0, None).sum(1)
    ok = pos >= 0.05
    if ok.sum() < 20:
        return np.nan
    J = inc[ok].max(1) / pos[ok]
    return float((J >= 0.4).mean())


def lat_bimod(S):
    return float(max(bimodal_bc(S[:, t]) for t in TIMES_BIM))


def lat_inacc(S):
    z, ok, _ = lat_progress(S)
    if ok.sum() < 20:
        return np.nan
    return float(np.mean([((z[ok, t] >= 1 / 3) & (z[ok, t] <= 2 / 3)).mean() for t in TIMES_INACC]))


def crossing(S):
    z, ok, _ = lat_progress(S)
    above = (z[:, 2:] >= 0.5)
    tc = np.where(above.any(1), above.argmax(1) + 2, -1)
    keep = ok & (tc >= 10) & (tc <= 37)
    return tc, keep


def _resid_stats(Y):
    """Y (m, 7): residual variance about a line and lag-1 autocorrelation of the residuals, per row."""
    x = np.arange(Y.shape[1]) - (Y.shape[1] - 1) / 2
    b = (Y * x).sum(1) / (x ** 2).sum()
    r = Y - Y.mean(1, keepdims=True) - b[:, None] * x
    var = r.var(1)
    num = (r[:, 1:] * r[:, :-1]).sum(1)
    den = (r ** 2).sum(1)
    ac = np.where(den > 1e-15, num / np.maximum(den, 1e-15), np.nan)
    return var, ac


def _windows(M, tc, keep, offset=0):
    idx = np.flatnonzero(keep)
    pre = np.stack([M[i, tc[i] - 8 - offset:tc[i] - 1 - offset] for i in idx]) if len(idx) else np.zeros((0, 7))
    post = np.stack([M[i, tc[i] + 1 - offset:tc[i] + 8 - offset] for i in idx]) if len(idx) else np.zeros((0, 7))
    return pre, post


def var_csd(pre, post, eps=0.0):
    if len(pre) < 20:
        return np.nan, np.nan
    vp, ap = _resid_stats(pre)
    vq, aq = _resid_stats(post)
    good = (vp > 0) & (vq > 0) if eps == 0 else np.ones(len(vp), bool)
    lv = np.log((vp[good] + eps) / (vq[good] + eps))
    dac = (ap - aq)[np.isfinite(ap - aq)]
    return (float(np.median(lv)) if len(lv) >= 20 else np.nan,
            float(np.median(dac)) if len(dac) >= 20 else np.nan)


def lat_var_csd(S):
    tc, keep = crossing(S)
    pre, post = _windows(S, tc, keep)
    return var_csd(pre, post)


def daily_acc(A, C):
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(A > 0, C / np.maximum(A, 1), np.nan)


def weekly(A, C, min_n=3):
    Aw = A[:, :45].reshape(len(A), 9, 5).sum(2)
    Cw = C[:, :45].reshape(len(C), 9, 5).sum(2)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(Aw >= min_n, Cw / np.maximum(Aw, 1), np.nan)


def obs_jump(A, C):
    Y = weekly(A, C)
    out = []
    for i in range(len(Y)):
        y = Y[i][np.isfinite(Y[i])]
        if len(y) >= 4:
            dy = np.diff(y)
            pos = np.clip(dy, 0, None).sum()
            if pos >= 0.15:
                out.append(dy.max() / pos)
    return float((np.array(out) >= 0.6).mean()) if len(out) >= 20 else np.nan


def obs_window_acc(A, C, t, min_n=3):
    lo = max(0, min(t - 1, NDAY - 5))
    a, c = A[:, lo:lo + 5].sum(1), C[:, lo:lo + 5].sum(1)
    return np.where(a >= min_n, c / np.maximum(a, 1), np.nan)


def obs_bimod(A, C):
    return float(max(bimodal_bc(obs_window_acc(A, C, t)) for t in TIMES_BIM))


def obs_inacc(A, C):
    Y = weekly(A, C)
    start, end = np.nanmean(Y[:, :2], 1), np.nanmean(Y[:, 7:], 1)
    den = end - start
    ok = np.isfinite(den) & (den >= 0.15)
    if ok.sum() < 20:
        return np.nan
    vals = []
    for j in WEEKS_INACC:
        z = (Y[ok, j] - start[ok]) / den[ok]
        z = z[np.isfinite(z)]
        vals.append(((z >= 1 / 3) & (z <= 2 / 3)).mean() if len(z) >= 20 else np.nan)
    return float(np.nanmean(vals)) if np.isfinite(vals).any() else np.nan


def obs_var_csd(S, A, C):
    tc, keep = crossing(S)
    D = daily_acc(A, C)
    # observed day i is s_{i+1}: s index t -> day t-1
    pre, post = _windows(D, tc, keep, offset=1)
    if len(pre) < 20:
        return np.nan, np.nan
    ok = np.isfinite(pre).all(1) & np.isfinite(post).all(1)
    return var_csd(pre[ok], post[ok], eps=1e-3)


def diverge(S, outcome):
    q = np.quantile(S[:, 0], [0.2, 0.4, 0.6, 0.8])
    st = np.searchsorted(q, S[:, 0])
    return float(sum(bimodal_bc(outcome[st == j]) > 5 / 9 for j in range(5)))


def obs_outcome(A, C):
    a, c = A[:, 35:45].sum(1), C[:, 35:45].sum(1)
    return np.where(a >= 4, c / np.maximum(a, 1), np.nan)


def all_stats(S, A, C):
    lv, lc = lat_var_csd(S)
    ov, oc = obs_var_csd(S, A, C)
    return {"jump_lat": lat_jump(S), "jump_obs": obs_jump(A, C),
            "bimod_lat": lat_bimod(S), "bimod_obs": obs_bimod(A, C),
            "inacc_lat": lat_inacc(S), "inacc_obs": obs_inacc(A, C),
            "var_lat": lv, "csd_lat": lc, "var_obs": ov, "csd_obs": oc,
            "diverge_lat": diverge(S, S[:, 45]), "diverge_obs": diverge(S, obs_outcome(A, C)),
            "lsplit_lat": bimodal_bc(S[:, 1] - S[:, 0])}


HIGH = {"jump", "bimod", "var", "csd", "diverge", "lsplit"}  # inacc fires low


def fires(name, val, thr):
    if val is None or not np.isfinite(val) or thr is None:
        return False
    return val <= thr if name.startswith("inacc") else val >= thr


def hysteresis(x, gain, corr, phase, learner, rng, n_boot=200):
    """x, gain, corr per attempt; phase 0 first learning, 1 relearning. Returns H_lat, H_obs with 95% intervals."""
    a, b = x[phase == 0], x[phase == 1]
    if len(a) < 60 or len(b) < 60:
        return {"status": "UNANSWERABLE", "reason": "fewer than 60 attempts in a phase"}
    lo, hi = max(a.min(), b.min()), min(a.max(), b.max())
    inside = (x >= lo) & (x <= hi)
    if not (inside & (phase == 0)).any():
        return {"status": "UNANSWERABLE", "reason": "no overlap"}
    edges = np.quantile(x[inside & (phase == 0)], np.linspace(0, 1, 11))
    bins = np.clip(np.searchsorted(edges, x, side="right") - 1, 0, 9)
    ul, li = np.unique(learner, return_inverse=True)
    nl = len(ul)
    key = (li * 10 + bins) * 2 + phase
    m = inside
    size = nl * 20
    cnt = np.bincount(key[m], minlength=size).reshape(nl, 10, 2).astype(float)
    sg = np.bincount(key[m], weights=gain[m], minlength=size).reshape(nl, 10, 2)
    sc = np.bincount(key[m], weights=corr[m].astype(float), minlength=size).reshape(nl, 10, 2)

    def h_of(wl):
        c = (cnt * wl[:, None, None]).sum(0)
        g = (sg * wl[:, None, None]).sum(0)
        k = (sc * wl[:, None, None]).sum(0)
        use = (c[:, 0] >= 30) & (c[:, 1] >= 30)
        if use.sum() < 3:
            return np.nan, np.nan, int(use.sum())
        mg = g[use] / c[use]
        wts = c[use].min(1)
        if (mg <= 0).any():
            return np.nan, float(np.average(k[use, 1] / c[use, 1] - k[use, 0] / c[use, 0], weights=wts)), int(use.sum())
        hl = float(np.average(np.log(mg[:, 1] / mg[:, 0]), weights=wts))
        ho = float(np.average(k[use, 1] / c[use, 1] - k[use, 0] / c[use, 0], weights=wts))
        return hl, ho, int(use.sum())

    hl, ho, nb = h_of(np.ones(nl))
    if nb < 3:
        return {"status": "UNANSWERABLE", "reason": f"{nb} bins with >= 30 attempts in both phases"}
    bs = np.array([h_of(rng.multinomial(nl, np.full(nl, 1 / nl)).astype(float))[:2] for _ in range(n_boot)])
    ci_l = [float(np.nanpercentile(bs[:, 0], 2.5)), float(np.nanpercentile(bs[:, 0], 97.5))] if np.isfinite(bs[:, 0]).sum() > n_boot // 2 else [np.nan, np.nan]
    ci_o = [float(np.nanpercentile(bs[:, 1], 2.5)), float(np.nanpercentile(bs[:, 1], 97.5))]
    f_l = bool(np.isfinite(hl) and abs(hl) >= np.log(1.25) and (ci_l[0] > 0 or ci_l[1] < 0))
    f_o = bool(abs(ho) >= 0.05 and (ci_o[0] > 0 or ci_o[1] < 0))
    return {"status": "OK", "bins": nb, "H_lat": hl, "H_lat_ci": ci_l, "H_obs": ho, "H_obs_ci": ci_o,
            "fires_lat": f_l, "fires_obs": f_o}


# ------------------------------------------------------------------ synthetic generator (independent of world.py)

def _noise(rng, shape, cv):
    sl = np.sqrt(np.log(1 + cv ** 2))
    return np.exp(sl * rng.standard_normal(shape) - sl ** 2 / 2), sl


def gen_latent(rng, n, kind, cv):
    s = np.empty((n, T))
    s[:, 0] = rng.uniform(0.05, 0.35, n)
    gl = rng.uniform(0.1, 0.4, n)
    if kind == "lsplit":  # all-or-none encoding: this class gets 1/8 of the lesson step, otherwise Smooth-A
        gl = gl / 8
    s[:, 1] = s[:, 0] + gl * (1 - s[:, 0])
    m, sl = _noise(rng, (n, T), cv)
    if kind in ("A", "H", "lsplit"):
        k = np.exp(np.log(0.05) + 0.6 * rng.standard_normal(n))
        if kind == "H":
            k = np.where(rng.random(n) < 0.5, 0.02, 0.12)
        for t in range(2, T):
            s[:, t] = s[:, t - 1] + np.minimum(k * (1 - s[:, t - 1]) * m[:, t], 0.9 * (1 - s[:, t - 1]))
    elif kind == "B":
        amp = rng.uniform(0.2, 0.6, n) * (1 - s[:, 1])
        mid, sc = rng.uniform(2, 44, n), rng.uniform(4, 12, n)
        tt = np.arange(T)
        Lg = amp[:, None] / (1 + np.exp(-(tt[None, :] - mid[:, None]) / sc[:, None]))
        inc = np.diff(Lg, axis=1)
        for t in range(2, T):
            s[:, t] = s[:, t - 1] + inc[:, t - 1] * m[:, t]
    elif kind in ("step", "div"):
        tstar = rng.integers(10, 38, n)
        size = rng.uniform(0.25, 0.5, n)
        go = np.ones(n, bool) if kind == "step" else (s[:, 0] + rng.normal(0, 0.03, n) > 0.2)
        # pre-step window: tripled log-noise SD, AR(1) phi 0.7
        e = rng.standard_normal((n, T))
        ar = np.zeros(n)
        for t in range(2, T):
            pre = go & (t >= tstar - 7) & (t < tstar)
            ar = np.where(pre, 0.7 * ar + np.sqrt(1 - 0.49) * e[:, t], e[:, t])
            sd = np.where(pre, 3 * sl, sl)
            mt = np.exp(sd * ar - sd ** 2 / 2)
            s[:, t] = s[:, t - 1] + 0.005 * (1 - s[:, t - 1]) * mt  # drift
            jump = go & (t == tstar)
            s[jump, t] += size[jump] * (1 - s[jump, t])
    return np.clip(s, 0, 1.5)


def gen_mix(rng, n, pi, cv, alt="step"):
    k = int(round(pi * n))
    return np.vstack([gen_latent(rng, k, alt, cv), gen_latent(rng, n - k, "A", cv)])[rng.permutation(n)] if 0 < k < n \
        else gen_latent(rng, n, alt if k == n else "A", cv)


def readout(rng, S, lam, kind):
    x = S[:, 1:1 + NDAY]
    if kind == "S":
        p = 0.25 + 0.7 * np.clip(x, 0, 1)
    else:
        kn = 1 / (1 + np.exp(-12 * (x - 0.75)))
        p = kn * 0.95 + (1 - kn) * (0.2 + 0.6 * np.clip(x, 0, 1))
    A = rng.poisson(lam, x.shape)
    C = rng.binomial(A, np.clip(p, 0, 1))
    return A, C


def gen_hyst(rng, n, lam, cv, effect):
    xs, gs, cs, ph, lr = [], [], [], [], []
    x = rng.uniform(0.05, 0.35, n)
    x0 = x.copy()
    r = np.exp(0.5 * rng.standard_normal(n))
    for phase, days, rate in ((0, 45, lam), (1, 180, 0.3)):
        if phase == 1:
            x = x0 + 0.7 * (x - x0)
        for _ in range(days):
            a = rng.poisson(rate, n)
            for j in range(a.max()):
                who = np.flatnonzero(a > j)
                m, _ = _noise(rng, len(who), cv)
                g = 0.04 * r[who] * (1 - x[who]) * m * (1.5 if (phase == 1 and effect) else 1.0)
                kn = 1 / (1 + np.exp(-12 * (x[who] - 0.75)))
                p = kn * 0.95 + (1 - kn) * (0.2 + 0.6 * np.clip(x[who], 0, 1)) + (0.08 if (phase == 1 and effect) else 0)
                c = rng.random(len(who)) < np.clip(p, 0, 1)
                xs.append(x[who].copy()); gs.append(g); cs.append(c); ph.append(np.full(len(who), phase)); lr.append(who)
                x[who] = x[who] + g
    return (np.concatenate(xs), np.concatenate(gs), np.concatenate(cs), np.concatenate(ph), np.concatenate(lr))


def noise_summary(S):
    inc = np.diff(S[:, 1:], axis=1)
    mu = inc.mean(1)
    ok = mu > 1e-6
    return float(np.median(inc[ok].std(1) / mu[ok]))


LAT = ("jump_lat", "bimod_lat", "inacc_lat", "var_lat", "csd_lat", "diverge_lat", "lsplit_lat")
OBS = ("jump_obs", "bimod_obs", "inacc_obs", "var_obs", "csd_obs", "diverge_obs")


def floor_at(cv, lam, rng_seq, reps=R):
    """Thresholds, FPR and power for every detector at one noise level."""
    rngs = [np.random.default_rng(s) for s in rng_seq.spawn(8)]

    def batch(rng, make, reps=reps):
        out = []
        for _ in range(reps):
            S, ro = make(rng)
            A, C = readout(rng, S, lam, ro)
            out.append(all_stats(S, A, C))
        return {k: np.array([o[k] for o in out], float) for k in out[0]}

    cal = {sh: batch(rngs[i], lambda g, sh=sh: (gen_latent(g, N, sh, cv), "S"), R_CAL) for i, sh in enumerate(("A", "B"))}
    cal["H"] = batch(rngs[3], lambda g: (gen_latent(g, N, "H", cv), "S"), R_CAL)
    calR = batch(rngs[4], lambda g: (gen_latent(g, N, "A", cv), "R"), R_CAL)
    lsp = {pi: batch(rngs[6], lambda g, pi=pi: (gen_mix(g, N, pi, cv, alt="lsplit"), "S")) for pi in (0.2, 0.5)}
    fresh = {sh: batch(rngs[2 + i], lambda g, sh=sh: (gen_latent(g, N, sh, cv), "S")) for i, sh in enumerate(("A", "B"))}
    fresh["H"] = batch(rngs[2], lambda g: (gen_latent(g, N, "H", cv), "S"))
    readR = batch(rngs[4], lambda g: (gen_latent(g, N, "A", cv), "R"))
    step = {pi: batch(rngs[5], lambda g, pi=pi: (gen_mix(g, N, pi, cv), "S")) for pi in (0.2, 0.5, 1.0)}
    stepR = batch(rngs[6], lambda g: (gen_mix(g, N, 0.5, cv), "R"))
    div = {pi: batch(rngs[7], lambda g, pi=pi: (gen_mix(g, N, pi, cv, alt="div"), "S")) for pi in (0.5, 1.0)}
    res = {}
    for name in LAT + OBS:
        low = name.startswith("inacc")
        vals = [cal[sh][name] for sh in ("A", "B", "H")]
        if low:
            thr = min(float(np.nanpercentile(v, 1)) for v in vals)
        else:
            thr = max(float(np.nanpercentile(v, 99)) for v in vals)
            fx = FIXED.get(name, FIXED.get(name.split("_")[0]))
            if fx is not None:
                thr = max(thr, fx)
        f = lambda v: float(np.mean([fires(name, x, thr) for x in v]))  # noqa: E731
        fpr = {sh: f(fresh[sh][name]) for sh in ("A", "B", "H")}
        alt = div if name.startswith("diverge") else (lsp if name.startswith("lsplit") else step)
        power = {str(pi): f(alt[pi][name]) for pi in alt}
        p50 = power["0.5"]
        thrR = (float(np.nanpercentile(calR[name], 1)) if low else float(np.nanpercentile(calR[name], 99)))
        res[name] = {"threshold": thr, "fpr": fpr, "power": power, "readoutR_smooth_fires": f(readR[name]),
                     "stepR_pi0.5_fires": f(stepR[name]), "smoothH_fires": fpr["H"],
                     "threshold_beyond_readoutR": (min(thr, thrR) if low else max(thr, thrR)),
                     "nan_share_null": float(np.mean([np.isnan(v).mean() for v in vals])),
                     "used": bool(p50 >= 0.80 and max(fpr.values()) <= 0.05)}
    # hysteresis
    hres = {}
    for eff in (False, True):
        fl, fo = [], []
        for _ in range(20):
            x, g, c, ph, lr = gen_hyst(rngs[0], N, lam, cv, eff)
            h = hysteresis(x, g, c, ph, lr, rngs[1], n_boot=100)
            fl.append(h.get("fires_lat", False)); fo.append(h.get("fires_obs", False))
        hres["effect" if eff else "null"] = {"lat": float(np.mean(fl)), "obs": float(np.mean(fo))}
    res["hyst_lat"] = {"fpr": hres["null"]["lat"], "power": hres["effect"]["lat"], "reps": 20,
                       "used": bool(hres["effect"]["lat"] >= 0.8 and hres["null"]["lat"] <= 0.10)}
    res["hyst_obs"] = {"fpr": hres["null"]["obs"], "power": hres["effect"]["obs"], "reps": 20,
                       "used": bool(hres["effect"]["obs"] >= 0.8 and hres["null"]["obs"] <= 0.10)}
    res["noise_summary_A"] = noise_summary(gen_latent(rngs[0], N, "A", cv))
    return res


def cmd_floor(args):
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    ss = np.random.SeedSequence(4)
    out = {"what": "detection floor on the pre-registered grid, before any world run", "reps": R, "n": N, "grid": {}}
    kids = ss.spawn(8)
    i = 0
    for cv in (0.25, 0.5, 1.0, 2.0):
        for lam in (1.0, 2.5):
            out["grid"][f"cv{cv}_lam{lam}"] = floor_at(cv, lam, kids[i]); i += 1
            print(f"cv {cv} lam {lam} done {time.time() - t0:.0f}s", flush=True)
    out["seconds"] = time.time() - t0
    (OUT / "floor-grid.json").write_text(json.dumps(out, indent=1))


# ------------------------------------------------------------------ world runs

def cmd_world(args):
    sys.path.insert(0, str(HERE))
    import world as W
    W.N_LEARNERS = N
    for k, v in ARMS[args.arm].items():
        setattr(W, k, type(getattr(W, k))(v))
    follow = [W.comp(d, q) for d in W.TAUGHT for q in QS]
    fpos = {k: j for j, k in enumerate(follow)}
    w = W.build(args.seed)
    X = np.zeros((W.SCHOOL_DAYS + 1, N, len(follow)), np.float32)
    X[0] = (w.theta / w.limit())[:, follow]
    rec = {k: [] for k in ("day", "learner", "j", "correct", "x", "gain")}
    orig = W.attempt

    def wrapped(w_, idx, d, k_short, e_comp, *a, **kw):
        k_short = np.asarray(k_short)
        sel = np.isin(k_short, follow)
        if not sel.any():
            return orig(w_, idx, d, k_short, e_comp, *a, **kw)
        L0 = w_.limit()
        ii, kk = np.asarray(idx)[sel], k_short[sel]
        th0, l0 = w_.theta[ii, kk].copy(), L0[ii, kk]
        y = orig(w_, idx, d, k_short, e_comp, *a, **kw)
        rec["day"].append(np.full(len(ii), w_.day - 0, np.int16)); rec["learner"].append(ii.astype(np.int16))
        rec["j"].append(np.array([fpos[k] for k in kk], np.int8)); rec["correct"].append(np.asarray(y)[sel])
        rec["x"].append((th0 / l0).astype(np.float32)); rec["gain"].append(((w_.theta[ii, kk] - th0) / l0).astype(np.float32))
        return y

    W.attempt = wrapped
    t0 = time.time()
    for day in range(W.SCHOOL_DAYS):
        W.school_day(w)
        X[day + 1] = (w.theta / w.limit())[:, follow]
    d = RUNS / f"{args.arm}-s{args.seed}"
    d.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(d / "traj.npz", X=X, follow=np.array(follow), **{k: np.concatenate(v) for k, v in rec.items()})
    (d / "meta.json").write_text(json.dumps({"arm": args.arm, "overrides": ARMS[args.arm], "seed": args.seed, "n": N,
                                             "seconds": time.time() - t0, "summer_at": W.SUMMER_AT,
                                             "days_per_comp": W.DAYS_PER_COMP}))
    print(f"{args.arm} s{args.seed} {time.time() - t0:.0f}s", flush=True)


def load_run(arm, seed):
    z = np.load(RUNS / f"{arm}-s{seed}" / "traj.npz")
    return {k: z[k] for k in z.files}


def comp_arrays(run, j, q):
    d0 = 45 * q
    S = run["X"][d0:d0 + T, :, j].T.astype(float)
    m = run["j"] == j
    day, lr, cor = run["day"][m].astype(int), run["learner"][m].astype(int), run["correct"][m]
    w1 = (day >= d0) & (day < d0 + NDAY)
    A = np.zeros((N, NDAY)); C = np.zeros((N, NDAY))
    np.add.at(A, (lr[w1], day[w1] - d0), 1)
    np.add.at(C, (lr[w1], day[w1] - d0), cor[w1])
    return S, A, C, m, d0


def run_stats(arm, seed, floor, rng, with_hyst=True):
    run = load_run(arm, seed)
    per = []
    for j in range(12):
        q = QS[j % 3]
        S, A, C, m, d0 = comp_arrays(run, j, q)
        st = all_stats(S, A, C)
        st["fires"] = {k: fires(k, st[k], floor[k]["threshold"]) for k in LAT + OBS}
        if with_hyst:
            day = run["day"][m].astype(int)
            keep = day >= d0
            h = hysteresis(run["x"][m][keep].astype(float), run["gain"][m][keep].astype(float), run["correct"][m][keep],
                           (day[keep] >= 180).astype(int), run["learner"][m][keep].astype(int), rng)
            st["hyst"] = h
        # descriptives
        tot = S[:, 45] - S[:, 0]
        st["lesson_step_share_median"] = float(np.median((S[:, 1] - S[:, 0])[tot > 0.05] / tot[tot > 0.05]))
        st["lesson_step_bc"] = bimodal_bc(S[:, 1] - S[:, 0])
        st["share_above_0.75_at_45"] = float((S[:, 45] > 0.75).mean())
        st["s1_median"], st["s45_median"] = float(np.median(S[:, 1])), float(np.median(S[:, 45]))
        st["attempts_per_day_median"] = float(np.median(A.mean(1)))
        st["noise_summary"] = noise_summary(S)
        st["crossing_kept"] = int(crossing(S)[1].sum())
        st["component"] = f"j{j} domain{j // 3} q{q}"
        per.append(st)
    return per


def seed_fires(per, name):
    if name.startswith("hyst"):
        k = "fires_lat" if name == "hyst_lat" else "fires_obs"
        return sum(bool(p["hyst"].get(k, False)) for p in per) >= 6
    return sum(p["fires"][name] for p in per) >= 6


def model_level(per_seeds, name):
    n = sum(seed_fires(p, name) for p in per_seeds)
    return {"seeds_firing": n, "of": len(per_seeds),
            "state": "fires" if n >= 4 else ("inconsistent" if n >= 2 else "quiet")}


def decide(lvl, used):
    prim_l = [n for n in ("jump_lat", "bimod_lat", "inacc_lat") if used.get(n)]
    prim_o = [n for n in ("jump_obs", "bimod_obs", "inacc_obs") if used.get(n)]
    sec_l = [n for n in ("var_lat", "csd_lat", "diverge_lat", "lsplit_lat") if used.get(n)]  # A2.4: not hyst
    lf = [n for n in prim_l if lvl[n]["state"] == "fires"]
    li = [n for n in prim_l if lvl[n]["state"] == "inconsistent"]
    of = [n for n in prim_o if lvl[n]["state"] in ("fires", "inconsistent")]
    sf = [n for n in sec_l if lvl[n]["state"] == "fires"]
    if not prim_l:
        verdict = "INSTRUMENT FAILED"
    elif "jump_lat" in lf and (len(lf) >= 2 or sf):  # A1.4: the jump is necessary
        verdict = "STAGEWISE"
    elif lf or li:
        verdict = "MIXED"
    elif [n for n in prim_o if lvl[n]["state"] == "fires"]:
        verdict = "READOUT-ONLY STEPS"
    elif of:
        verdict = "MIXED"  # an inconsistent observed flag with a quiet latent: not SMOOTH by the registered rule
    else:
        verdict = "SMOOTH"
    return verdict, lf, li, sf, of, prim_l, prim_o


PIPE_CLASSES = {"A": ("A", 0, "S"), "B": ("B", 0, "S"), "H": ("H", 0, "S"), "R": ("A", 0, "R"),
                "lsplit": ("lsplit", 0.5, "S"), "step": ("step", 0.5, "S"), "stepR": ("step", 0.5, "R")}


def pipeline_check(cv, lam, floor, used, seed_seq, models=20):
    """A2.3: the whole flag-and-verdict pipeline on synthetic models of each rival class (no F5)."""
    out = {}
    for ci, (cls, (kind, pi, ro)) in enumerate(PIPE_CLASSES.items()):
        rng = np.random.default_rng(seed_seq.spawn(len(PIPE_CLASSES))[ci])
        counts = {}
        for _ in range(models):
            per_seeds = []
            for _s in range(5):
                per = []
                for _j in range(12):
                    S = gen_mix(rng, N, pi, cv, alt=kind) if pi else gen_latent(rng, N, kind, cv)
                    A, C = readout(rng, S, lam, ro)
                    st = all_stats(S, A, C)
                    st["fires"] = {k: fires(k, st[k], floor[k]["threshold"]) for k in LAT + OBS}
                    per.append(st)
                per_seeds.append(per)
            lvl = {n: model_level(per_seeds, n) for n in LAT + OBS}
            v = decide(lvl, used)[0]
            counts[v] = counts.get(v, 0) + 1
        out[cls] = counts
        print("pipeline", cls, counts, flush=True)
    return out


def cmd_analyse(args):
    t0 = time.time()
    base = [s for s in range(5) if (RUNS / f"base-s{s}" / "traj.npz").exists()]
    if len(base) < 4:
        res = {"verdict": "INSTRUMENT FAILED", "reason": f"base seeds run: {base}"}
        (OUT / "RESULT.json").write_text(json.dumps(res, indent=1)); print(res); return
    # (3) noise matching
    summ, lam = [], []
    for s in base:
        run = load_run("base", s)
        for j in range(12):
            S, A, C, _, _ = comp_arrays(run, j, QS[j % 3])
            summ.append(noise_summary(S)); lam.append(float(np.median(A.mean(1))))
    world_noise, world_lam = float(np.median(summ)), float(np.median(lam))
    ss = np.random.SeedSequence(4).spawn(20)
    grid = np.exp(np.linspace(np.log(0.1), np.log(8), 15))
    gsum = [noise_summary(gen_latent(np.random.default_rng(ss[10]), N, "A", cv)) for cv in grid]
    cv_m = float(grid[int(np.argmin(np.abs(np.log(np.maximum(gsum, 1e-9)) - np.log(world_noise))))])
    matched_path = OUT / "floor-matched.json"
    if matched_path.exists() and json.loads(matched_path.read_text()).get("cv") == cv_m and not args.refloor:
        mf = json.loads(matched_path.read_text())
    else:
        mf = {"cv": cv_m, "lam": world_lam, "world_noise_summary": world_noise, "grid_cv": grid.tolist(),
              "grid_summary_A": gsum, "floor": floor_at(cv_m, max(world_lam, 0.05), ss[11])}
        matched_path.write_text(json.dumps(mf, indent=1))
    floor = mf["floor"]
    used = {k: floor[k]["used"] for k in floor if isinstance(floor[k], dict) and "used" in floor[k]}
    rng = np.random.default_rng(ss[12])
    per_base = [run_stats("base", s, floor, rng) for s in base]
    names = list(LAT + OBS) + ["hyst_lat", "hyst_obs"]
    lvl = {n: model_level(per_base, n) for n in names}
    verdict, lf, li, sf, of, prim_l, prim_o = decide(lvl, used)
    pipe = pipeline_check(cv_m, max(world_lam, 0.05), floor, used, ss[13])
    sep_stage = all(pipe[c].get("STAGEWISE", 0) <= 1 for c in ("A", "B", "H", "R", "lsplit")) and \
        all(pipe[c].get("STAGEWISE", 0) >= 16 for c in ("step", "stepR"))
    pow_smooth = all(pipe[c].get("SMOOTH", 0) <= 4 for c in ("step", "stepR"))
    ablation = {}
    if verdict in ("STAGEWISE", "MIXED"):
        target = lf + li + sf
        for arm in ("q_run0", "mis0", "forget0", "enc1"):
            ss_ = [s for s in range(3) if (RUNS / f"{arm}-s{s}" / "traj.npz").exists()]
            if not ss_:
                continue
            per = [run_stats(arm, s, floor, rng, with_hyst=False) for s in ss_]
            stops = {n: sum(not seed_fires(p, n) for p in per) for n in target}
            ablation[arm] = {"seeds": ss_, "stops_on_seeds": stops,
                             "located": bool(target) and all(v >= 2 for v in stops.values())}
    elif verdict == "READOUT-ONLY STEPS":
        target = [n for n in prim_o if lvl[n]["state"] == "fires"]
        ss_ = [s for s in range(3) if (RUNS / f"known0-s{s}" / "traj.npz").exists()]
        if ss_:
            per = [run_stats("known0", s, floor, rng, with_hyst=False) for s in ss_]
            stops = {n: sum(not seed_fires(p, n) for p in per) for n in target}
            lat_now = {n: sum(seed_fires(p, n) for p in per) for n in prim_l}
            ablation["known0"] = {"seeds": ss_, "observed_flags_stop_on_seeds": stops, "latent_flags_firing_seeds": lat_now,
                                  "located": bool(target) and all(v >= 2 for v in stops.values())}
    loc = [a for a, v in ablation.items() if v.get("located")]
    vstr = verdict
    if verdict == "STAGEWISE" and not sep_stage:
        vstr = "MIXED (STAGEWISE not separable at this design)"
    elif verdict == "SMOOTH" and not pow_smooth:
        vstr = "SMOOTH (low power)"
    elif verdict == "STAGEWISE":
        vstr += f" ({'switch-dependent: ' + ', '.join(loc) if loc else 'mechanism not located among q_run0, mis0, forget0, enc1'})"
    agg = {}
    for n in LAT + OBS:
        vals = np.array([[p[n] for p in per] for per in per_base], float)
        agg[n] = {"median": float(np.nanmedian(vals)), "min": float(np.nanmin(vals)), "max": float(np.nanmax(vals)),
                  "threshold": floor[n]["threshold"], "used": used[n], "power_pi0.5": floor[n]["power"]["0.5"],
                  "power_pi0.2": floor[n]["power"].get("0.2"), "fpr": floor[n]["fpr"],
                  "readoutR_smooth_fires": floor[n]["readoutR_smooth_fires"], "smoothH_fires": floor[n]["smoothH_fires"],
                  "threshold_beyond_readoutR": floor[n]["threshold_beyond_readoutR"],
                  "seeds_beyond_readoutR": sum(sum(fires(n, p[n], floor[n]["threshold_beyond_readoutR"]) for p in per) >= 6
                                               for per in per_base),
                  "model": lvl[n]}
    hy = [[p["hyst"] for p in per] for per in per_base]
    hl = [h["H_lat"] for hs in hy for h in hs if h.get("status") == "OK" and h.get("H_lat") is not None and np.isfinite(h["H_lat"])]
    ho = [h["H_obs"] for hs in hy for h in hs if h.get("status") == "OK"]
    agg["hyst_lat"] = {"median_H": float(np.median(hl)) if hl else None, "min": float(min(hl)) if hl else None,
                       "max": float(max(hl)) if hl else None, "used": used.get("hyst_lat"), "model": lvl["hyst_lat"],
                       "unanswerable": sum(h.get("status") != "OK" for hs in hy for h in hs),
                       "floor": {k: floor["hyst_lat"][k] for k in ("fpr", "power")}}
    agg["hyst_obs"] = {"median_H": float(np.median(ho)) if ho else None, "min": float(min(ho)) if ho else None,
                       "max": float(max(ho)) if ho else None, "used": used.get("hyst_obs"), "model": lvl["hyst_obs"],
                       "floor": {k: floor["hyst_obs"][k] for k in ("fpr", "power")}}
    desc = {k: float(np.median([p[k] for per in per_base for p in per])) for k in
            ("lesson_step_share_median", "lesson_step_bc", "share_above_0.75_at_45", "s1_median", "s45_median",
             "attempts_per_day_median", "noise_summary", "crossing_kept")}
    res = {"study": "phase self-check (phase_selfcheck.py)", "date": "2026-11-10", "verdict": vstr,
           "seeds": base, "n": N, "followed": "q 0-2 of maths, science, verbal, history (12 per learner)",
           "matched_noise": {"world_noise_summary": world_noise, "cv": cv_m, "lambda": world_lam},
           "pipeline_check": pipe, "stagewise_separable": sep_stage, "smooth_has_power": pow_smooth,
           "latent_primary_firing": lf, "latent_primary_inconsistent": li, "latent_secondary_firing": sf,
           "observed_primary_firing_or_inconsistent": of, "used": used, "flags": agg, "ablation": ablation, "descriptives_median": desc,
           "per_seed_component": [[{k: v for k, v in p.items() if k != "hyst"} | {"hyst": p["hyst"]} for p in per]
                                  for per in per_base],
           "seconds": time.time() - t0}
    (OUT / "RESULT.json").write_text(json.dumps(res, indent=1, default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o)))
    print(vstr)
    for n in names:
        print(n, agg[n]["model"], "used" if agg[n]["used"] else "NOT USED",
              {k: agg[n][k] for k in ("median", "threshold") if k in agg[n]} or agg[n].get("median_H"))
    print(json.dumps(ablation, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("floor", "world", "analyse"))
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--arm", default="base", choices=tuple(ARMS))
    ap.add_argument("--refloor", action="store_true")
    a = ap.parse_args()
    if a.seed not in range(5):
        raise SystemExit("seeds 0-4 only (spent seeds)")
    {"floor": cmd_floor, "world": cmd_world, "analyse": cmd_analyse}[a.cmd](a)


if __name__ == "__main__":
    main()
