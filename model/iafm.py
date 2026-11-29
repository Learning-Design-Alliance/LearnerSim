"""
iAFM harness statistic for the held-out targets C1 and C2 (decision, 5 Nov 2026; effective from the next
registration). Source: Koedinger, K. R., Carvalho, P. F., Liu, R., & McLaughlin, E. A. (2023). An astonishing regularity
in student learning rate. PNAS 120(13), doi:10.1073/pnas.2221311120 (Europe PMC PMC10068755, read in full
with its SI Appendix, 5 Nov 2026).

The source's estimand (SI, "Model notation in R"): per dataset,
    glmer(success ~ opportunity + (opportunity | individual) + (opportunity | KC), family = binomial)
i.e. logit p_ij = (theta + theta_i + beta_k) + (delta + delta_i + gamma_k) T_ik, with T_ik the opportunities student i has
experienced on knowledge component k, correlated student (theta_i, delta_i) and KC (beta_k, gamma_k) random effects, and
"success" = correct on the first attempt without a hint. C1 is the population intercept theta (27-dataset mean 0.501,
95% CI [0.285, 0.718] log odds, below mastery logit(.8) = 1.386); C2 the population rate delta (mean 0.15, 95% CI
[0.08, 0.22]). A KC enters only with at least 10 students having at least two opportunities. The brief that ordered this
calls the rate gamma; the source writes delta for the population rate and gamma_k for the KC deviation, and so does this
file.

What the harness does with the simulator's attempt log (W.logs(w)), every choice made before any model value was read:
- a "dataset" is one taught domain (maths, science, verbal, history); its KCs are that domain's eight components (`comp`
  >= 0, short items). Composite items (comp -1) are neither rows nor opportunities (they pose several components; the
  source's KC models give each step its KCs, but the iAFM fitted here has one KC per row).
- each logged answer is one opportunity; success = `correct` and no hint or bottom-out (`help` == 0). Rapid guesses and
  gaming stay in, as they would in a tutor log.
- T = the learner's earlier logged attempts at that component, from 0 (the source: opportunities "experienced"); each
  learner-component pair keeps its first MAX_OPP = 9 opportunities, the nearest integer to the source's mean
  observations per student-KC pair across the 27 datasets (8.84, SI Table S1). The simulator practises a component for
  months; a straight line in log odds over that span is not what the source fitted.
- the fit is Laplace-approximate maximum likelihood (the mode of the random effects and fixed effects jointly, as lme4's
  nAGQ = 0; the two 2 x 2 covariances, log-Cholesky, maximise the Laplace likelihood by L-BFGS-B). It is not glmer
  (an EM variant gave the same theta and delta to 4 decimals and took 15 times as long); the detection floor below is
  what says it recovers planted values. About 20 s per domain on one core.
- that L-BFGS-B runs on forward differences and stops short of the maximum (by up to 3.8 log-likelihood units on the flight-1 logs), and
  where it stops moves with the maths library's rounding (traces/iafm_determinism.md). exact=True
  (patterns.HARNESS_IAFM_EXACT, staged, off) fits on the exact gradient in the Cholesky factors and polishes by
  Newton, which reaches the maximum and agrees across AVX-512 and AVX2 maths to 4e-10; every stored run used the default.
- the headline keys are the mean over the four taught domains of the per-domain fits (the source's M is a mean over
  datasets); per-domain values and a 20-opportunity sensitivity are printed beside them and decide nothing.

Keys: IAFM_theta and IAFM_theta_below_mastery (C1 size and direction: the same number, two bands), IAFM_delta and
IAFM_delta_positive (C2), IAFM_sd_theta_i and IAFM_sd_delta_i (between-learner SDs, random-effect scale), and diagnostics.

Detection floor (CLAUDE.md; pre-registered here before the first run, 5 Nov 2026): synthetic logs in the simulator's log
shape (1,500 learners, four taught domains of eight components, a component introduced every 45 days, review practice
mixed in, hints and composites present) from a known iAFM, ten seeds per world:
  F1 recovery at the source's values (theta .50, delta .15, SD theta_i .65, SD delta_i .015, SD beta_k .5, SD gamma_k
     .05): |mean theta_hat - .50| <= .05, |mean delta_hat - .15| <= .01, mean SD theta_i hat within 15% of .65;
  F2 tracking: theta_hat follows theta planted at 0 and 1 (each mean within .10), delta_hat follows delta at .05 and .25
     (each within .02);
  F3 power at the source's values: the C1 and C2 direction bands pass in >= 9 of 10 seeds;
  F4 null, no learning (delta 0, SD delta_i 0, SD gamma_k 0): the C2 direction band fails in 10 of 10;
  F5 mastery (theta 1.386): the C1 direction band fails in 10 of 10;
  F6 direction (delta -.10): the C2 direction band fails in 10 of 10 and delta_hat < 0 in 10 of 10.
The floor reads no corpus and no model output; the world is drawn here.

    python3 iafm.py --floor     run the floor; write out/audit/iafm-floor.json; exit 1 if a criterion fails

Standard library, numpy, scipy. Reads nothing unpublished and no corpus.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MASTERY = float(np.log(0.8 / 0.2))  # 1.386: the source's 80% mastery criterion in log odds
MAX_OPP = 9  # nearest integer to SI Table S1's mean Obs/Stu-KC, 8.84
MAX_OPP_SENS = 20
MIN_LEARNERS = 10  # a KC needs >= 10 learners with >= 2 opportunities (source, Methods)
TAUGHT = (0, 1, 2, 3)  # world.MATHS, SCIENCE, VERBAL, HISTORY
PER_DOMAIN = 8  # world.PER_DOMAIN
BANDS = {  # targets.STAGED_HELDOUT_1; repeated here only for the floor's pass/fail counts
    "IAFM_theta": (0.285, 0.718), "IAFM_theta_below_mastery": (float("-inf"), 0.718),
    "IAFM_delta": (0.08, 0.22), "IAFM_delta_positive": (0.08, float("inf"))}


# ---- the data the fit sees -----------------------------------------------------------------------------------------

def prepare(lg: dict, domain: int, max_opp: int = MAX_OPP):
    """Rows of one taught domain: (learner, kc, T, success), in log order, T from 0, capped, KCs filtered."""
    m = (np.asarray(lg["domain"]) == domain) & (np.asarray(lg["comp"]) >= 0)
    rows = np.flatnonzero(m)  # the log is appended in time order
    learner = np.asarray(lg["learner"])[rows].astype(np.int64)
    kc = np.asarray(lg["comp"])[rows].astype(np.int64)
    y = (np.asarray(lg["correct"])[rows].astype(bool) & (np.asarray(lg["help"])[rows] == 0)).astype(float)
    key = learner * 64 + kc
    order = np.argsort(key, kind="stable")
    ks = key[order]
    first = np.r_[True, ks[1:] != ks[:-1]]
    t_sorted = np.arange(len(ks)) - np.maximum.accumulate(np.where(first, np.arange(len(ks)), 0))
    T = np.empty_like(t_sorted)
    T[order] = t_sorted
    keep = T < max_opp
    learner, kc, T, y = learner[keep], kc[keep], T[keep], y[keep]
    ok = [k for k in np.unique(kc) if len(np.unique(learner[(kc == k) & (T >= 1)])) >= MIN_LEARNERS]
    sel = np.isin(kc, ok)
    return learner[sel], kc[sel], T[sel].astype(float), y[sel]


# ---- the fit -------------------------------------------------------------------------------------------------------

def _sig(x):
    return 1.0 / (1.0 + np.exp(-np.clip(x, -35, 35)))


def fit_iafm(learner, kc, T, y, student_slope: bool = True, exact: bool = False) -> dict:
    """Laplace-approximate ML of logit p = theta + delta T + (theta_i + delta_i T) + (beta_k + gamma_k T), student and KC
    effects each N(0, 2 x 2 covariance), as lme4's glmer with nAGQ = 0: the fixed effects and the random effects' mode
    are found together by penalised Newton, and the two covariances (log-Cholesky) maximise the Laplace likelihood
    (L-BFGS-B). student_slope False drops delta_i (AFM). Returns the estimates.

    exact False (the default, and every stored run): L-BFGS-B on forward differences (eps 1e-5) with scipy's default
    tolerances, which stops short of the maximum (traces/iafm_determinism.md: the forward-difference gradient is off by
    h f''/2 ~ 1 on the Cholesky off-diagonals, the outer Hessian's condition is ~1e9, and the stop on relative reduction
    lands wherever rounding steers it). exact True (patterns.HARNESS_IAFM_EXACT, staged): the exact gradient, tight
    tolerances and a Newton polish to the gradient's root, so the fit reaches the maximum and does not depend on the
    maths library's rounding."""
    from scipy.optimize import minimize
    _, s = np.unique(learner, return_inverse=True)
    _, k = np.unique(kc, return_inverse=True)
    ns, nk, n = int(s.max()) + 1, int(k.max()) + 1, len(y)
    ds = 2 if student_slope else 1
    q = 2 + 2 * nk
    T = np.asarray(T, float)
    Zs = np.column_stack([np.ones(n), T])[:, :ds]
    cell = s * nk + k  # learner x KC cell of each row
    T2 = T * T
    st = {"b": np.r_[np.log((y.mean() + 1e-3) / (1 - y.mean() + 1e-3)), np.zeros(q - 1)], "u": np.zeros((ns, ds))}

    def eta_of(b, u):
        e = b[0] + b[1] * T + b[2 + 2 * k] + b[3 + 2 * k] * T + u[s, 0]
        return e + u[s, 1] * T if ds == 2 else e

    def pieces(b, u, Ps, Pk):
        """Gradient and Hessian blocks from learner x KC sums (rows enter only through w, wT, wT^2, r, rT)."""
        e = eta_of(b, u)
        mu = _sig(e)
        w, r = mu * (1 - mu), y - mu
        cs = lambda x: np.bincount(cell, x, ns * nk).reshape(ns, nk)
        M0, M1, M2, R0, R1 = cs(w), cs(w * T), cs(w * T2), cs(r), cs(r * T)
        K0, K1, K2 = M0.sum(0), M1.sum(0), M2.sum(0)  # per KC
        G = np.zeros((q, q))
        G[0, 0], G[0, 1], G[1, 1] = K0.sum(), K1.sum(), K2.sum()
        G[1, 0] = G[0, 1]
        G[0, 2::2], G[0, 3::2], G[1, 2::2], G[1, 3::2] = K0, K1, K1, K2
        G[2::2, 0], G[3::2, 0], G[2::2, 1], G[3::2, 1] = K0, K1, K1, K2
        for j in range(nk):
            G[2 + 2 * j:4 + 2 * j, 2 + 2 * j:4 + 2 * j] = np.array([[K0[j], K1[j]], [K1[j], K2[j]]]) + Pk
        rk0, rk1 = R0.sum(0), R1.sum(0)
        v = b[2:].reshape(nk, 2)
        gg = np.r_[rk0.sum(), rk1.sum(), (np.column_stack([rk0, rk1]) - v @ Pk).ravel()]
        S0, S1, S2 = M0.sum(1), M1.sum(1), M2.sum(1)  # per learner
        B = np.zeros((ns, ds, q))
        B[:, 0, 0], B[:, 0, 1], B[:, 0, 2::2], B[:, 0, 3::2] = S0, S1, M0, M1
        if ds == 2:
            D = np.stack([np.stack([S0, S1], -1), np.stack([S1, S2], -1)], -2) + Ps
            B[:, 1, 0], B[:, 1, 1], B[:, 1, 2::2], B[:, 1, 3::2] = S1, S2, M1, M2
            gs = np.column_stack([R0.sum(1), R1.sum(1)]) - u @ Ps
        else:
            D = S0[:, None, None] + Ps
            gs = R0.sum(1)[:, None] - u @ Ps
        Dinv = np.linalg.inv(D)
        E = np.einsum("ide,ieq->idq", Dinv, B)
        Sc = G - np.einsum("idq,idr->qr", B, E)
        return e, gg, gs, Dinv, E, B, Sc, D

    def objective(b, u, Ps, Pk):
        e = eta_of(b, u)
        v = b[2:].reshape(nk, 2)
        return float((y * e - np.logaddexp(0, e)).sum() - 0.5 * np.einsum("id,de,ie->", u, Ps, u)
                     - 0.5 * np.einsum("kd,de,ke->", v, Pk, v))

    def mode(Ps, Pk):
        b, u = st["b"].copy(), st["u"].copy()
        f = objective(b, u, Ps, Pk)
        for _ in range(100):
            e, gg, gs, Dinv, E, B, Sc, D = pieces(b, u, Ps, Pk)
            h = np.einsum("ide,ie->id", Dinv, gs)
            dg = np.linalg.solve(Sc, gg - np.einsum("idq,id->q", B, h))
            du = h - np.einsum("idq,q->id", E, dg)
            step = 1.0
            while True:
                fn = objective(b + step * dg, u + step * du, Ps, Pk)
                if fn >= f - 1e-10 or step < 1e-6:
                    break
                step /= 2
            b, u = b + step * dg, u + step * du
            small = max(np.abs(step * dg).max(), np.abs(step * du).max()) < 1e-9
            f = fn
            if small:
                break
        st["b"], st["u"] = b, u
        return b, u, f, pieces(b, u, Ps, Pk)

    def covs(x):
        Ls = np.array([[np.exp(x[0]), 0.0], [x[1], np.exp(x[2])]])[:ds, :ds]
        Lk = np.array([[np.exp(x[3]), 0.0], [x[4], np.exp(x[5])]])
        return Ls @ Ls.T, Lk @ Lk.T

    def dcovs(x):
        """d Ss / d x_j and d Sk / d x_j for j = 0..5 (log-Cholesky; zero where a covariance does not use x_j)."""
        Ls = np.array([[np.exp(x[0]), 0.0], [x[1], np.exp(x[2])]])
        Lk = np.array([[np.exp(x[3]), 0.0], [x[4], np.exp(x[5])]])
        unit = lambda i, j, val: np.where(np.arange(4).reshape(2, 2) == 2 * i + j, val, 0.0)
        dL = [unit(0, 0, Ls[0, 0]), unit(1, 0, 1.0), unit(1, 1, Ls[1, 1])]
        dLk = [unit(0, 0, Lk[0, 0]), unit(1, 0, 1.0), unit(1, 1, Lk[1, 1])]
        z2 = np.zeros((2, 2))
        dSs = [(d @ Ls.T + Ls @ d.T)[:ds, :ds] for d in dL] + [z2[:ds, :ds]] * 3
        dSk = [z2] * 3 + [d @ Lk.T + Lk @ d.T for d in dLk]
        return dSs, dSk

    def neg_laplace(x, grad=True):
        """Minus the Laplace log likelihood and its exact gradient in x. The gradient differentiates the mode as well
        (implicit function theorem: d mode / dx = H^-1 d(grad f)/dx) and the log-determinant through the weights
        w = mu(1 - mu) (dw/deta = w(1 - 2 mu)), with the leverages z' H_rr^-1 z of each row; traces/iafm_determinism.md."""
        Ss, Sk = covs(x)
        Ps, Pk = np.linalg.inv(Ss), np.linalg.inv(Sk)
        b, u, f, (e, gg, gs, Dinv, E, B, Sc, D) = mode(Ps, Pk)
        logdet_h = np.linalg.slogdet(D)[1].sum() + np.linalg.slogdet(Sc[2:, 2:])[1]
        ll = f - 0.5 * logdet_h + 0.5 * ns * np.linalg.slogdet(Ps)[1] + 0.5 * nk * np.linalg.slogdet(Pk)[1]
        if not grad:
            return -ll
        Svi = np.linalg.inv(Sc[2:, 2:])  # (H_rr^-1) on the KC effects
        mu = _sig(e)
        wp = mu * (1 - mu) * (1 - 2 * mu)
        Ev = E[:, :, 2:]
        m = Ev[s, 0, :] + (T[:, None] * Ev[s, 1, :] if ds == 2 else 0.0)
        rr = np.arange(n)
        m[rr, 2 * k] -= 1.0
        m[rr, 2 * k + 1] -= T
        hu = Dinv[s, 0, 0] + (2 * T * Dinv[s, 0, 1] + T2 * Dinv[s, 1, 1] if ds == 2 else 0.0)
        c = wp * (hu + np.einsum("rj,jl,rl->r", m, Svi, m))  # dw/deta x leverage
        cT = c * T
        ck0, ck1 = np.bincount(k, c, nk), np.bincount(k, cT, nk)
        rb = np.r_[c.sum(), cT.sum(), np.column_stack([ck0, ck1]).ravel()]
        ru = np.column_stack([np.bincount(s, c, ns), np.bincount(s, cT, ns)])[:, :ds]
        hh = np.einsum("ide,ie->id", Dinv, ru)
        lb = np.linalg.solve(Sc, rb - np.einsum("idq,id->q", B, hh))
        lu = hh - np.einsum("idq,q->id", E, lb)  # lambda = H^-1 X'c
        v, lv = b[2:].reshape(nk, 2), lb[2:].reshape(nk, 2)
        Vsum = Dinv.sum(0) + np.einsum("idj,jl,iel->de", Ev, Svi, Ev)  # sum_i (H_rr^-1) on student i
        Wsum = sum(Svi[2 * j:2 * j + 2, 2 * j:2 * j + 2] for j in range(nk))
        Ms = u.T @ u - ns * Ss + Vsum - u.T @ lu  # d ll = -0.5 tr(dPs Ms) - 0.5 tr(dPk Mk)
        Mk = v.T @ v - nk * Sk + Wsum - v.T @ lv
        g = np.zeros(6)
        for j, (dSs, dSk) in enumerate(zip(*dcovs(x))):
            dPs, dPk = -Ps @ dSs @ Ps, -Pk @ dSk @ Pk
            g[j] = 0.5 * (np.trace(dPs @ Ms) + np.trace(dPk @ Mk))  # minus d ll / dx_j
        return -ll, g

    lo = np.log(1e-4)
    x0 = np.array([np.log(0.5), 0.0, np.log(0.02), np.log(0.5), 0.0, np.log(0.02)])
    bounds = [(lo, 2.0), (-5, 5), (lo, 0.0), (lo, 2.0), (-5, 5), (lo, 0.0)]
    if ds == 1:
        x0[1:3], bounds[1], bounds[2] = 0.0, (0.0, 0.0), (0.0, 0.0)
    if not exact:
        res = minimize(lambda x: neg_laplace(x, grad=False), x0, method="L-BFGS-B", bounds=bounds,
                       options={"maxiter": 200, "eps": 1e-5})
    else:
        res = _exact_optimum(neg_laplace, x0, bounds, minimize)
    Ss, Sk = covs(res.x)
    b, u, f, (e, gg, gs, Dinv, E, B, Sc, D) = mode(np.linalg.inv(Ss), np.linalg.inv(Sk))
    Cg = np.linalg.inv(Sc)
    blup_int = b[0] + u[:, 0]
    return {"theta": float(b[0]), "delta": float(b[1]), "se_theta": float(np.sqrt(Cg[0, 0])),
            "se_delta": float(np.sqrt(Cg[1, 1])),
            "sd_theta_i": float(np.sqrt(Ss[0, 0])), "sd_delta_i": float(np.sqrt(Ss[1, 1])) if ds == 2 else 0.0,
            "sd_beta_k": float(np.sqrt(Sk[0, 0])), "sd_gamma_k": float(np.sqrt(Sk[1, 1])),
            "sd_fitted_intercepts": float(blup_int.std(ddof=1)),  # the source's "SD of student intercepts (theta + theta_i)"
            "laplace_loglik": float(-res.fun), "n_obs": int(n), "n_learners": int(ns), "n_kc": int(nk),
            "evaluations": int(res.nfev), "converged": bool(res.success)}


def _exact_optimum(neg_laplace, x0, bounds, minimize):
    """The maximum of the Laplace likelihood, on the exact gradient, in the Cholesky factors themselves: the diagonal
    entries are optimised directly, not on the log scale fit_iafm writes them in (the same feasible set, lme4's
    choice). On the log scale a variance near zero has a gradient and a curvature that vanish with it (d/dx = l d/dl),
    so the optimiser stops wherever the relative reduction of f falls below its tolerance and rounding decides where
    (traces/iafm_determinism.md). L-BFGS-B with tight tolerances, then Newton on the free parameters (Hessian by
    central differences of the exact gradient, backtracking), to the gradient's root."""
    D = np.array([0, 2, 3, 5])  # the log-diagonal entries of x

    def fy(y):
        x = y.copy()
        x[D] = np.log(y[D])
        f, g = neg_laplace(x)
        g = g.copy()
        g[D] = g[D] / y[D]
        return f, g

    y0 = x0.copy()
    y0[D] = np.exp(x0[D])
    yb = [(np.exp(lo), np.exp(hi)) if j in D else (lo, hi) for j, (lo, hi) in enumerate(bounds)]
    res = minimize(fy, y0, jac=True, method="L-BFGS-B", bounds=yb,
                   options={"maxiter": 1000, "ftol": 1e-15, "gtol": 1e-10})
    y, (fx, gx) = res.x.copy(), fy(res.x)
    lob, hib = np.array([b[0] for b in yb]), np.array([b[1] for b in yb])
    evals = 1
    for _ in range(30):
        free = ~(((y <= lob) & (gx > 0)) | ((y >= hib) & (gx < 0)) | (lob == hib))
        if not free.any():
            break
        idx = np.flatnonzero(free)
        Hy = np.zeros((len(idx), len(idx)))
        for a_, j in enumerate(idx):
            h = 1e-6 * max(1.0, abs(y[j]))
            yp, ym = y.copy(), y.copy()
            yp[j] += h
            ym[j] -= h
            Hy[:, a_] = (fy(yp)[1][idx] - fy(ym)[1][idx]) / (2 * h)
        evals += 2 * len(idx)
        Hy = 0.5 * (Hy + Hy.T)
        stp = np.linalg.solve(Hy, -gx[idx])
        t = 1.0
        while True:  # backtrack until f does not rise beyond its rounding
            yn = y.copy()
            yn[idx] = np.clip(y[idx] + t * stp, lob[idx], hib[idx])
            fn, gn = fy(yn)
            evals += 1
            if fn <= fx + 1e-12 * abs(fx) or t < 1e-6:
                break
            t /= 2
        moved = np.abs(yn - y).max()
        if fn > fx + 1e-12 * abs(fx):
            break
        y, fx, gx = yn, fn, gn
        if moved < 1e-13:
            break
    res.x = y.copy()
    res.x[D] = np.log(y[D])
    res.fun, res.nfev = fx, res.nfev + evals
    return res


def stats_from_log(lg: dict, domains=TAUGHT, prefix: str = "IAFM", sensitivity: bool = True, exact: bool = False) -> dict:
    """The harness keys from an attempt log in the simulator's shape (W.logs(w), or synthetic_logs()). sensitivity adds
    the 20-opportunity refit (diagnostic keys *_cap20); exact is fit_iafm's (off in every stored run)."""
    out, per = {}, {}
    caps = ((MAX_OPP, ""), (MAX_OPP_SENS, f"_cap{MAX_OPP_SENS}")) if sensitivity else ((MAX_OPP, ""),)
    for cap, tag in caps:
        fits = {}
        for d in domains:
            rows = prepare(lg, d, cap)
            if len(rows[0]) and len(np.unique(rows[1])) >= 2:
                fits[d] = fit_iafm(*rows, exact=exact)
        per[tag] = fits
        if not fits:
            continue
        mean = lambda f: float(np.mean([x[f] for x in fits.values()]))
        if tag:
            out[f"{prefix}_theta{tag}"] = mean("theta")
            out[f"{prefix}_delta{tag}"] = mean("delta")
            continue
        out[f"{prefix}_theta"] = out[f"{prefix}_theta_below_mastery"] = mean("theta")
        out[f"{prefix}_delta"] = out[f"{prefix}_delta_positive"] = mean("delta")
        out[f"{prefix}_sd_theta_i"] = mean("sd_theta_i")
        out[f"{prefix}_sd_delta_i"] = mean("sd_delta_i")
        out[f"{prefix}_sd_fitted_intercepts"] = mean("sd_fitted_intercepts")
        out[f"{prefix}_domains"] = len(fits)
        out[f"{prefix}_converged"] = all(x["converged"] for x in fits.values())
        for d, x in fits.items():
            out[f"{prefix}_d{d}_theta"] = x["theta"]
            out[f"{prefix}_d{d}_delta"] = x["delta"]
    return out


# ---- the detection floor -------------------------------------------------------------------------------------------

def synthetic_logs(seed: int, theta=0.5, delta=0.15, sd_ti=0.65, sd_di=0.015, sd_bk=0.5, sd_gk=0.05, n=1500,
                   days=360, per_comp=45) -> dict:
    """An attempt log in W.logs' shape from a known iAFM: each taught domain introduces a component every `per_comp`
    days; each school day every learner answers 2-4 short items per taught domain (70% the newest component, 30% review
    of an earlier one) and one composite item (comp -1) on 10% of days; a quarter of the answers the planted model
    makes wrong ask for a hint first (help 1), and half of those are logged correct after it, which the harness must
    score as errors (the source's rule). Truth: logit p = theta +
    theta_i + beta_k + (delta + delta_i + gamma_k) T, T the learner's earlier short-item answers at the component."""
    rng = np.random.default_rng(seed)
    nd = len(TAUGHT)
    ti = rng.normal(0, sd_ti, n)
    di = rng.normal(0, sd_di, n)
    bk = rng.normal(0, sd_bk, (nd, PER_DOMAIN))
    gk = rng.normal(0, sd_gk, (nd, PER_DOMAIN))
    opp = np.zeros((n, nd, PER_DOMAIN), np.int64)
    cols = {f: [] for f in ("learner", "day", "item", "comp", "hyper", "domain", "correct", "help", "guess", "behav")}
    lid = np.arange(n)
    for day in range(days):
        qcur = min(PER_DOMAIN - 1, day // per_comp)
        for j, d in enumerate(TAUGHT):
            for _ in range(int(rng.integers(2, 5))):
                q = np.where(rng.random(n) < 0.7, qcur, rng.integers(0, qcur + 1, n))
                t = opp[lid, j, q]
                p = _sig(theta + ti + bk[j, q] + (delta + di + gk[j, q]) * t)
                ok = rng.random(n) < p
                hint = ~ok & (rng.random(n) < 0.25)  # a learner about to fail asks; the bottom-out may show the answer
                corr = ok
                opp[lid, j, q] += 1
                for f, v in (("learner", lid), ("day", np.full(n, day)), ("item", q * 10 + rng.integers(0, 10, n)),
                             ("comp", d * PER_DOMAIN + q), ("hyper", np.full(n, -1)), ("domain", np.full(n, d)),
                             ("correct", corr | (hint & (rng.random(n) < 0.5))), ("help", hint.astype(np.int8)),
                             ("guess", np.zeros(n, bool)), ("behav", np.zeros(n, np.int8))):
                    cols[f].append(np.asarray(v))
            comp_day = rng.random(n) < 0.1
            if comp_day.any() and qcur >= 1:  # composite: not a row or an opportunity for the harness
                m = int(comp_day.sum())
                for f, v in (("learner", lid[comp_day]), ("day", np.full(m, day)), ("item", np.full(m, 999)),
                             ("comp", np.full(m, -1)), ("hyper", np.zeros(m)), ("domain", np.full(m, d)),
                             ("correct", rng.random(m) < 0.5), ("help", np.zeros(m, np.int8)),
                             ("guess", np.zeros(m, bool)), ("behav", np.zeros(m, np.int8))):
                    cols[f].append(np.asarray(v))
    return {f: np.concatenate(v) for f, v in cols.items()}


def floor(seeds=range(10), exact: bool = False) -> dict:
    worlds = {
        "F1_source": {},
        "F2_theta0": {"theta": 0.0}, "F2_theta1": {"theta": 1.0},
        "F2_delta05": {"delta": 0.05}, "F2_delta25": {"delta": 0.25},
        "F4_null_no_learning": {"delta": 0.0, "sd_di": 0.0, "sd_gk": 0.0},
        "F5_mastery": {"theta": MASTERY},
        "F6_negative": {"delta": -0.10},
    }
    out = {"generated_by": "iafm.py --floor", "pre_registered": "iafm.py docstring (criteria F1-F6)", "seeds": list(seeds),
           "bands": {k: list(v) for k, v in BANDS.items()}, "worlds": {}}
    inside = lambda k, x: BANDS[k][0] <= x <= BANDS[k][1]
    for name, kw in worlds.items():
        rows = []
        for sd in seeds:
            t0 = time.time()
            st = stats_from_log(synthetic_logs(1000 + sd, **kw), sensitivity=False, exact=exact)
            rows.append({k: v for k, v in st.items() if not re.match(r"IAFM_d\d", k)} | {"seconds": round(time.time() - t0, 1)})
            print(f"{name} seed {sd}: theta {st['IAFM_theta']:.3f} delta {st['IAFM_delta']:.4f} "
                  f"sd_ti {st['IAFM_sd_theta_i']:.3f} sd_di {st['IAFM_sd_delta_i']:.4f}", flush=True)
        col = lambda k: np.array([r[k] for r in rows])
        out["worlds"][name] = {
            "planted": kw, "runs": rows,
            "mean_theta": float(col("IAFM_theta").mean()), "mean_delta": float(col("IAFM_delta").mean()),
            "mean_sd_theta_i": float(col("IAFM_sd_theta_i").mean()), "mean_sd_delta_i": float(col("IAFM_sd_delta_i").mean()),
            "pass": {k: int(sum(inside(k, r[k]) for r in rows)) for k in BANDS},
            "delta_negative": int((col("IAFM_delta") < 0).sum()), "all_converged": bool(all(r["IAFM_converged"] for r in rows))}
    W_ = out["worlds"]
    n = len(list(seeds))
    crit = {
        "F1 theta recovered (|mean - .50| <= .05)": abs(W_["F1_source"]["mean_theta"] - 0.5) <= 0.05,
        "F1 delta recovered (|mean - .15| <= .01)": abs(W_["F1_source"]["mean_delta"] - 0.15) <= 0.01,
        "F1 SD theta_i within 15% of .65": abs(W_["F1_source"]["mean_sd_theta_i"] / 0.65 - 1) <= 0.15,
        "F2 theta 0 tracked (within .10)": abs(W_["F2_theta0"]["mean_theta"]) <= 0.10,
        "F2 theta 1 tracked (within .10)": abs(W_["F2_theta1"]["mean_theta"] - 1.0) <= 0.10,
        "F2 delta .05 tracked (within .02)": abs(W_["F2_delta05"]["mean_delta"] - 0.05) <= 0.02,
        "F2 delta .25 tracked (within .02)": abs(W_["F2_delta25"]["mean_delta"] - 0.25) <= 0.02,
        "F3 C1 dir band passes at the source's values (>= 9/10)": W_["F1_source"]["pass"]["IAFM_theta_below_mastery"] >= 0.9 * n,
        "F3 C2 dir band passes at the source's values (>= 9/10)": W_["F1_source"]["pass"]["IAFM_delta_positive"] >= 0.9 * n,
        "F4 C2 dir band fails with no learning (10/10)": W_["F4_null_no_learning"]["pass"]["IAFM_delta_positive"] == 0,
        "F5 C1 dir band fails at mastery (10/10)": W_["F5_mastery"]["pass"]["IAFM_theta_below_mastery"] == 0,
        "F6 C2 dir band fails with negative learning (10/10)": W_["F6_negative"]["pass"]["IAFM_delta_positive"] == 0,
        "F6 delta_hat < 0 with negative learning (10/10)": W_["F6_negative"]["delta_negative"] == n,
    }
    out["criteria"] = {k: bool(v) for k, v in crit.items()}
    out["verdict"] = "FLOOR MET" if all(crit.values()) else "FLOOR NOT MET"
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--exact", action="store_true", help="the exact fit; writes out/audit/iafm-floor-exact.json")
    a = ap.parse_args(argv)
    if not a.floor:
        ap.print_help()
        return 0
    res = floor(range(a.seeds), exact=a.exact)
    res["exact"] = a.exact
    p = HERE / "out" / "audit" / ("iafm-floor-exact.json" if a.exact else "iafm-floor.json")
    p.write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res["criteria"].items():
        print(f"{'PASS' if v else 'FAIL'}  {k}")
    print(res["verdict"], "->", p.relative_to(HERE))
    return 0 if res["verdict"] == "FLOOR MET" else 1


if __name__ == "__main__":
    sys.exit(main())
