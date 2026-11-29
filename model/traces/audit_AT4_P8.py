"""Fresh-eyes audit of levels 1-4 for the two v8h stage-A misses, AT4_r and P8_pre_post (PROCESS 28; the record is
traces/audit_AT4_P8.md). Reads no corpus; spent seeds only (0, 1); one core; tunes nothing.

  python3 traces/audit_AT4_P8.py --planted          # level 3: the statistics on planted cases (numpy only, no model)
  python3 traces/audit_AT4_P8.py --spent            # levels 2-4 on the stage-A outputs already on disk (no run)
  OVERRIDE="<arm>" python3 traces/audit_AT4_P8.py --world base|v8h --seed 0
                                                    # a light run of the main world (school days and the summer
                                                    # decay only, as patterns.main does to w) that measures the
                                                    # instruments: parallel-forms reliability of P8's test at both
                                                    # time points, and r(mindset, .) at day 0, pre and post, observed
                                                    # and latent. Not a scored run: nothing it prints is a verdict.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))


def planted():
    rng = np.random.default_rng(20261105)
    out = {}
    # 1. patterns.corr on a planted r (n 1,500, the model's cohort): r .19 between two unit normals
    import patterns as P
    n, rho = 200_000, 0.19
    x = rng.standard_normal(n)
    y = rho * x + np.sqrt(1 - rho ** 2) * rng.standard_normal(n)
    out["corr_planted_.19"] = P.corr(x, y)
    # 2. attenuation: observed r = latent r * sqrt(rel_x * rel_y). Plant latent .21, rel_x 1 (latent mindset),
    # rel_y .91 (the candidate's test): expect .21 * sqrt(.91) = .200
    t = rng.standard_normal(n)
    m = 0.21 * t + np.sqrt(1 - 0.21 ** 2) * rng.standard_normal(n)
    yobs = t + np.sqrt(1 / 0.91 - 1) * rng.standard_normal(n)
    out["attenuated_planted_expect_.200"] = P.corr(m, yobs)
    # what product of reliabilities turns .19 into .061: (.061 / .19) ** 2
    out["rel_product_needed_.19_to_.061"] = (0.061 / 0.19) ** 2
    # 3. accumulation: achievement A_t = a A_{t-1} + b M + e_t, stationary var 1, equilibrium corr(A, M) = r_eq; start
    # with A_0 independent of M (the harness: mindset drawn independent of attainment) and read corr(A_T, M)
    acc = {}
    for r_eq in (0.19, 0.21):
        for a in (0.80, 0.85, 0.90, 0.95):
            b = r_eq * (1 - a)
            s2 = 1 - a ** 2 - 2 * a * b * r_eq - b ** 2
            M = rng.standard_normal(n)
            A = rng.standard_normal(n)
            for T in (1, 2, 3, 4):
                A = a * A + b * M + np.sqrt(s2) * rng.standard_normal(n)
                acc[f"r_eq{r_eq}_a{a}_T{T}"] = round(P.corr(A, M), 4)
    out["accumulation"] = acc
    # 4. disattenuated pre-post r: plant true stability .90, reliability .91 at both waves -> observed .819; recover .90
    T0 = rng.standard_normal(n)
    T1 = 0.90 * T0 + np.sqrt(1 - 0.81) * rng.standard_normal(n)
    e = np.sqrt(1 / 0.91 - 1)
    X0, X1 = T0 + e * rng.standard_normal(n), T1 + e * rng.standard_normal(n)
    X0b, X1b = T0 + e * rng.standard_normal(n), T1 + e * rng.standard_normal(n)  # parallel forms
    rel0, rel1 = P.corr(X0, X0b), P.corr(X1, X1b)
    out["prepost_obs_expect_.819"] = P.corr(X0, X1)
    out["parallel_rel_expect_.91"] = [rel0, rel1]
    out["prepost_dis_expect_.90"] = P.corr(X0, X1) / np.sqrt(rel0 * rel1)
    out["source_latent_band"] = [0.85 / 0.98, 0.89 / 0.95]
    print(json.dumps(out, indent=1))


def spent():
    out = {}
    for tag in ("base-v8h", "v8h"):
        rows = []
        for s in range(5):
            st = json.loads((HERE / f"out/patterns-v7k-ee-{tag}-seed{s}.json").read_text())["stats"]
            p8, rel = st["P8_pre_post"], st["SIG_retest_r"]
            rows.append({"seed": s, "AT4_r": st["AT4_r"], "P8_pre_post": p8, "SIG_retest_r": rel,
                         "P8_over_retest": p8 / rel})
        out[tag] = rows
    print(json.dumps(out, indent=1))


def world(arm: str, seed: int):
    import patterns as P
    import world as W
    w = W.build(seed)
    mcomp = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
    res = {"arm": arm, "seed": seed}
    x0 = W.test_score(W.branch(w), W.MATHS)
    res["r_mindset_day0_obs"] = P.corr(w.mindset, x0)
    res["r_mindset_day0_theta"] = P.corr(w.mindset, w.theta[:, mcomp].mean(1))
    pre = None
    for day in range(W.SCHOOL_DAYS):
        if day == W.SUMMER_AT:
            res["r_mindset_y1end_theta"] = P.corr(w.mindset, w.theta[:, mcomp].mean(1))
            W.decay_to(w, W.calendar(day))
            pre = W.test_score(w, W.MATHS)
            res["P8_rel_pre"] = P.parallel_rel(w, seed, 0)
            res["r_mindset_pre_obs"] = P.corr(w.mindset, pre)
        W.school_day(w)
    post = W.test_score(w, W.MATHS)
    res["P8_rel_post"] = P.parallel_rel(w, seed, 1)
    res["P8_pre_post"] = P.corr(pre, post)
    res["P8_pre_post_dis"] = res["P8_pre_post"] / np.sqrt(res["P8_rel_pre"] * res["P8_rel_post"])
    res["AT4_r_obs"] = P.corr(w.mindset, post)
    res["AT4_r_dis_post"] = res["AT4_r_obs"] / np.sqrt(res["P8_rel_post"])
    res["r_mindset_end_theta"] = P.corr(w.mindset, w.theta[:, mcomp].mean(1))
    print(json.dumps(res))


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--planted" in a:
        planted()
    elif "--spent" in a:
        spent()
    elif "--world" in a:
        world(a[a.index("--world") + 1], int(a[a.index("--seed") + 1]) if "--seed" in a else 0)
    else:
        print(__doc__)
