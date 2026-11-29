"""Diagnostic trace (David, 4 Nov 2026): where does AT4 = r(mindset, end-of-year-2 maths test) come from, on the base
stack and on v8f r5? Mindset acts only in attribute() (world.py ~2225): it shifts failure attributions from ability to
effort, and an ability attribution then (a) lowers beta by AB_BETA, (b) raises helplessness by HELP_TAU (an effort one
lowers it by EFF_TAU), (c) raises performance-avoidance by AB_PAV, (d) raises next-day quitting by Q_AB. Each arm cuts
one route; "mindset_off" sets MS_W 0 (control: AT4 should be ~0). Also reports r(mindset, value), r(mindset, beta),
r(value, post) and AT4 on the latent maths level (mean theta), to read whether AT4 rides on value copying attainment.
Spent seeds, full size (N 1500); no counted statistic.

    python3 traces/at4_routes.py <stack: base|r5> <seed>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import world as W  # noqa: E402

STACKS = {"base": {}, "r5": dict(V8E2=1, V8E4=1, VALUE_UNITS=1, V8E5=1, V8F=1, V8F_BV=0.0, V8F_BI=0.25)}
ARMS = {"none": {}, "no_beta": {"AB_BETA": 0.0}, "no_helpless": {"HELP_TAU": 0.0, "EFF_TAU": 0.0},
        "no_quit_ab": {"Q_AB": 0.0}, "no_pav": {"AB_PAV": 0.0}, "mindset_off": {"MS_W": 0.0}}


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def main():
    stack, seed = sys.argv[1], int(sys.argv[2])
    keep = {k: getattr(W, k) for a in ARMS.values() for k in a}
    base_flags = {k: getattr(W, k) for k in STACKS["r5"]}
    out = {}
    for arm, over in ARMS.items():
        for k, v in base_flags.items():
            setattr(W, k, v)
        for k, v in STACKS[stack].items():
            setattr(W, k, v)
        for k, v in keep.items():
            setattr(W, k, v)
        for k, v in over.items():
            setattr(W, k, v)
        w = W.build(seed)
        for _ in range(W.SCHOOL_DAYS):
            W.school_day(w)
        post = W.test_score(W.branch(w), W.MATHS)
        k0 = W.comp(W.MATHS, 0)
        lat = w.theta[:, k0:k0 + W.PER_DOMAIN].mean(1)
        ms = w.mindset
        out[arm] = {"AT4_r": corr(ms, post), "AT4_latent": corr(ms, lat), "r_ms_value": corr(ms, w.value[:, W.MATHS]),
                    "r_ms_beta": corr(ms, w.beta[:, W.MATHS]), "r_value_post": corr(w.value[:, W.MATHS], post),
                    "r_beta_post": corr(w.beta[:, W.MATHS], post),
                    "ability_share_fail": float(w.attr_counts[:, W.MATHS, 0, 0].sum() / w.attr_counts[:, W.MATHS, 0].sum())}
        print(stack, seed, arm, {k: round(v, 3) for k, v in out[arm].items()}, flush=True)
    (HERE / "traces" / f"at4_routes_{stack}_seed{seed}.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
