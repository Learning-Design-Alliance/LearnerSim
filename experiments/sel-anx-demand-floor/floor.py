"""Detection floor for the anxiety x item-demand switch (ANX_DEMAND): does PISA 2022's own statistic, read on simulated
test sittings, recover the planted terms with their signs, and read about 0 when they are 0?

    cd model && OMP_NUM_THREADS=1 python3 ../experiments/sel-anx-demand-floor/floor.py [--smoke]

The plan, verdicts and thresholds are fixed in preregistration.md (committed before this script was first run at full
size). Simulation only; no corpus is read.

Design. One world per seed (N 1,500, the release base plus ANX_DEMAND 1), run to school day 170 (late in the first
grade, components 0-3 of each domain taught). Every arm then sits the same 40 fixed maths forms of 40 items (forms
1001-1040, the fresh-item table, constructed response): 2.4 million responses per arm and seed. The arms differ only in
the switch's strengths and are paired: the main stream's draws are the same in every arm (the switch draws only from
its own stream), so arm differences are the terms, not sampling.

The statistic is that of findings.yaml F-pisa-affect (PISA 2022, rescored), on simulated data:
  M1 (answer)    logit P(full credit) ~ 1 + theta + bz + anx + anx x bz     (omissions scored not correct)
  M2 (omission)  logit P(omitted)     ~ 1 + theta + bz + anx + anx x bz
theta is the learner's ability from the sitting's other items (the logit of (correct elsewhere + .5) / (n - 1 + 1)),
z-scored; bz is each item's observed difficulty (the logit of the share not credited, over every learner who met it)
z-scored over every form item of the seed; anx is the trait z-scored. Standard errors are clustered by class within
seed (the school analogue). The study's model also held self-efficacy and belonging; the simulated trait is independent
of every other state, so leaving them out omits no confounder (a limit of the mechanism, not of the read).
CURVE adds anx2 x bz (anx2 = anx^2 - 1). RATIO is the read anx x bz over the planted ANX_DC at a large plant: the term
is planted on each cell's logit, and the read is smaller, because rapid guesses and confusions replace the chance it
moves and because a logit model with ability measured from 39 items is not collapsible (the unmodelled spread in ability
shrinks every coefficient); it would shrink the real statistic too, if the true term sits on each response. CAL plants ANX_DC = -0.0114 / RATIO and
must read inside the study's interval.

Outputs: out/floor.json (per seed and arm: n, coefficients with 95% intervals, the verdicts) and out/formal-screen.json
(SymPy, written by formal_screen.py).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent.parent / "model"
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

SEEDS = (0, 1)  # development seeds (fast_tier.SD_SEEDS)
FORMS = tuple(range(1001, 1041))
N_ITEMS, DAY = 40, 170
STUDY = dict(dc=-0.0114, lo=-0.0159, hi=-0.0068)  # PISA 2022 rescored, anxiety x demand on full credit
OMIT = dict(p=0.0471, o=0.0254, do=0.0009)  # omission rate; anxiety main and x demand on logit omission
ARMS = {
    "NULL": dict(ANX_DC=0.0, ANX_DC2=0.0, ANX_O=0.0, ANX_DO=0.0, ANX_OMIT_P=OMIT["p"]),
    "STUDY": dict(ANX_DC=STUDY["dc"], ANX_DC2=0.0, ANX_O=OMIT["o"], ANX_DO=OMIT["do"], ANX_OMIT_P=OMIT["p"]),
    "BIG": dict(ANX_DC=-0.10, ANX_DC2=0.0, ANX_O=0.0, ANX_DO=0.0, ANX_OMIT_P=OMIT["p"]),
    "OMIT_DO": dict(ANX_DC=0.0, ANX_DC2=0.0, ANX_O=OMIT["o"], ANX_DO=0.03, ANX_OMIT_P=OMIT["p"]),
    "CURVE": dict(ANX_DC=STUDY["dc"], ANX_DC2=0.0087, ANX_O=0.0, ANX_DO=0.0, ANX_OMIT_P=OMIT["p"]),
}


def logit_fit(X, y, grp, iters=25):
    """Logistic regression by IRLS with a cluster-robust (sandwich) covariance; returns coefficients and covariance."""
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        eta = X @ b
        p = 1 / (1 + np.exp(-eta))
        wt = p * (1 - p)
        H = X.T @ (X * wt[:, None])
        step = np.linalg.solve(H, X.T @ (y - p))
        b += step
        if np.abs(step).max() < 1e-10:
            break
    p = 1 / (1 + np.exp(-(X @ b)))
    s = X * (y - p)[:, None]
    _, inv = np.unique(grp, return_inverse=True)
    S = np.zeros((inv.max() + 1, X.shape[1]))
    np.add.at(S, inv, s)
    Hi = np.linalg.inv(X.T @ (X * (p * (1 - p))[:, None]))
    return b, Hi @ (S.T @ S) @ Hi


def z(v):
    return (v - v.mean()) / v.std()


def sit_arm(w0, arm, forms):
    """Every learner sits every form under the arm's strengths; returns the stacked response table."""
    w = W.branch(w0)
    old = {k: getattr(W, k) for k in ("ANX_DEMAND", *arm)}
    try:
        W.ANX_DEMAND = 1
        for k, v in arm.items():
            setattr(W, k, v)
        Y, O, IT = [], [], []
        for j, f in enumerate(forms):
            y, _ = W.test_score(w, W.MATHS, n_items=N_ITEMS, form=f, raw=True)
            Y.append(y)
            O.append(w.anx_omit.copy())
            IT.append(np.broadcast_to(j * N_ITEMS + np.arange(N_ITEMS), y.shape))
        anx = W.anx_trait(w).copy()
    finally:
        for k, v in old.items():
            setattr(W, k, v)
    return np.stack(Y), np.stack(O), np.stack(IT), anx, w.cls.copy()


def design(Y, O, IT, anx, cls, curve=False):
    """Long table and the two models' design matrices."""
    nf, n, ni = Y.shape
    yc = Y.astype(float)
    tot = yc.sum(2, keepdims=True)
    th = np.log((tot - yc + 0.5) / (ni - 1 + 1 - (tot - yc + 0.5)))  # ability from the sitting's other items
    item = IT.reshape(-1)
    share = np.bincount(item, weights=yc.reshape(-1)) / np.bincount(item)
    b_logit = np.log((1 - share + 1e-6) / (share + 1e-6))
    bz_item = z(b_logit)
    a = np.broadcast_to(z(anx)[None, :, None], Y.shape).reshape(-1)
    bz = bz_item[item]
    cols = [np.ones_like(bz), z(th.reshape(-1)), bz, a, a * bz]
    names = ["const", "theta", "bz", "anx", "anx_x_bz"]
    if curve:
        cols.append((a * a - 1) * bz)
        names.append("anx2_x_bz")
    X = np.column_stack(cols)
    grp = np.broadcast_to(cls[None, :, None], Y.shape).reshape(-1)
    return X, names, yc.reshape(-1), O.reshape(-1).astype(float), grp


def read(X, names, y, grp):
    b, V = logit_fit(X, y, grp)
    se = np.sqrt(np.diag(V))
    return {nm: {"coef": float(b[i]), "lo": float(b[i] - 1.96 * se[i]), "hi": float(b[i] + 1.96 * se[i])}
            for i, nm in enumerate(names) if nm != "const"}


def run_seed(seed, forms, n, day):
    W.N_LEARNERS = n
    w0 = W.build(seed)
    for _ in range(day):
        W.school_day(w0)
    res, t0 = {}, time.time()
    arms = dict(ARMS)
    for name, arm in arms.items():
        Y, O, IT, anx, cls = sit_arm(w0, arm, forms)
        X, names, y, o, grp = design(Y, O, IT, anx, cls, curve=(name == "CURVE"))
        res[name] = {"n": int(len(y)), "omission_rate": float(o.mean()), "M1": read(X, names, y, grp)}
        if name != "CURVE":
            res[name]["M2"] = read(X, names, o, grp)
        print(f"seed {seed} {name}: M1 anx_x_bz {res[name]['M1']['anx_x_bz']} ({time.time() - t0:.0f} s)", flush=True)
    ratio = res["BIG"]["M1"]["anx_x_bz"]["coef"] / ARMS["BIG"]["ANX_DC"]
    cal = dict(ARMS["STUDY"], ANX_DC=STUDY["dc"] / ratio)
    Y, O, IT, anx, cls = sit_arm(w0, cal, forms)
    X, names, y, o, grp = design(Y, O, IT, anx, cls)
    res["CAL"] = {"n": int(len(y)), "planted_ANX_DC": cal["ANX_DC"], "M1": read(X, names, y, grp)}
    res["RATIO"] = ratio
    return res


def verdicts(r):
    m = lambda arm, mod, t: r[arm][mod][t]  # noqa: E731
    out = {}
    nul = m("NULL", "M1", "anx_x_bz"), m("NULL", "M2", "anx_x_bz"), m("NULL", "M2", "anx")
    out["NULL"] = ("NULL READS ZERO" if all(c["lo"] < 0 < c["hi"] for c in nul) and abs(nul[0]["coef"]) < 0.005
                   else "FLOOR FAIL: THE NULL WORLD READS A TERM")
    s = m("STUDY", "M1", "anx_x_bz")
    out["ANSWER"] = ("ANSWER CHANNEL RECOVERED WITH ITS SIGN: anxiety x demand below 0" if s["hi"] < 0
                     else "ANSWER CHANNEL NOT RECOVERED AT STUDY SIZE")
    o = m("STUDY", "M2", "anx")
    out["OMIT_MAIN"] = ("OMISSION MAIN RECOVERED WITH ITS SIGN: anxiety raises omission" if o["lo"] > 0
                        else "OMISSION MAIN NOT RECOVERED AT STUDY SIZE")
    d = m("OMIT_DO", "M2", "anx_x_bz")
    out["OMIT_DO"] = ("OMISSION X DEMAND SEEN WITH ITS SIGN" if d["lo"] > 0 else "FLOOR FAIL: OMISSION X DEMAND NOT SEEN")
    c = m("CURVE", "M1", "anx2_x_bz")
    out["CURVE"] = "CURVE RECOVERED WITH ITS SIGN" if c["lo"] > 0 else "CURVE NOT RECOVERED AT STUDY SIZE"
    k = m("CAL", "M1", "anx_x_bz")
    out["CAL"] = ("CALIBRATED PLANT READS IN THE STUDY'S INTERVAL" if STUDY["lo"] <= k["coef"] <= STUDY["hi"]
                  else "CALIBRATED PLANT READS OUTSIDE THE STUDY'S INTERVAL")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="N 200, 4 forms, day 50: code check only, nothing written")
    args = ap.parse_args()
    if args.smoke:
        r = run_seed(0, FORMS[:4], 200, 50)
        print(json.dumps(verdicts(r), indent=1))
        return
    out = {"design": {"seeds": SEEDS, "forms": [FORMS[0], FORMS[-1]], "n_items": N_ITEMS, "day": DAY, "n": 1500,
                      "arms": ARMS, "study": STUDY, "omission": OMIT}, "seeds": {}}
    path = HERE / "out" / "floor.json"
    path.parent.mkdir(exist_ok=True)
    for s in SEEDS:
        r = run_seed(s, FORMS, 1500, DAY)
        out["seeds"][str(s)] = {"reads": r, "verdicts": verdicts(r)}
        path.write_text(json.dumps(out, indent=1) + "\n")  # per seed, so a restart loses at most one seed
    v = [out["seeds"][str(s)]["verdicts"] for s in SEEDS]
    out["verdicts"] = {key: (v[0][key] if all(x[key] == v[0][key] for x in v) else "SPLIT: " + " / ".join(x[key] for x in v))
                       for key in v[0]}
    path.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out["verdicts"], indent=1))


if __name__ == "__main__":
    main()
