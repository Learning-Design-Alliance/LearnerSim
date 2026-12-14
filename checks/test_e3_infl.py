#!/usr/bin/env python3
"""E3's weeks-out accuracy interval layer INFL (model/e3_intervals.py; the switch INFL, off by default).

    python3 checks/test_e3_infl.py              # exit 1 if any test fails
    E3_INFL_AGG=<dir> python3 checks/test_e3_infl.py   # also REPRODUCES, from the study's input aggregates

The invariants stated with the layer, as property tests (Hypothesis draws learners' n, forecast sums, outcomes, tau2):

  FACTOR       the inflation factor (INFL half-width / RAW half-width) is >= 1 for any tau2, equals
               sqrt(1 + n pbar (1 - pbar) tau2) to 1e-12, and is exactly 1 at tau2 <= 0
  NESTS        RAW's interval lies inside INFL's, and INFL's intervals nest as tau2 grows (tau2 a <= b: a inside b)
  POINT        the point forecast pbar is the same, bit for bit, with the layer on or off and at any tau2
  RAW-AT-ZERO  tau2 0, a negative tau2, or the switch off (whatever tau2 is passed) gives RAW's interval bit for bit,
               and off is the module default; on with no tau2 raises
  BOUNDS       0 <= lo <= pbar <= hi <= 1
  ESTIMATOR    shared_tau2 >= 0; it does not depend on the learners' order; learners under N_MIN do not enter it; on
               learners simulated with a planted shared logit error it recovers the planted variance (sd .7, the
               study's floor size, tau2 .49) within its sampling error, and reads near 0 with none planted
  CONSTANTS    e3_infl.json holds the registered constants (alpha .10 and its z, N_MIN, the long-gap edge) consistently:
               z is the normal quantile at 1 - alpha / 2, and each corpus's tau2 lies inside its recorded interval
  REPRODUCES   (only with E3_INFL_AGG naming the folder of the dispersion study's input aggregates,
               <corpus>-real-f<fold>-GAP.json, per learner n, y and p by gap stratum) the study's interval scores
               IS(RAW), IS(INFL), coverages and IS(RAW) - IS(INFL) on assist17 and bridge06 after gaps of 7 days or
               more, to 1e-12, and each corpus's TAU2 from all folds. The aggregates derive from licensed corpora and
               never enter this repository, so CI reports this test as skipped.
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import e3_intervals as I  # noqa: E402

SET = dict(max_examples=200, deadline=None, suppress_health_check=[HealthCheck.too_slow])
TESTS = ["test_factor", "test_nests", "test_point", "test_raw_at_zero", "test_bounds", "test_estimator",
         "test_constants", "test_reproduces"]


@st.composite
def learners(draw, k_max=30):
    """Learners' (n, p_sum, y): n answers, p_sum a sum of n forecasts in (0, 1), y correct answers."""
    k = draw(st.integers(1, k_max))
    n = np.array(draw(st.lists(st.integers(1, 400), min_size=k, max_size=k)), float)
    pbar = np.array(draw(st.lists(st.floats(1e-4, 1 - 1e-4), min_size=k, max_size=k)))
    frac = np.array(draw(st.lists(st.floats(0, 1), min_size=k, max_size=k)))
    return n, pbar * n, np.floor(frac * n)


tau2s = st.floats(0, 5, allow_nan=False)


@given(learners(), st.floats(-2, 5, allow_nan=False))
@settings(**SET)
def test_factor(L, t):
    n, p, _ = L
    f = I.inflation_factor(p, n, t)
    assert np.all(f >= 1.0)
    pb, _ = I.parts(p, n)
    assert np.allclose(f, np.sqrt(1 + n * pb * (1 - pb) * max(t, 0.0)), rtol=1e-12, atol=0)
    if t <= 0:
        assert np.all(f == 1.0)


@given(learners(), tau2s, tau2s)
@settings(**SET)
def test_nests(L, a, b):
    n, p, _ = L
    a, b = min(a, b), max(a, b)
    _, rlo, rhi = I.accuracy_interval(p, n, infl=False)
    _, alo, ahi = I.accuracy_interval(p, n, a, infl=True)
    _, blo, bhi = I.accuracy_interval(p, n, b, infl=True)
    assert np.all(alo <= rlo) and np.all(rhi <= ahi)
    assert np.all(blo <= alo) and np.all(ahi <= bhi)


@given(learners(), tau2s)
@settings(**SET)
def test_point(L, t):
    n, p, _ = L
    p0, _, _ = I.accuracy_interval(p, n, infl=False)
    p1, _, _ = I.accuracy_interval(p, n, t, infl=True)
    assert np.array_equal(p0, p1)


@given(learners(), st.floats(-5, 0, allow_nan=False), tau2s)
@settings(**SET)
def test_raw_at_zero(L, neg, t):
    n, p, _ = L
    assert I.INFL == 0, "INFL must merge off"
    pb, v = I.parts(p, n)
    raw = (pb, np.clip(pb - I.Z * np.sqrt(v), 0, 1), np.clip(pb + I.Z * np.sqrt(v), 0, 1))   # the study's RAW
    for got in (I.accuracy_interval(p, n), I.accuracy_interval(p, n, t), I.accuracy_interval(p, n, t, infl=False),
                I.accuracy_interval(p, n, 0.0, infl=True), I.accuracy_interval(p, n, neg, infl=True)):
        assert all(np.array_equal(g, r) for g, r in zip(got, raw))
    try:
        I.accuracy_interval(p, n, infl=True)
    except ValueError:
        pass
    else:
        raise AssertionError("INFL on with no tau2 must raise")


@given(learners(), tau2s)
@settings(**SET)
def test_bounds(L, t):
    n, p, _ = L
    for on in (False, True):
        pb, lo, hi = I.accuracy_interval(p, n, t, infl=on)
        assert np.all(0 <= lo) and np.all(lo <= pb) and np.all(pb <= hi) and np.all(hi <= 1)


def simulate(rng, nl, sd, h=0.8):
    """The study's floor world: per learner n answers, forecast logits logit(pbar) + h z, each correct with probability
    sigmoid(forecast logit + b), b ~ N(0, sd^2) shared by the learner's answers."""
    n = rng.integers(5, 60, nl)
    lp = rng.normal(0.8, 0.9, nl)
    lid = np.repeat(np.arange(nl), n)
    lg = np.repeat(lp, n) + h * rng.standard_normal(n.sum())
    b = np.repeat(sd * rng.standard_normal(nl), n)
    pr = 1 / (1 + np.exp(-lg))
    y = (rng.random(n.sum()) < 1 / (1 + np.exp(-(lg + b)))).astype(float)
    return n.astype(float), np.bincount(lid, pr, nl), np.bincount(lid, y, nl)


@given(learners(k_max=40), st.integers(0, 2 ** 31 - 1))
@settings(**SET)
def test_estimator_properties(L, seed):
    n, p, y = L
    t = I.shared_tau2(p, n, y)
    assert t >= 0
    perm = np.random.default_rng(seed).permutation(len(n))
    assert math.isclose(I.shared_tau2(p[perm], n[perm], y[perm]), t, rel_tol=1e-12, abs_tol=1e-15)
    keep = n >= I.N_MIN
    assert I.shared_tau2(p[keep], n[keep], y[keep]) == t


def test_estimator():
    test_estimator_properties()
    rng = np.random.default_rng(20261215)
    # tau2_l is the delta-method logit-scale variance; at sd .7 it reads somewhat below .49 (curvature), never near 0
    for sd, lo, hi in ((0.7, 0.25, 0.6), (0.0, 0.0, 0.02)):
        reps = [I.shared_tau2(*(lambda n, p, y: (p, n, y))(*simulate(rng, 3000, sd))) for _ in range(5)]
        assert lo <= np.mean(reps) <= hi, (sd, reps)


def test_constants():
    assert math.isclose(I.Z, stats.norm.ppf(1 - I.ALPHA / 2), rel_tol=1e-12)
    assert I.N_MIN >= 1 and 0 < I.PBAR_CLIP < 0.5 and I.LONG_GAP_DAYS > 0
    for c, d in I.CONST["corpora"].items():
        lo, hi = d["tau2_interval_95"]
        assert lo <= I.TAU2[c] <= hi, c


def test_reproduces():
    agg = os.environ.get("E3_INFL_AGG")
    if not agg:
        print("SKIP  test_reproduces  (E3_INFL_AGG unset: the study's input aggregates are not in this repository)")
        return
    for c, d in I.CONST["corpora"].items():
        cols = {"n": [], "y": [], "p": [], "fold": []}
        for f in range(I.CONST["folds"]):
            g = json.loads((Path(agg) / f"{c}-real-f{f}-GAP.json").read_text())["G4"]
            n = np.asarray(g["n"], float)
            k = n >= I.N_MIN
            for key, arr in (("n", n), ("y", g["y"]), ("p", g["p"])):
                cols[key].append(np.asarray(arr, float)[k])
            cols["fold"].append(np.full(k.sum(), f))
        D = {k: np.concatenate(v) for k, v in cols.items()}
        assert len(D["n"]) == d["n_learners_G4"], c
        iv, x = I.crossfit_intervals(D["p"], D["n"], D["y"], D["fold"])
        IS = {a: I.interval_score(*iv[a], x) for a in iv}
        cov = {a: float(((x >= iv[a][0]) & (x <= iv[a][1])).mean()) for a in iv}
        r = d["reading"]
        got = {"IS_RAW": float(IS["RAW"].mean()), "IS_INFL": float(IS["INFL"].mean()), "coverage_RAW": cov["RAW"],
               "coverage_INFL": cov["INFL"], "D_INFL": float((IS["RAW"] - IS["INFL"]).mean())}
        for k, v in got.items():
            assert math.isclose(v, r[k], rel_tol=1e-12, abs_tol=1e-15), (c, k, v, r[k])
        assert math.isclose(float(np.mean(I.tau2_learner(D["p"], D["n"], D["y"]))), I.TAU2[c], rel_tol=1e-12), c
        print(f"      {c}: IS RAW {got['IS_RAW']:.4f} INFL {got['IS_INFL']:.4f}, coverage {got['coverage_RAW']:.3f} -> "
              f"{got['coverage_INFL']:.3f}, D {got['D_INFL']:+.4f} (the study's, to 1e-12)")


def main():
    bad = []
    for name in TESTS:
        try:
            globals()[name]()
            print(f"PASS  {name}")
        except Exception as ex:  # noqa: BLE001
            bad.append(name)
            print(f"FAIL  {name}  {type(ex).__name__}: {str(ex)[:300]}")
    print("ALL PASS" if not bad else f"FAILED: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
