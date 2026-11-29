"""Retention of the year-1 maths gain over non-use from the summer's start (H2 R1 layer 3: 67-75% retained at 1 year,
~50% at 2 years, a floor after 3-6 years), under decay_to's rule, for M1F over SP_G2 and the r5 comparator. Share of
sum(theta - theta0) over the 5 taught components retained after 84, 365 and 730 days. Spent seeds, N 500.

    python3 traces/m1_retention.py <seed>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "traces"))
import world as W  # noqa: E402
import m1s_grid as G  # noqa: E402

ARMS = [("comparator", 0, 2.0), ("M1F SP_G2 2", 1, 2.0), ("M1F SP_G2 .35", 1, 0.35), ("M1F SP_G2 .1", 1, 0.1),
        ("M1F SP_G2 0", 1, 0.0)]


def retained(w, comps, ts):
    th, th0 = w.theta[:, comps], w.theta0[:, comps]
    floor = np.maximum(th0, W.FLOOR_FRAC * w.peak[:, comps])
    lp, hl = w.last_prac[:, comps], w.half[:, comps]
    age = np.maximum(0, w.decay_cal - lp)
    used = lp >= 0
    g0 = (th - th0).sum()
    out = {}
    for t in ts:
        f = (1 + age / hl) / (1 + (age + t) / hl)
        tt = np.where(used & (th > floor), floor + (th - floor) * f, th)
        out[str(t)] = float((tt - th0).sum() / g0)
    out["floor_share"] = float((np.maximum(floor, th0) - th0).sum() / g0)
    return out


def main():
    seed = int(sys.argv[1])
    res = {}
    for name, m1f, g2 in ARMS:
        for k, v in G.STACK.items():
            setattr(W, k, v)
        W.N_LEARNERS, W.M1F, W.SP_G2 = 500, m1f, g2
        w = W.build(seed)
        for _ in range(W.SUMMER_AT):
            W.school_day(w)
        W.decay_to(w, W.calendar(W.SUMMER_AT - 1))
        k0 = W.comp(W.MATHS, 0)
        res[name] = retained(w, list(range(k0, k0 + 5)), (84, 365, 730, 1825))
        print(seed, name, {k: round(v, 3) for k, v in res[name].items()}, flush=True)
    (HERE / "traces" / f"m1_retention_seed{seed}.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
