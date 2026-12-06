"""Durable-form rivals (DUR_FORM; context-dependent forgetting, 6 Dec 2026): off, decay_to is the release's hyperbolic
form; on, the above-floor gain kept follows the power-law or two-rate closed form, and the loss telescopes, so two calls
of 15 days equal one call of 30.

    python3 checks/test_dur_form.py

Builds one world of N 200 for 40 school days from seed 0 (under a minute), then calls decay_to 30 days on with G9's own
decay held off, so only the component decay acts, and compares theta above the floor with floor + (theta - floor)
k(t_now) / k(t_prev). Prints pass or fail per test and counts only.
"""
import copy
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def decayed(w0, form, steps=(30,)):
    w = copy.deepcopy(w0)
    old_form, old_g9d = W.DUR_FORM, W._g9_decay
    W.DUR_FORM, W._g9_decay = form, (lambda w, cal: None)
    try:
        for s in steps:
            W.decay_to(w, w.decay_cal + s)
    finally:
        W.DUR_FORM, W._g9_decay = old_form, old_g9d
    return w


def kept(form, t, h):
    if form == 1:
        return (1 + t / (W.DUR_PW_C * h)) ** -W.DUR_PW_A
    if form == 2:
        return W.DUR_TR_PHI * np.exp(-t / W.DUR_TR_TAU) + (1 - W.DUR_TR_PHI) / (1 + t / (W.DUR_TR_HX * h))
    return 1 / (1 + t / h)


def main():
    check("the release default is off", W.DUR_FORM == 0)
    w0 = W.build(0)
    for _ in range(40):
        W.school_day(w0)
    used = w0.last_prac >= 0
    cal0, cal1 = w0.decay_cal, w0.decay_cal + 30
    t_prev = np.maximum(0, cal0 - w0.last_prac)
    t_now = np.maximum(0, cal1 - w0.last_prac)
    floor = np.maximum(w0.theta0, W.FLOOR_FRAC * w0.peak)
    above = used & (w0.theta > floor)
    print(f"cells above the floor: {int(above.sum())}")
    check("some cells are above the floor", above.sum() > 100)

    off = decayed(w0, 0)
    ref = copy.deepcopy(w0)
    old = W._g9_decay
    W._g9_decay = lambda w, cal: None
    try:
        W.decay_to(ref, cal1)
    finally:
        W._g9_decay = old
    check("off is the release path, bit for bit", np.array_equal(off.theta, ref.theta) and np.array_equal(off.fam, ref.fam))
    check("dur_kept's form 0 is the hyperbolic form",
          np.allclose(W.dur_kept(t_now, w0.half), 1 / (1 + t_now / w0.half), rtol=0, atol=1e-15))
    for form in (1, 2):
        on = decayed(w0, form)
        want = np.where(above, floor + (w0.theta - floor) * kept(form, t_now, w0.half) / kept(form, t_prev, w0.half),
                        w0.theta)
        check(f"form {form}: theta follows the closed form", np.allclose(on.theta, want, rtol=0, atol=1e-12),
              f"max err {np.abs(on.theta - want).max():.2e}")
        two = decayed(w0, form, steps=(15, 15))
        check(f"form {form}: two 15-day calls equal one 30-day call", np.allclose(two.theta, on.theta, rtol=0, atol=1e-12))
        check(f"form {form}: no cell rises", bool((on.theta <= w0.theta + 1e-12).all()))
        check(f"form {form}: the floor holds", bool((on.theta[above] >= floor[above] - 1e-12).all()))
        check(f"form {form}: familiarity is untouched by the form", np.array_equal(on.fam, off.fam))
    h = 195.0
    check("calibration: power law keeps the hyperbolic share at one year within .01",
          abs(kept(1, 365.0, h) - kept(0, 365.0, h)) < .01, f"{kept(1, 365.0, h):.3f} vs {kept(0, 365.0, h):.3f}")
    check("power law falls faster than hyperbolic at 30 d", kept(1, 30.0, h) < kept(0, 30.0, h) - .1)
    bad = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - bad} passed, {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
