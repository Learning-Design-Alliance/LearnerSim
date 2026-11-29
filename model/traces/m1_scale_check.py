"""Pre-escalation review checks (memory line, 4 Nov 2026): (1) the year-1 gain in spring-SD units on form 1301 (this
year's components only, upto 4) against a cumulative form (all 8 maths components, upto 7), as NWEA's scale is
cumulative; (2) the source's half-life (Tatel & Ackerman: time to lose half the gain from the pre-instruction level, no
floor) computed for the model: the days of non-use after the summer starts until the population's total maths gain over
theta0 (taught components) halves, under decay_to's rule. Arms: r5 comparator; r5 + M1F + SP_G2 .35 (M1G). Spent seeds,
N 500, expected scores with per-sitting streams (traces/m1s_grid.escore).

    python3 traces/m1_scale_check.py <seed>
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


def gain_halflife(w, comps):
    """Days t of non-use from now until sum(theta(t) - theta0) over comps halves (decay_to's hyperbola above the floor)."""
    th, th0 = w.theta[:, comps], w.theta0[:, comps]
    floor = np.maximum(th0, W.FLOOR_FRAC * w.peak[:, comps])
    lp, hl = w.last_prac[:, comps], w.half[:, comps]
    age = np.maximum(0, w.decay_cal - lp)
    used = lp >= 0
    g0 = (th - th0).sum()
    for t in range(1, 20000):
        f = (1 + age / hl) / (1 + (age + t) / hl)
        tt = np.where(used & (th > floor), floor + (th - floor) * f, th)
        if (tt - th0).sum() <= g0 / 2:
            return t
    return None


def run(seed, m1f, g2):
    for k, v in G.STACK.items():
        setattr(W, k, v)
    W.N_LEARNERS, W.M1F, W.SP_G2 = 500, m1f, g2
    w = W.build(seed)
    k0 = W.comp(W.MATHS, 0)
    e0 = {u: G.escore(w, u) for u in (4, 7)}
    for _ in range(W.SUMMER_AT):
        W.school_day(w)
    W.decay_to(w, W.calendar(W.SUMMER_AT - 1))
    e1 = {u: G.escore(w, u) for u in (4, 7)}
    out = {}
    for u in (4, 7):
        dy = e1[u] - e0[u]
        out[f"form_upto{u}"] = {"E0_mean": float(e0[u].mean()), "E0_sd": float(e0[u].std(ddof=1)),
                                "E1_mean": float(e1[u].mean()), "E1_sd": float(e1[u].std(ddof=1)),
                                "gain_in_spring_sd": float(dy.mean() / e1[u].std(ddof=1)),
                                "gain_sd_over_spring_sd": float(dy.std(ddof=1) / e1[u].std(ddof=1))}
    taught = list(range(k0, k0 + 5))
    pr = w.last_prac[:, taught] >= 0
    out["median_half_param"] = float(np.median(w.half[:, taught][pr]))
    out["gain_halflife_days_no_floor_definition"] = gain_halflife(w, taught)
    return out


def main():
    seed = int(sys.argv[1])
    res = {"comparator": run(seed, 0, 2.0), "M1G": run(seed, 1, 0.35)}
    W.M1F, W.SP_G2 = 0, 2.0
    print(json.dumps(res, indent=1))
    (HERE / "traces" / f"m1_scale_check_seed{seed}.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
