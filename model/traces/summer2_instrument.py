"""Route 1 for David's memory decision B (4 Nov 2026): read the summer statistics on the SECOND summer, where learners
carry the spread built in year 1. Expected scores (per-sitting streams, traces/m1s_grid.escore) on a cumulative form
(form 1301, upto 7: all 8 maths components) at the start of year 2 (after summer 1), at the end of year 2, and after a
second summer (a branch, decay_to). Reports the prior-spread ratio var(start Y2) / var(year-2 gain) (sources ≈ 3.5,
NWEA, blind review) and the summer targets as the blind review restated them: SU1r = SD(summer change) / SD(year
gain) (.50-.80), SU3 (1.5-2.5), P13r (.05-.35), P13 (report-only), SU5 true r(year gain, change) (−.65 to −.20, readable
only with prior spread) beside r(spring level, change). Arms: r5 comparator, M1F, M1G (M1F + SP_G2 .35). Spent seeds, N 500.

    python3 traces/summer2_instrument.py <seed>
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

ARMS = [("r5", 0, 2.0), ("M1F", 1, 2.0), ("M1G", 1, 0.35)]


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def run(seed, m1f, g2):
    for k, v in G.STACK.items():
        setattr(W, k, v)
    W.N_LEARNERS, W.M1F, W.SP_G2 = 500, m1f, g2
    w = W.build(seed)
    for day in range(W.SCHOOL_DAYS):
        if day == W.SUMMER_AT:
            W.decay_to(w, W.calendar(day))
            e_start2 = G.escore(w, 7)
        W.school_day(w)
    W.decay_to(w, W.calendar(W.SCHOOL_DAYS - 1))
    e_end2 = G.escore(w, 7)
    b = W.branch(w)
    W.decay_to(b, W.calendar(W.SCHOOL_DAYS - 1) + W.SUMMER_DAYS)
    e_after = G.escore(b, 7)
    dy, ds = e_end2 - e_start2, e_after - e_end2
    return {"prior_var_over_gain_var": float(e_start2.var(ddof=1) / dy.var(ddof=1)),
            "start2_sd": float(e_start2.std(ddof=1)), "end2_sd": float(e_end2.std(ddof=1)),
            "gain_sd_over_spring_sd": float(dy.std(ddof=1) / e_end2.std(ddof=1)),
            "SU1r": float(ds.std(ddof=1) / dy.std(ddof=1)),
            "SU3": float((ds.std(ddof=1) / (W.SUMMER_DAYS / 30.4)) / (dy.std(ddof=1) / 9.0)),
            "P13r": float(-ds.mean() / dy.mean()), "P13": float(-ds.mean() / e_end2.std(ddof=1)),
            "SU2": float((ds > 0).mean()), "SU5_true_r": corr(dy, ds), "r_spring_change": corr(e_end2, ds),
            "r_start_gain": corr(e_start2, dy)}


def main():
    seed = int(sys.argv[1])
    res = {}
    for name, m1f, g2 in ARMS:
        res[name] = run(seed, m1f, g2)
        print(seed, name, {k: round(v, 3) for k, v in res[name].items()}, flush=True)
    W.M1F, W.SP_G2 = 0, 2.0
    (HERE / "traces" / f"summer2_instrument_seed{seed}.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
