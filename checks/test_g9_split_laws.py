#!/usr/bin/env python3
"""The slow step's split of a loss between the labile and the durable part (G9_GFIX 1, 2, 3; decay_to, _gfix_kept),
against the documented laws, in extended precision.

A component's level theta holds a labile part, lab = G x ret, and a durable part, D = theta - lab. The slow step takes
theta above its floor F from theta to F + (theta - F) f, so theta loses (1 - f)(theta - F). What the labile part keeps:

  1 FACTOR  lab x f (the release). D changes by (1 - f)(lab - (theta - F)): it rises wherever lab > theta - F.
  2 LOSS    lab less the smaller of (1 - f) lab and theta's loss. D never rises.
  3 PROP    lab x (theta after - theta0) / (theta before - theta0), the share kept held in [0, 1]. D - theta0 is
            multiplied by the same share, so D falls where it is above theta0.

Under every form theta moves the same way and cells at or below the floor are left alone. The fast fall (_g9_decay) is
held off, so only the slow step acts. Each law is then checked against three wrong forms, which must fail, and every edge
(lab above and below theta - F, D below theta0, cells at the floor) must be reached.

    python3 checks/test_g9_split_laws.py      # exit 1 if any test fails (Hypothesis, derandomized); builds no world
"""
from __future__ import annotations

import collections
import contextlib
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import world as W  # noqa: E402

SET = settings(max_examples=60, deadline=None, derandomize=True, database=None,
               suppress_health_check=[HealthCheck.too_slow, HealthCheck.data_too_large])
N, LD = 150, np.longdouble
REACH: collections.Counter = collections.Counter()
KEPT = W._gfix_kept


class Cells:
    """n learners with one practised component each, holding what decay_to reads."""

    def __init__(self, seed):
        r = np.random.default_rng(seed)
        col = lambda x: np.asarray(x, float).reshape(N, 1)  # noqa: E731
        self.theta0 = col(r.uniform(0, 1.5, N))
        self.peak = self.theta0 + col(r.uniform(0, 3, N))
        self.theta = self.theta0 + (self.peak - self.theta0) * col(r.uniform(0, 1, N))
        self.half = col(np.exp(r.uniform(np.log(3), np.log(600), N)))
        self.decay_cal = 100
        self.last_prac = col(r.integers(0, 101, N))
        self.g9_ret = col(r.uniform(.01, 1, N))
        gain = self.theta - self.theta0
        self.g9_G = gain * col(r.uniform(0, 1.3, N)) / self.g9_ret  # some a little above the gain: D under theta0
        self.fam, self.fam_peak = np.zeros((N, 1)), np.zeros((N, 1))


@contextlib.contextmanager
def form(k, kept=KEPT):
    old = W.G9_GFIX, W._g9_decay, W._gfix_kept
    W.G9_GFIX, W._g9_decay, W._gfix_kept = k, (lambda w, cal: None), kept
    try:
        yield
    finally:
        W.G9_GFIX, W._g9_decay, W._gfix_kept = old


def law(k, seed, days, kept=KEPT):
    w = Cells(seed)
    th, th0, pk, half, G, ret = (LD(x.copy()) for x in (w.theta, w.theta0, w.peak, w.half, w.g9_G, w.g9_ret))
    t0 = LD(100) - LD(w.last_prac)
    F = np.maximum(th0, LD(W.FLOOR_FRAC) * pk)
    above = th > F
    after = np.where(above, F + (th - F) * (half + t0) / (half + t0 + days), th)
    loss, lab = th - after, G * ret
    if k == 1:
        new = np.where(above, lab * (half + t0) / (half + t0 + days), lab)
    elif k == 2:
        new = lab - np.minimum(np.where(above, lab * days / (half + t0 + days), 0), loss)
    else:
        new = np.where(above, lab * np.clip((after - th0) / np.where(above, th - th0, 1), 0, 1), lab)
    with form(k, kept):
        W.decay_to(w, 100 + days)
    tol = LD(1e-13) * (1 + np.abs(th) + lab)
    got = LD(w.g9_G) * ret
    assert (np.abs(LD(w.theta) - after) <= tol).all(), "theta does not follow the slow step"
    assert (np.abs(got - new) <= tol).all(), ("the labile part is off its law", k, float(np.abs(got - new).max()))
    assert (got <= lab + tol).all() and (got >= 0).all(), "the labile part grew or went below 0"
    D0, D1 = th - lab, LD(w.theta) - got
    if k == 2:
        assert (D1 <= D0 + tol).all(), "LOSS let the durable part rise"
    if k == 3:
        assert (D1 <= D0 + tol)[D0 >= th0].all(), "PROP let a durable part above theta0 rise"
    REACH[f"{k} lab above theta - F"] += int((above & (lab > th - F)).sum())
    REACH[f"{k} lab at most theta - F"] += int((above & (lab <= th - F)).sum())
    REACH[f"{k} D under theta0"] += int((above & (D0 < th0)).sum())
    REACH[f"{k} at or under the floor"] += int((~above).sum())
    if k == 1:
        REACH["1 durable part rose"] += int((D1 > D0 + tol).sum())


@SET
@given(seed=st.integers(0, 10**6), days=st.integers(1, 400), k=st.sampled_from([1, 2, 3]))
def test_law(seed, days, k):
    law(k, seed, days)


@SET
@given(seed=st.integers(0, 10**6), days=st.integers(1, 400), cut=st.integers(1, 399))
def test_no_rise_in_two_calls(seed, days, cut):
    """LOSS: however an idle stretch is cut into calls, the durable part does not rise in any of them."""
    w = Cells(seed)
    with form(2):
        for cal in sorted({100 + min(cut, days), 100 + days}):
            before = w.theta - w.g9_G * w.g9_ret
            W.decay_to(w, cal)
            assert (w.theta - w.g9_G * w.g9_ret <= before + 1e-12).all()


MUTANTS = {2: {"the release's factor": lambda w, f, F: f,
               "nothing taken from G": lambda w, f, F: np.ones_like(f),
               "ret left out": lambda w, f, F: np.where(w.g9_G <= w.theta - F, f,
                                                        1 - (1 - f) * np.maximum(w.theta - F, 0) / np.maximum(w.g9_G, 1e-12))},
           3: {"the release's factor": lambda w, f, F: f,
               "nothing taken from G": lambda w, f, F: np.ones_like(f),
               "share of theta, not of the gain": lambda w, f, F: (F + (w.theta - F) * f) / np.maximum(w.theta, 1e-12)}}


def main():
    bad = 0
    for t in (test_law, test_no_rise_in_two_calls):
        try:
            t()
            print("PASS ", t.__name__)
        except AssertionError as e:
            bad += 1
            print("FAIL ", t.__name__, e)
    for k, ms in MUTANTS.items():
        for name, m in ms.items():
            caught = False
            for s in range(20):
                try:
                    law(k, s, 60, m)
                except AssertionError:
                    caught = True
                    break
            bad += not caught
            print("PASS " if caught else "FAIL ", f"form {k}: the wrong form '{name}' is caught")
    with form(4):
        try:
            W.decay_to(Cells(0), 130)
            bad += 1
            print("FAIL  an unknown form runs")
        except NotImplementedError:
            print("PASS  an unknown form is refused")
    for k, v in sorted(REACH.items()):
        bad += v == 0
        print("PASS " if v else "FAIL ", "reached:", k, v)
    print("failed:", bad)
    return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main())
