"""Rule 8 for XFER (out/audit/coupling.md section 2.4: seeds 1-4 at the source dose are owed), on the r5 stack with
CHUNK_1104 on. Day 100 branch; extra practice on B = maths q4 (or A = maths q5) for 48 sessions over 16 weeks (Fuchs:
45-48 sessions over 15-16 weeks; here 3 school days in 5, 6 attempts a session, 80 school days). K55-a = (A | teach B -
control) / (A | teach A - control), band .25-.80; K55-b distant (verbal q5), |.| <= .20; K55-b' same domain no shared
task (maths q7), |.| <= .20; side effects: taught q0-2 and untaught q5-7 theta at day 100. XFER on vs off. Spent seeds.

    python3 traces/k55_xfer.py <seed>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import world as W  # noqa: E402

STACK = dict(V8E2=1, V8E4=1, VALUE_UNITS=1, V8E5=1, V8F=1, V8F_BV=0.0, V8F_BI=0.25, CHUNK_1104=1)


def one(seed, xfer):
    for k, v in STACK.items():
        setattr(W, k, v)
    W.N_LEARNERS, W.XFER = 500, xfer
    w = W.build(seed)
    for _ in range(100):
        W.school_day(w)
    N = W.N_LEARNERS
    every = np.arange(N)
    A, B, A2, A3 = W.comp(W.MATHS, 5), W.comp(W.MATHS, 4), W.comp(W.VERBAL, 5), W.comp(W.MATHS, 7)
    side = {"taught_q0_2": float(w.theta[:, [W.comp(d, q) for d in W.TAUGHT for q in (0, 1, 2)]].mean()),
            "untaught_q5_7": float(w.theta[:, [W.comp(d, q) for d in W.TAUGHT for q in (5, 6, 7)]].mean())}

    def arm(k):
        b = W.branch(w)
        day = [0]

        def unit(x):
            day[0] += 1
            if k is None or day[0] % 5 not in (1, 3, 0):
                return
            for _ in range(6):
                W.attempt(x, every, W.MATHS, np.full(N, k), np.full(N, -1), log=False)
        for _ in range(80):
            W.school_day(b, extra=unit)
        return {"A": float(W.test_score(b, W.MATHS, form=5501, comps=[A]).mean()),
                "A2": float(W.test_score(b, W.VERBAL, form=5502, comps=[A2]).mean()),
                "A3": float(W.test_score(b, W.MATHS, form=5503, comps=[A3]).mean())}
    c, tb, ta = arm(None), arm(B), arm(A)
    den = ta["A"] - c["A"]
    return {**side, "K55a": (tb["A"] - c["A"]) / den, "K55b": (tb["A2"] - c["A2"]) / den,
            "K55b_within": (tb["A3"] - c["A3"]) / den, "teach_A_gain": den}


def main():
    seed = int(sys.argv[1])
    res = {"off": one(seed, 0), "on": one(seed, 1)}
    W.XFER = 0
    print(seed, json.dumps({k: {kk: round(vv, 3) for kk, vv in v.items()} for k, v in res.items()}), flush=True)
    (HERE / "traces" / f"k55_xfer_seed{seed}.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
