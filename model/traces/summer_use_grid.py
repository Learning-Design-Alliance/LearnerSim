"""Rule 8 for SUMMER_USE (out/audit/summer-use.md): on the r5 stack, run to the first summer once per spent seed, then
apply the break on a branch for each (US_RATE, US_G) and compute the calibration rows (SU2, P13) and the counted tests
(SU1, SU3, SU5_true_r) and the guard SU4, as patterns.py computes them (latent maths level; P13 on form 1301).
Feasibility only: spent seeds, N 500, no counted statistic.

    python3 traces/summer_use_grid.py [seed ...]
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
RATES = (0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0)
GAINS = (0.02, 0.05, 0.1, 0.2, 0.4)


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def main():
    seeds = [int(s) for s in sys.argv[1:]] or [0, 1]
    for k, v in STACK.items():
        setattr(W, k, v)
    W.N_LEARNERS = 500
    out = {}
    for seed in seeds:
        w = W.build(seed)
        k0 = W.comp(W.MATHS, 0)
        mc = slice(k0, k0 + W.PER_DOMAIN)
        T0 = w.theta[:, mc].mean(1).copy()
        for _ in range(W.SUMMER_AT):
            W.school_day(w)
        W.decay_to(w, W.calendar(W.SUMMER_AT - 1))  # the last school day; the break starts the next day
        t1 = w.theta[:, mc].mean(1)
        before = W.test_score(W.branch(w), W.MATHS, form=1301)
        for rate in RATES:
            for g in GAINS if rate > 0 else (0.0,):
                b = W.branch(w)
                W.SUMMER_USE, W.US_RATE, W.US_G = int(rate > 0), rate, g
                W.decay_to(b, W.calendar(W.SUMMER_AT))
                W.SUMMER_USE = 0
                t2 = b.theta[:, mc].mean(1)
                after = W.test_score(W.branch(b), W.MATHS, form=1301)
                dy, ds = t1 - T0, t2 - t1
                out[f"{seed}|{rate}|{g}"] = {
                    "P13": float((before.mean() - after.mean()) / before.std(ddof=1)),
                    "SU1": float(ds.std(ddof=1) / t1.std(ddof=1)),
                    "SU2": float((ds > 0).mean()),
                    "SU3": float((ds.std(ddof=1) / (W.SUMMER_DAYS / 30.4)) / (dy.std(ddof=1) / 9.0)),
                    "SU5_true_r": corr(dy, ds),
                    "SU4_home_r2": corr(ds, b.h) ** 2,
                    "no_use": float((b.su_n == 0).mean()) if b.su_n is not None else 1.0,
                }
                print(seed, rate, g, {k: round(v, 3) for k, v in out[f"{seed}|{rate}|{g}"].items()}, flush=True)
    (HERE / "traces" / "summer_use_grid.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
