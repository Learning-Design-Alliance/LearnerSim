"""
A noise-aware emulator for history matching (work queue §4 speed item; PROCESS §9 "Open: an emulator with an explicit
noise term (Gaussian process with a nugget) in place of ridge"). Exploration: compares it with history.py's ridge
emulator on a finished study's own runs; it changes no design and no report.

Model per statistic: y = m(x) + f(x) + e, with x the log-multipliers;
  m  the ridge quadratic of history.py (fitted on the training runs: the GP models what ridge misses);
  f  a zero-mean GP, squared-exponential kernel with one length scale per constant (ARD) and signal variance s²;
  e  noise with variance n² / k_i, k_i the number of seeds averaged at point i (round 1: 1; refocus rounds: 3), so
     single-seed and three-seed points are weighted by what they are.
Hyperparameters (s², n², 18 length scales) by maximising the marginal likelihood (L-BFGS, a few restarts).

Compared on the newest round's held-out points (exactly the points history.py's gate uses):
  R²          held-out, as the gate computes it (≥ .7 trusted);
  coverage    share of held-out points within the 2-SD predictive interval (honest error bars: ≈ .95);
  z-SD        SD of standardised held-out residuals (1 is calibrated; ridge uses one constant error variance).

    HM_STUDY=pc WT_SFX=-pb HM_BASE=wt500-pb-base HM_SPLIT=out/history-split-pc.json HM_SEEDS=0,1,2 python3 hm_gp.py
"""
from __future__ import annotations

import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize

import history as H

FIXED_NOISE = os.environ.get("GP_NOISE", "fit") == "replicates"  # "replicates": nugget = measured seed variance


def seeds_per_point(upto):
    """Seeds averaged at each training and held-out point, in history.load's order."""
    kf, kv = [], []
    for r in range(1, upto + 1):
        dz = json.loads(H.design_file(r).read_text())
        for i, _ in enumerate(dz["mult"]):
            st = H.seed_mean(H.run_tag(r, i))
            if st is None:
                continue
            held = r == upto and i >= dz["n_fit"]
            (kv if held else kf).append(st["_n_seeds"])
    return np.array(kf, float), np.array(kv, float)


def replicate_var(upto, key):
    """Pooled within-point variance of one statistic over the seeds of every multi-seed design point (refocus rounds)."""
    import sensitivity as S
    ss, df = 0.0, 0
    for r in range(2, upto + 1):
        dz = json.loads(H.design_file(r).read_text())
        for i in range(len(dz["mult"])):
            v = [x.get(key) for x in (S.load(H.run_tag(r, i), s) for s in H.SEEDS) if x is not None]
            v = [y for y in v if isinstance(y, (int, float)) and np.isfinite(y)]
            if len(v) >= 2:
                ss += float(np.var(v, ddof=1)) * (len(v) - 1)
                df += len(v) - 1
    return ss / df if df else None


def _k(a, b, ls, s2):
    d = (a[:, None, :] - b[None, :, :]) / ls
    return s2 * np.exp(-0.5 * (d ** 2).sum(-1))


def gp_fit(x, r, k, restarts=3, seed=0, n2_fixed=None):
    """Hyperparameters for residuals r at x (n×d), point seed counts k. Returns (ls, s2, n2). n2_fixed: the per-seed
    noise variance measured from replicate seeds (then only the length scales and s² are fitted)."""
    n, d = x.shape
    sd = float(np.std(r)) or 1.0
    r = r / sd
    rng = np.random.default_rng(seed)

    D2 = (x[:, None, :] - x[None, :, :]) ** 2  # n×n×d squared differences

    nf = None if n2_fixed is None else n2_fixed / sd ** 2

    def nll(p):
        ls, s2, n2 = np.exp(p[:d]), np.exp(p[d]), (np.exp(p[d + 1]) if nf is None else nf)
        Kse = s2 * np.exp(-0.5 * (D2 / ls ** 2).sum(-1))
        K = Kse + np.diag(n2 / k + 1e-8)
        try:
            Lc = np.linalg.cholesky(K)
        except np.linalg.LinAlgError:
            return 1e10, np.zeros_like(p)
        a = np.linalg.solve(Lc.T, np.linalg.solve(Lc, r))
        Ki = np.linalg.solve(Lc.T, np.linalg.solve(Lc, np.eye(n)))
        Wm = Ki - np.outer(a, a)
        g = np.empty_like(p)
        g[:d] = 0.5 * np.einsum("ij,ijk->k", Wm * Kse, D2) / ls ** 2  # d/d log ls_j
        g[d] = 0.5 * np.sum(Wm * Kse)
        g[d + 1] = 0.5 * np.sum(np.diag(Wm) * n2 / k) if nf is None else 0.0
        return float(0.5 * r @ a + np.log(np.diag(Lc)).sum()), g

    span = np.log(x.max(0) - x.min(0) + 1e-9)
    best = None
    for t in range(restarts):
        p0 = np.r_[span + rng.normal(0, .3, d) + (0.0 if t == 0 else rng.normal(0, 1)), np.log(.5), np.log(.5)]
        res = minimize(nll, p0, jac=True, method="L-BFGS-B", bounds=[(-3, 6)] * d + [(-8, 3), (-8, 3)], options={"maxiter": 200})
        if best is None or res.fun < best.fun:
            best = res
    p = best.x
    n2 = float(np.exp(p[d + 1])) if nf is None else nf
    return np.exp(p[:d]), float(np.exp(p[d])) * sd ** 2, n2 * sd ** 2


def gp_predict(x, r, k, xs, ls, s2, n2):
    """Predictive mean and variance of f at xs (the noise of a new single-seed run excluded)."""
    K = _k(x, x, ls, s2) + np.diag(n2 / k + 1e-8)
    Lc = np.linalg.cholesky(K)
    Ks = _k(xs, x, ls, s2)
    a = np.linalg.solve(Lc.T, np.linalg.solve(Lc, r))
    v = np.linalg.solve(Lc, Ks.T)
    return Ks @ a, np.maximum(s2 - (v ** 2).sum(0), 1e-12)


def compare(upto=None, keys=None):
    upto = upto or H.rounds()
    names, hi_box, fx, fs, vx, vs = H.load(upto)
    kf, kv = seeds_per_point(upto)
    bands, mean, sd = H.base_stats()
    rng = np.random.default_rng(1)
    em = H.emulators(fx, fs, vx, vs, bands, rng)  # ridge, exactly as the report fits it
    F, Fv = H.features(np.array(fx)), H.features(np.array(vx))
    X, Xv = np.log(np.array(fx)), np.log(np.array(vx))
    rows = []
    for key in (keys or sorted(em)):
        y = np.array([r.get(key, np.nan) for r in fs], float)
        yv = np.array([r.get(key, np.nan) for r in vs], float)
        ok, okv = np.isfinite(y), np.isfinite(yv)
        if okv.sum() < 10 or np.var(yv[okv]) == 0:
            continue
        coef, mse, r2_ridge = em[key]
        # ridge refitted on training only (the gate's coefficients use training only too)
        coef_t, cv_mse, _ = H.emulate(F[ok], y[ok], rng)
        res_r = yv[okv] - Fv[okv] @ coef_t
        sig_r = np.sqrt(cv_mse + sd.get(key, 0) ** 2 * 0 + 0)  # ridge's error variance (CV), as history.py uses it
        # GP on ridge residuals
        r_tr = y[ok] - F[ok] @ coef_t
        n2_rep = replicate_var(upto, key) if FIXED_NOISE else None
        ls, s2, n2 = gp_fit(X[ok], r_tr, kf[ok], n2_fixed=n2_rep)
        mu, var = gp_predict(X[ok], r_tr, kf[ok], Xv[okv], ls, s2, n2)
        pred_g = Fv[okv] @ coef_t + mu
        res_g = yv[okv] - pred_g
        noise_v = n2 / kv[okv]  # held-out points' own seed noise
        vy = float(np.var(yv[okv]))
        z_r = res_r / np.sqrt(cv_mse)
        z_g = res_g / np.sqrt(var + noise_v)
        rows.append({"key": key, "r2_ridge": 1 - float(np.mean(res_r ** 2)) / vy, "r2_gp": 1 - float(np.mean(res_g ** 2)) / vy,
                     "cov_ridge": float(np.mean(np.abs(z_r) <= 2)), "cov_gp": float(np.mean(np.abs(z_g) <= 2)),
                     "zsd_ridge": float(np.std(z_r)), "zsd_gp": float(np.std(z_g)),
                     "noise_sd_gp": float(np.sqrt(n2)), "seed_sd_base": float(sd.get(key, np.nan)),
                     "top_ls": [names[i] for i in np.argsort(ls)[:3]]})
    return rows


if __name__ == "__main__":
    rows = compare()
    out = H.OUT / f"HM-GP-COMPARE{H.SFX}{'-repnoise' if FIXED_NOISE else ''}.md"
    n = len(rows)
    tr = lambda k: sum(r[k] >= .7 for r in rows)
    L = [f"# Emulator comparison, study {H.STUDY or '(default)'}: ridge vs GP with a seed-count nugget{' fixed at the replicate seed variance' if FIXED_NOISE else ''} (exploration)", "",
         f"Held-out points of the newest round; {n} statistics. Trusted (held-out R² ≥ .7): ridge {tr('r2_ridge')}, "
         f"GP {tr('r2_gp')}. Median 2-SD coverage (≈ .95 is honest): ridge {np.median([r['cov_ridge'] for r in rows]):.2f}, "
         f"GP {np.median([r['cov_gp'] for r in rows]):.2f}. Median z-SD (1 is calibrated): ridge "
         f"{np.median([r['zsd_ridge'] for r in rows]):.2f}, GP {np.median([r['zsd_gp'] for r in rows]):.2f}.", "",
         "| statistic | R² ridge | R² GP | coverage ridge | coverage GP | z-SD ridge | z-SD GP | GP noise SD | base seed SD | shortest length scales |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: -(r["r2_gp"] - r["r2_ridge"])):
        L.append(f"| {r['key']} | {r['r2_ridge']:.2f} | {r['r2_gp']:.2f} | {r['cov_ridge']:.2f} | {r['cov_gp']:.2f} | "
                 f"{r['zsd_ridge']:.2f} | {r['zsd_gp']:.2f} | {r['noise_sd_gp']:.4f} | {r['seed_sd_base']:.4f} | "
                 f"{', '.join(r['top_ls'])} |")
    out.write_text("\n".join(L) + "\n")
    print("\n".join(L[:3]))
