#!/usr/bin/env python3
"""E3 notices question difficulties that were fitted on another set of questions (model/e3_item_bank.py).

    python3 checks/test_e3_item_bank.py             # exit 1 if any test fails
    python3 checks/test_e3_item_bank.py --seeds 40  # more made-up question sets, with the gap of each printed

Answers are made up here (3 skills, 8 questions a skill, difficulty SD 1, no world and no corpus):

  RIGHT-SET   fitted on some learners and read on others who answered the same questions, "refuse" lets every seed through,
              also when the learners read are one SD stronger than those fitted
  WRONG-SET   the same answers read with the numbers fitted on another set of questions: refused at every seed, and
              "warn", the default, warns
  UNCHANGED   run_filter's output is the same, byte for byte, under "warn", "refuse" and "off", and calibrate warns of
              nothing while it is still fitting
  HELP        answers given with help do not enter the check
  GAP         (Hypothesis) item_gap is at least 0, does not depend on the order of the answers or on the questions' numbers;
              it is None with too few questions, and an unknown item_check raises
"""
from __future__ import annotations

import argparse
import pickle
import sys
import warnings
from pathlib import Path

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import e3_item_bank as IB  # noqa: E402
import estimator as E  # noqa: E402

K, PER, DAY = 3, 8, 86400.0
TAG = np.repeat(np.arange(K), PER)
RESULTS = []


def check(name, ok, note=""):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}", flush=True)


def answers(rng, b, learners, shift=0.0):
    """Each learner answers every question twice, in a random order, over 12 days."""
    n = K * PER
    skill = shift + .8 * rng.normal(size=(learners, 1)) + .6 * rng.normal(size=(learners, K))
    it = np.concatenate([np.r_[rng.permutation(n), rng.permutation(n)] for _ in range(learners)])
    ln = np.repeat(np.arange(learners), 2 * n)
    y = (rng.random(len(it)) < E.sigmoid(1.2 * (skill[ln, TAG[it]] - b[it]))).astype(int)
    t = np.tile(np.sort(rng.uniform(0, 12, 2 * n)) * DAY, learners)
    z = np.zeros(len(it), int)
    return E.Obs(ln, it, TAG[it], y, t, z.astype(bool), z)


def fitted(seed):
    rng = np.random.default_rng(seed)
    b = rng.normal(0, 1, K * PER)
    m = E.calibrate(answers(rng, b, 250), TAG, np.zeros(K * PER, bool), K, log=lambda *_: None)
    return rng, b, m


def refused(at, m):
    try:
        E.run_filter(at, m, item_check="refuse")
        return False
    except IB.ItemBankMismatch:
        return True


def worlds(seeds, show):
    fits = [fitted(s) for s in range(seeds)]
    right, strong, wrong, warned = [], [], [], []
    for s, (rng, b, m) in enumerate(fits):
        other = fits[(s + 1) % seeds][2]
        at, up = E.Att(answers(rng, b, 150)), E.Att(answers(rng, b, 150, shift=1.0))
        right.append(refused(at, m))
        strong.append(refused(up, m))
        wrong.append(refused(at, other))
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            E.run_filter(at, other)
        warned.append(any(issubclass(x.category, IB.ItemBankWarning) for x in w))
        if show:
            gap = [IB.item_gap(a.i, a.y, E.run_filter(a, q, item_check="off")["P"]) for a, q in ((at, m), (up, m), (at, other))]
            print("   seed", s, "gap: right set %.3f, stronger learners %.3f, another set %.3f" % tuple(gap))
    check("RIGHT-SET", not any(right), f"{seeds} seeds")
    check("RIGHT-SET, stronger learners", not any(strong), f"{seeds} seeds")
    check("WRONG-SET is refused", all(wrong), f"{seeds} seeds")
    check("WRONG-SET warns by default", all(warned), f"{seeds} seeds")
    return fits[0]


def unchanged(fit):
    rng, b, m = fit
    at = E.Att(answers(rng, b, 60))
    out = [pickle.dumps(E.run_filter(at, m, item_check=c)) for c in IB.MODES]
    check("UNCHANGED", out[0] == out[1] == out[2])
    with warnings.catch_warnings():
        warnings.simplefilter("error", IB.ItemBankWarning)
        fitted(99)
    check("UNCHANGED, calibrate is quiet", True)
    ob = answers(rng, b, 150)
    odd = ob.i % 2 == 0                                      # half the questions, answered with help and always right
    ob.y[odd], ob.help[odd] = 1, 1
    gap = E._item_checked
    seen = {}
    real = IB.check
    IB.check = lambda item, y, P, mode: seen.update(items=set(np.asarray(item) % 2)) or None
    try:
        gap({"P": np.full(len(ob), .5)}, E.Att(ob), "refuse")
    finally:
        IB.check = real
    check("HELP", seen["items"] == {1})


@settings(max_examples=100, deadline=None, derandomize=True, database=None)
@given(st.integers(0, 10 ** 6), st.integers(3, 12), st.integers(50, 200))
def gap_property(seed, items, n):
    r = np.random.default_rng(seed)
    it = np.repeat(np.arange(items), n)
    P = r.uniform(.05, .95, len(it))
    y = r.random(len(it)) < np.clip(P + r.normal(0, .2, items)[it], 0, 1)
    g, o, name = IB.item_gap(it, y, P), r.permutation(len(it)), r.permutation(1000)[:items]
    assert g >= 0
    assert abs(IB.item_gap(it[o], y[o], P[o]) - g) < 1e-9
    assert abs(IB.item_gap(name[it], y, P) - g) < 1e-9
    assert IB.item_gap(it[it < 2], y[it < 2], P[it < 2]) is None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--seeds", type=int, default=6)
    a = ap.parse_args()
    unchanged(worlds(a.seeds, a.seeds > 6))
    try:
        gap_property()
        check("GAP", True, "Hypothesis, 100 examples")
    except AssertionError as ex:
        check("GAP", False, str(ex)[:200])
    try:
        IB.check([], [], [], mode="loud")
        check("GAP, unknown mode raises", False)
    except ValueError:
        check("GAP, unknown mode raises", True)
    print(f"{sum(RESULTS)} of {len(RESULTS)} passed")
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
