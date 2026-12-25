"""
v7b: one cohort through grades 3-8 as three two-grade cycles of `world.py`, branching at grade 7 into a
K-8 track and a middle-school track (PREREGISTRATION.md, v7b; review K5).

    python3 adolescence.py --seed 0

Writes out/adolescence-v7b-seed<seed>.json.

The run sets world.V8_ADOL = 1 (start()). The release settings have the value stack on (V8E2, V8F), and world.py refuses
that stack once adolescence is started unless V8_ADOL is 1, because teacher support would be counted twice (world.py,
the comment above V8_ADOL). With the stack off, as in v7b's own base, V8_ADOL changes nothing. The five checks were
registered against v7b's base: on the release settings this is a run of the script, not that registered reading.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np

import world as W

VERSION = "v7b2" if __import__("os").environ.get("MS_CLASSES") == "random" else "v7b"


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def snapshot(w, grade, form):
    """End-of-grade measures, on a copy so the world's own random stream is untouched."""
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    eff = np.mean([W.effort(b, every, W.MATHS) for _ in range(5)], 0)
    return {"grade": grade, "test": W.test_score(b, W.MATHS, form=form), "value": w.value[:, W.MATHS].copy(),
            "tsup": w.tsup.copy(), "effort": eff, "map": W.goals(w, every, W.MATHS)[:, W.MAP].copy()}


def run_cycle(w, grade0, snaps):
    while w.day < W.SCHOOL_DAYS:
        if w.day == W.SUMMER_AT:
            snaps.append(snapshot(w, grade0, 7200 + grade0))
        W.school_day(w)
    snaps.append(snapshot(w, grade0 + 1, 7200 + grade0 + 1))


def start(seed):
    """The cohort, built, with adolescence started and the value stack in adolescence mode (V8_ADOL 1: support counted once)."""
    W.V8_ADOL = 1
    w = W.build(seed)
    W.start_adolescence(w, seed)
    return w


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    t0 = time.time()
    w = start(args.seed)
    snaps = []
    run_cycle(w, 3, snaps)          # grades 3-4
    W.new_cycle(w)
    run_cycle(w, 5, snaps)          # grades 5-6
    k8, ms = W.branch(w), W.branch(w)
    W.new_cycle(k8)
    W.new_cycle(ms)
    W.to_middle_school(ms, args.seed)
    s_k8, s_ms = [], []
    run_cycle(k8, 7, s_k8)          # grades 7-8
    run_cycle(ms, 7, s_ms)
    by = {s["grade"]: s for s in snaps}
    k = {s["grade"]: s for s in s_k8}
    m = {s["grade"]: s for s in s_ms}
    r = {}
    d = lambda a, b: float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))
    r["AD1_g7"] = d(m[7]["test"], k[7]["test"])
    r["AD1_g8"] = d(m[8]["test"], k[8]["test"])
    g6 = by[6]["test"]
    below = g6 < np.median(g6)
    diff7 = m[7]["test"] - k[7]["test"]  # the same learners on both tracks
    sd7 = k[7]["test"].std(ddof=1)
    r["AD2_below"], r["AD2_above"] = float(diff7[below].mean() / sd7), float(diff7[~below].mean() / sd7)
    r["AD2_ratio"] = float(r["AD2_below"] / r["AD2_above"]) if r["AD2_above"] < 0 else float("nan")
    grades = [3, 4, 5, 6, 7, 8]
    val = np.array([(by.get(g) or k[g])["value"].mean() for g in grades])
    fit = np.polyval(np.polyfit(grades, val, 1), grades)
    r["AD3_linear_share"] = float(1 - ((val - fit) ** 2).sum() / ((val - val.mean()) ** 2).sum())
    r["AD3_value_by_grade"] = [float(v) for v in val]
    r["AD3_value_sd_g3"] = float(by[3]["value"].std())
    dec_k8 = by[6]["value"].mean() - k[8]["value"].mean()
    dec_ms = by[6]["value"].mean() - m[8]["value"].mean()
    r["AD3_ms_over_k8"] = float(dec_ms / dec_k8) if dec_k8 > 0 else float("inf")
    r["AD4_r_g4"] = corr(by[4]["tsup"], by[4]["effort"])
    r["AD4_r_g8_ms"] = corr(m[8]["tsup"], m[8]["effort"])
    r["AD4_diff"] = r["AD4_r_g8_ms"] - r["AD4_r_g4"]
    r["AD5_r"] = corr(w.onset, k[8]["test"])
    r["map_by_grade_k8"] = [float((by.get(g) or k[g])["map"].mean()) for g in grades]
    r["map_g8_ms"] = float(m[8]["map"].mean())
    r["tsup_g8_k8_ms"] = [float(k[8]["tsup"].mean()), float(m[8]["tsup"].mean())]
    checks = {
        "AD1": -0.30 <= r["AD1_g7"] <= -0.10 and r["AD1_g8"] < -0.05,
        "AD2": bool(r["AD2_ratio"] >= 1.3) if np.isfinite(r["AD2_ratio"]) else False,
        "AD3": r["AD3_linear_share"] >= 0.80 and r["AD3_ms_over_k8"] <= 1.5,
        "AD4": r["AD4_diff"] > 0,
        "AD5": abs(r["AD5_r"]) <= 0.10,
    }
    verdict = f"V7B: {sum(checks.values())} OF 5" + (" | failed: " + ", ".join(c for c, v in checks.items() if not v) if not all(checks.values()) else "")
    out = {"version": VERSION, "seed": args.seed, "V8_ADOL": W.V8_ADOL, "seconds": round(time.time() - t0), "verdict": verdict, "checks": checks, "stats": r}
    Path(__file__).with_name("out").joinpath(f"adolescence-{VERSION}-seed{args.seed}.json").write_text(json.dumps(out, indent=1, default=float))
    print(verdict)
    for key, v in r.items():
        print(f"  {key:22s} {v}")


if __name__ == "__main__":
    main()
