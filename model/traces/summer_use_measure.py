"""Measurement check for K15's summer statistics (not a real miss? PROCESS section 13): SU1, SU3, SU5_true_r computed on
(a) mean theta over all 8 maths components, (b) the 5 taught in year 1 (what form 1301 tests at the summer), (c) the
expected score on form 1301 (mean of R sittings on branches, upto = the summer's last taught component, day 0 too).
r5 stack, spent seeds, N 500; the calibrated summer_use settings from traces/summer_use_grid.py and no use.

    python3 traces/summer_use_measure.py [seed ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import world as W  # noqa: E402

STACK = dict(V8E2=1, V8E4=1, VALUE_UNITS=1, V8E5=1, V8F=1, V8F_BV=0.0, V8F_BI=0.25)
SETTINGS = ((0.0, 0.0), (4.0, 0.2), (16.0, 0.1))
R = 10


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def escore(w, upto):
    out = []
    for r in range(R):  # sitting r's own stream at every time point (a plain branch repeats one sitting)
        b = W.branch(w)
        b.rng = np.random.default_rng([int(w.seed), 9950, r])
        out.append(W.test_score(b, W.MATHS, form=1301, upto=upto))
    return np.mean(out, axis=0)


def stats(lv0, lv1, lv2):
    dy, ds = lv1 - lv0, lv2 - lv1
    return {"SU1": float(ds.std(ddof=1) / lv1.std(ddof=1)), "SU2": float((ds > 0).mean()),
            "SU3": float((ds.std(ddof=1) / (W.SUMMER_DAYS / 30.4)) / (dy.std(ddof=1) / 9.0)),
            "SU5_true_r": corr(dy, ds), "year_gain_sd_over_level_sd": float(dy.std(ddof=1) / lv1.std(ddof=1)),
            "P13r": float(-ds.mean() / dy.mean())}


def main():
    seeds = [int(s) for s in sys.argv[1:]] or [0, 1]
    for k, v in STACK.items():
        setattr(W, k, v)
    W.N_LEARNERS = 500
    upto = min(W.PER_DOMAIN - 1, W.SUMMER_AT // W.DAYS_PER_COMP)
    k0 = W.comp(W.MATHS, 0)
    allc, taught = slice(k0, k0 + W.PER_DOMAIN), slice(k0, k0 + upto + 1)
    out = {}
    for seed in seeds:
        w = W.build(seed)
        lv0 = {"all8": w.theta[:, allc].mean(1).copy(), "taught5": w.theta[:, taught].mean(1).copy(), "escore": escore(w, upto)}
        for _ in range(W.SUMMER_AT):
            W.school_day(w)
        W.decay_to(w, W.calendar(W.SUMMER_AT - 1))
        lv1 = {"all8": w.theta[:, allc].mean(1).copy(), "taught5": w.theta[:, taught].mean(1).copy(), "escore": escore(w, upto)}
        for rate, g in SETTINGS:
            b = W.branch(w)
            W.SUMMER_USE, W.US_RATE, W.US_G = int(rate > 0), rate, g
            W.decay_to(b, W.calendar(W.SUMMER_AT))
            W.SUMMER_USE = 0
            lv2 = {"all8": b.theta[:, allc].mean(1), "taught5": b.theta[:, taught].mean(1), "escore": escore(b, upto)}
            for m in lv0:
                key = f"{seed}|{rate}|{g}|{m}"
                out[key] = stats(lv0[m], lv1[m], lv2[m])
                print(key, {k: round(v, 3) for k, v in out[key].items()}, flush=True)
    (HERE / "traces" / "summer_use_measure.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
