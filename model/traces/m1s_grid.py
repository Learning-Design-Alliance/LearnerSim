"""Rule 8 for M1F + M1S (memory.md section 12): r5 stack, run to the first summer per (MS_S) setting on a spent seed,
then the summer; K15's statistics on the expected score on form 1301 (per-sitting streams, as patterns.py) and the
median half-life of practised maths components at the summer. Feasibility only, N 500, no counted statistic.

    python3 traces/m1s_grid.py <seed> [MS_S ...]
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
R = 10


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def escore(w, upto):
    out = []
    for r in range(R):
        b = W.branch(w)
        b.rng = np.random.default_rng([int(w.seed), 9950, r])
        out.append(W.test_score(b, W.MATHS, form=1301, upto=upto))
    return np.mean(out, axis=0)


def run(seed, arm, s):
    for k, v in STACK.items():
        setattr(W, k, v)
    W.N_LEARNERS = 500
    W.M1F, W.M1S, W.MS_S = arm[0], arm[1], s
    upto = min(W.PER_DOMAIN - 1, W.SUMMER_AT // W.DAYS_PER_COMP)
    k0 = W.comp(W.MATHS, 0)
    w = W.build(seed)
    e0 = escore(w, upto)
    for _ in range(W.SUMMER_AT):
        W.school_day(w)
    W.decay_to(w, W.calendar(W.SUMMER_AT - 1))
    e1 = escore(w, upto)
    tc = slice(k0, k0 + upto + 1)
    pr = w.last_prac[:, tc] >= 0
    hl = float(np.median(w.half[:, tc][pr]))
    W.decay_to(w, W.calendar(W.SUMMER_AT))
    e2 = escore(w, upto)
    dy, ds = e1 - e0, e2 - e1
    return {"SU1": float(ds.std(ddof=1) / e1.std(ddof=1)), "SU3": float((ds.std(ddof=1) / (W.SUMMER_DAYS / 30.4)) / (dy.std(ddof=1) / 9.0)),
            "SU5_true_r": corr(dy, ds), "P13r": float(-ds.mean() / dy.mean()), "loss_sd": float(-ds.mean() / e1.std(ddof=1)),
            "median_half_days": hl}


def main():
    seed = int(sys.argv[1])
    ss = [float(x) for x in sys.argv[2:]] or [0.17, 0.5, 1.0, 2.0]
    arms = [("comparator", (0, 0), 0.0), ("M1F", (1, 0), 0.0)] + [(f"M1F+M1S s={s}", (1, 1), s) for s in ss]
    out = {}
    for name, arm, s in arms:
        out[name] = run(seed, arm, s)
        print(seed, name, {k: round(v, 3) for k, v in out[name].items()}, flush=True)
    (HERE / "traces" / f"m1s_grid_seed{seed}.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
