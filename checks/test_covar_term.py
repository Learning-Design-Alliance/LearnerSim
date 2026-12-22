#!/usr/bin/env python3
"""The cold-unit combiner's two terms (estimator.covar_map, covar_targets, covar_features, covar_design, fit_combiner): form
within a day, on by default since D0084, and the COVAR neighbourhood, off by default since D0084 (on under D0083).

    python3 checks/test_covar_term.py          # exit 1 if any test fails

The invariants stated with the option, as property tests (Hypothesis draws the world: units, items with one or two
unit tags, learners with learner-contiguous answers over calendar days, the MAP / EVAL split, the answers):

  DEFAULT    covar_design with no argument is form on and the COVAR term off, bit for bit, and COMBINER_D0083 is D0083's
             default: the COVAR term on and form off
  OFF        with both off (the default before D0083), the design is [1, g, lq, lp, ls, logit P] bit for bit and reads
             neither term: the forecast is unchanged, bit for bit, whatever they hold
  ZERO       a zero score adds nothing: with COVAR and ICOVAR zero, the term-on model's fitted log likelihood on held-out
             targets equals the term-off model's to 1e-6 per target, and the score's coefficients are 0 (the research
             screen's H4)
  NOREAD     the term never reads the target row: a target's features are unchanged, bit for bit, when its learner's
             answers from the target row on are redrawn and those rows re-tagged (the research screen's H1)
  MAPONLY    the map is built from MAP learners only: redrawing every EVAL learner's answers leaves it unchanged
  BRUTE      the score is the mean deviation over units met at hop 1, against a direct loop in float64 (1e-5: the term
             keeps per-unit sums in float32, as the research code did); targets are first rows on single-unit items
  ON         on, the design adds exactly the score pair, then exactly the form pair, after the forecast logit
  FORM       form is the mean residual of the last 20 answers and the deviation on the unit or units answered just before,
             against a direct loop (1e-5, for the same reason), and is exactly 0 on the first answer of a day
  GUARDS     answers that are not learner-contiguous, or targets out of row order, are refused
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import estimator as E  # noqa: E402

SET = dict(max_examples=15, deadline=None, suppress_health_check=[HealthCheck.too_slow])
TESTS = ["test_default", "test_off", "test_zero", "test_noread", "test_maponly", "test_brute", "test_on", "test_form", "test_guards"]


def world(seed, n_units=8, n_items=24, nu=60, min_co=3):
    """A small answer log: learner-contiguous rows in time order, each item tagged with one or two units, units with
    learner abilities that co-vary along a chain (so the map has edges)."""
    rng = np.random.default_rng(seed)
    tags = np.full((n_items, 3), -1, np.int64)
    for i in range(n_items):
        tags[i, 0] = i % n_units
        if i >= n_items - 4:
            tags[i, 1] = (i + 1) % n_units
    S = np.exp(-np.abs(np.subtract.outer(np.arange(n_units), np.arange(n_units))) / 2.0)
    L = np.linalg.cholesky(S + 1e-9 * np.eye(n_units))
    b = rng.normal(0, .7, n_items)
    U, Q, D, Y = [], [], [], []
    for l in range(nu):
        th = rng.normal() + L @ rng.normal(size=n_units)
        n = int(rng.integers(25, 45))
        day = int(rng.integers(0, 5))
        order = rng.permutation(n_items)
        for t in range(n):
            q = int(order[t % n_items]) if t < n_items else int(rng.integers(n_items))
            ks = tags[q][tags[q] >= 0]
            eta = th[ks].mean() - b[q]
            if rng.random() < .15:
                day += 1
            U.append(l)
            Q.append(q)
            D.append(day)
            Y.append(int(rng.random() < 1 / (1 + np.exp(-eta))))
    U, Q, D, Y = (np.array(x, np.int64) for x in (U, Q, D, Y))
    ml = rng.random(nu) < .5
    ml[:2], ml[2:4] = True, False
    return {"U": U, "Q": Q, "D": D, "y": Y, "RU": tags[Q], "tags": tags, "map": ml, "n": n_units, "nq": n_items,
            "min_co": min_co}


def pipeline(w, min_prior=10):
    mp = E.covar_map(w["U"], w["RU"], w["y"], w["map"], w["n"], k=2, min_co=w["min_co"])
    il = E.covar_item_logit(w["Q"], w["y"], w["map"][w["U"]], w["nq"])
    rows, units = E.covar_targets(w["U"], w["RU"], ~w["map"], min_prior=min_prior)
    f = E.covar_features(w["U"], w["RU"], w["Q"], w["D"], w["y"], il, rows, units, mp["hops"])
    return mp, il, rows, units, f


def base_logit(w, rows, seed):
    rng = np.random.default_rng(seed)
    return E.covar_logit(np.clip(.5 + .3 * (w["y"][rows] - .5) + rng.normal(0, .15, len(rows)), .02, .98))


SEEDS = st.integers(0, 10 ** 6)


@settings(**SET)
@given(SEEDS)
def test_default(seed):
    w = world(seed)
    _, _, rows, _, f = pipeline(w)
    bl = base_logit(w, rows, seed)
    assert E.COVAR_TERM is False and E.FORM_TERM is True and E.COMBINER_D0083 == {"covar": True, "form": False}
    X = E.covar_design(f, bl)
    assert X.shape[1] == 8 and np.array_equal(X, E.covar_design(f, bl, covar=False, form=True))
    old = E.covar_design(f, bl, **E.COMBINER_D0083)
    want = np.column_stack([X[:, :6], f["COVAR"].astype(float), f["ICOVAR"].astype(float)])
    assert old.shape == want.shape and np.array_equal(old, want)


@settings(**SET)
@given(SEEDS)
def test_off(seed):
    w = world(seed)
    _, _, rows, _, f = pipeline(w)
    bl = base_logit(w, rows, seed)
    off = {"covar": E.COVAR_TERM_EARLIER, "form": False}
    X = E.covar_design(f, bl, **off)
    want = np.column_stack([np.ones(len(rows)), f["g"], f["lq"], f["lp"], f["ls"], bl])
    assert X.shape == want.shape and np.array_equal(X, want)
    g = dict(f)
    g["COVAR"] = np.random.default_rng(seed).normal(size=len(rows)).astype(np.float32)
    g["ICOVAR"] = np.ones(len(rows), np.int8)
    g["FORM20"] = g["FORMU"] = np.full(len(rows), np.nan)
    X2 = E.covar_design(g, bl, **off)
    assert np.array_equal(X, X2)
    y = w["y"][rows]
    assert np.array_equal(E.combiner_forecast(X, E.fit_combiner(X, y)), E.combiner_forecast(X2, E.fit_combiner(X2, y)))


@settings(**SET)
@given(SEEDS)
def test_zero(seed):
    w = world(seed)
    _, _, rows, _, f = pipeline(w)
    bl = base_logit(w, rows, seed)
    f = dict(f)
    f["COVAR"] = np.zeros(len(rows), np.float32)
    f["ICOVAR"] = np.zeros(len(rows), np.int8)
    y = w["y"][rows]
    tr = np.random.default_rng(seed + 1).random(len(rows)) < .5
    Xo, Xn = E.covar_design(f, bl, covar=False, form=False), E.covar_design(f, bl, covar=True, form=False)
    bo, bn = E.fit_combiner(Xo[tr], y[tr]), E.fit_combiner(Xn[tr], y[tr])
    assert np.all(bn[-2:] == 0.0)
    lo, ln = E.combiner_ll(Xo[~tr], bo, y[~tr]), E.combiner_ll(Xn[~tr], bn, y[~tr])
    assert np.abs(lo - ln).max() <= 1e-6


@settings(**SET)
@given(SEEDS, st.integers(0, 10 ** 6))
def test_noread(seed, pick):
    w = world(seed)
    mp, il, rows, units, f = pipeline(w)
    if not len(rows):
        return
    j = pick % len(rows)
    r0 = rows[j]
    l = w["U"][r0]
    later = np.flatnonzero((w["U"] == l) & (np.arange(len(w["U"])) >= r0))
    w2 = dict(w)
    rng = np.random.default_rng(pick)
    w2["y"] = w["y"].copy()
    w2["y"][later] = rng.integers(0, 2, len(later))
    w2["RU"] = w["RU"].copy()
    w2["RU"][later[1:]] = w["tags"][rng.integers(0, w["nq"], len(later) - 1)]
    w2["Q"] = w["Q"].copy()
    # the target itself keeps its row, item and unit (it is the question asked); every later row is redrawn
    f2 = E.covar_features(w2["U"], w2["RU"], w2["Q"], w2["D"], w2["y"], il, rows[j:j + 1], units[j:j + 1], mp["hops"])
    for k in ("g", "lq", "lp", "ls", "COVAR", "ICOVAR", "FORM20", "FORMU"):
        assert np.array_equal(f[k][j:j + 1], f2[k]), k


@settings(**SET)
@given(SEEDS)
def test_maponly(seed):
    w = world(seed)
    mp = E.covar_map(w["U"], w["RU"], w["y"], w["map"], w["n"], k=2, min_co=w["min_co"])
    w2 = dict(w)
    ev = ~w["map"][w["U"]]
    w2["y"] = w["y"].copy()
    w2["y"][ev] = np.random.default_rng(seed).integers(0, 2, int(ev.sum()))
    mp2 = E.covar_map(w2["U"], w2["RU"], w2["y"], w2["map"], w2["n"], k=2, min_co=w["min_co"])
    assert np.array_equal(mp["hops"], mp2["hops"])
    assert np.array_equal(np.isnan(mp["C"]), np.isnan(mp2["C"]))
    assert np.array_equal(np.nan_to_num(mp["C"]), np.nan_to_num(mp2["C"]))


@settings(**SET)
@given(SEEDS)
def test_brute(seed):
    w = world(seed)
    mp, il, rows, units, f = pipeline(w)
    U, RU, y = w["U"], w["RU"], w["y"]
    pq = 1 / (1 + np.exp(-il))
    res = y - pq[w["Q"]]
    for j, (r, B) in enumerate(zip(rows, units)):
        assert w["map"][U[r]] == False  # noqa: E712
        assert RU[r, 1] < 0 and RU[r, 0] == B
        prev = np.flatnonzero((U == U[r]) & (np.arange(len(U)) < r))
        assert not np.isin(B, RU[prev]).any() and len(prev) >= 10
        g = res[prev].sum() / (len(prev) + E.COVAR_KAPPA)
        xs = []
        for A in range(w["n"]):
            if mp["hops"][B, A] != 1:
                continue
            on = prev[(RU[prev] == A).any(1)]
            if len(on):
                xs.append(res[on].sum() / (len(on) + E.COVAR_KAPPA) - g)
        assert abs(f["g"][j] - g) <= 1e-9
        assert f["ICOVAR"][j] == (len(xs) > 0)
        assert abs(f["COVAR"][j] - (np.mean(xs) if xs else 0.0)) <= 1e-5
        assert f["lp"][j] == np.log1p(len(prev))


@settings(**SET)
@given(SEEDS)
def test_on(seed):
    w = world(seed)
    _, _, rows, _, f = pipeline(w)
    bl = base_logit(w, rows, seed)
    X = E.covar_design(f, bl, covar=True, form=True)
    assert X.shape[1] == 10
    assert np.array_equal(X[:, :6], E.covar_design(f, bl, covar=False, form=False))
    assert np.array_equal(X[:, 6], f["COVAR"].astype(float)) and np.array_equal(X[:, 7], f["ICOVAR"].astype(float))
    assert np.array_equal(X[:, 8], f["FORM20"]) and np.array_equal(X[:, 9], f["FORMU"])
    assert np.array_equal(X[:, [0, 1, 2, 3, 4, 5, 8, 9]], E.covar_design(f, bl))


SEEN = {"first of a day": 0, "later in a day": 0, "two units just before": 0}


@settings(**SET)
@given(SEEDS)
def test_form_worlds(seed):
    w = world(seed)
    _, il, rows, _, f = pipeline(w)
    U, RU, D = w["U"], w["RU"], w["D"]
    res = w["y"] - (1 / (1 + np.exp(-il)))[w["Q"]]
    for j, r in enumerate(rows):
        prev = np.flatnonzero((U == U[r]) & (np.arange(len(U)) < r))
        if not (D[prev] == D[r]).any():
            SEEN["first of a day"] += 1
            assert f["FORM20"][j] == 0 and f["FORMU"][j] == 0 and f["ls"][j] == 0
            continue
        SEEN["later in a day"] += 1
        last = prev[-20:]
        g = res[prev].sum() / (len(prev) + E.COVAR_KAPPA)
        assert abs(f["FORM20"][j] - res[last].sum() / (len(last) + E.COVAR_KAPPA)) <= 1e-9
        ks = [k for k in RU[prev[-1]] if k >= 0]
        SEEN["two units just before"] += len(ks) > 1
        xs = []
        for A in ks:
            on = prev[(RU[prev] == A).any(1)]
            xs.append(res[on].sum() / (len(on) + E.COVAR_KAPPA) - g)
        assert abs(f["FORMU"][j] - np.mean(xs)) <= 1e-5


def test_form():
    test_form_worlds()
    assert all(SEEN.values()), f"the drawn worlds never held: {SEEN}"


def test_guards():
    w = world(1)
    U = w["U"].copy()
    U[:3] = U[-1]
    for bad in (lambda: E.covar_targets(U, w["RU"], ~w["map"]),
                lambda: E.covar_features(w["U"], w["RU"], w["Q"], w["D"], w["y"], np.zeros(w["nq"]),
                                         np.array([30, 5]), np.array([0, 0]), np.zeros((w["n"], w["n"]), np.int16))):
        try:
            bad()
        except ValueError:
            continue
        raise AssertionError("not refused")


def main():
    failed = []
    for name in TESTS:
        try:
            globals()[name]()
            print(f"PASS  {name}")
        except Exception as ex:  # noqa: BLE001
            failed.append(name)
            print(f"FAIL  {name}: {type(ex).__name__}: {ex}")
    print("ALL PASS" if not failed else f"{len(failed)} FAILED: {', '.join(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
