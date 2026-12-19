"""E3's population prior (mu_k, lambda_k, D_k) by marginal maximum likelihood with the items held, the state integrated
by adaptive Gauss-Hermite quadrature over E3's bifactor shape (MML-BF). An option of estimator.calibrate
(stage2="mml"), off by default; calibrate's own stage 2 (e3_core.cells linearised at stage 1's theta_l, then
e3_core.fit_dense) is unchanged and remains the default.

Model (single-component answers, as calibrate's stage 2 uses): learner l, component k, answer r to item i
    eta_r = a_i (mu_k + lambda_k g_l + s_k z_lk + beta x_r - b_i),   g_l ~ N(0, 1), z_lk ~ N(0, 1), D_k = s_k^2,
    P_r = c_i + (d_i - c_i) sigmoid(eta_r).
Items (a, b, c, d) and beta are held. The marginal likelihood integrates g_l per learner and z_lk per (learner,
component) cell. Bifactor dimension reduction (Gibbons & Hedeker 1992): given g, the cells are independent
one-dimensional integrals.

Quadrature (adaptive: Pinheiro & Bates 1995; Rabe-Hesketh, Skrondal & Pickles 2005):
  z: per (cell, g node) the nodes are centred at the conditional mode of z and scaled by its curvature, found afresh by
     NEWTON_Z Newton steps at each E-step;
  g: per learner the nodes are centred and scaled by the previous E-step's posterior mean and sd of g (N(0, 1) at the
     first iteration, with QG0 nodes).
E-step: each cell's weights over its (g node, z node) pairs. M-step: one Fisher-scoring step per component in
(mu_k, lambda_k, s_k) on the expected complete-data log likelihood (a generalised EM step), with fit_dense's own
regularisers, so that a difference from the default stage 2 is the estimator's and not the regulariser's:
lambda_k ~ N(mean lambda over non-thin components, TAU_W^2); D_PSEUDO pseudo-cells pulling D_k toward the median D;
a component with fewer than MIN_CELLS cells takes the pooled lambda, the median D and the median mu; D clipped to
[D_LO, D_HI]. The step monitor and the stopping rule count non-thin components only. The factor-sign anchor (median
lambda > 0) is applied by prior_mml, as calibrate applies it to fit_dense's prior.

Why: the default stage 2 fits the prior to per-cell values linearised at stage 1's theta_l; on static data drawn from
this model with the true items given, that estimator under-reads the general and local shares (a^2 lambda^2, a^2 D),
while the marginal likelihood recovers them (checks/test_e3_mml.py, RECOVERY). Where a corpus's structure departs from
the model (many items per component, items carrying their own bias), the marginal fit at stage 1's items need not
recover its generator either; see estimator.calibrate's docstring for when the option is and is not recommended.

The result does not depend on `workers` (the per-chunk sums are added in chunk order either way).
"""
from __future__ import annotations

import math

import numpy as np

import e3_core as GS

TAU_W, D_PSEUDO, MIN_CELLS, D_LO, D_HI = GS.TAU_W, GS.D_PSEUDO, GS.MIN_CELLS, GS.D_LO, GS.D_HI
ITERS = 60          # EM iterations at most (calibrate's stage 2)
QG, QG0, QZ = 9, 21, 7  # quadrature nodes: g (first iteration QG0), z
NEWTON_Z = 4        # Newton steps for each cell's conditional mode of z
ROWS_PER = 40000    # answers per learner chunk
TOL = 1e-7          # relative change in the marginal log likelihood (with every step under 1e-3) that stops EM
THETA_ITERS = 30    # theta_at's Newton steps


def _gh(n):
    t, w = np.polynomial.hermite_e.hermegauss(n)
    return t, w / w.sum()


def _sig(z):
    return 1.0 / (1.0 + np.exp(-np.clip(z, -35, 35)))


def _lphi(x):
    return -0.5 * x * x - 0.5 * math.log(2 * math.pi)


def theta_at(at, a, b, c, d, beta, iters=THETA_ITERS):
    """Stage 1's theta step (static_items' Newton loop, prior N(0, 2^2)) with the items held at a, b, beta and no
    standardisation, so theta is on the given items' scale. Used when a further cycle starts from fitted items."""
    it, y, l = at.i, at.y, at.l
    ci, di = c[it], d[it]
    th = np.zeros(at.nl)
    for _ in range(iters):
        z = a[it] * (th[l] + beta * at.x - b[it])
        L = 1 / (1 + np.exp(-z))
        P = np.clip(ci + (di - ci) * L, 1e-9, 1 - 1e-9)
        dP = (di - ci) * a[it] * L * (1 - L)
        g = np.bincount(l, (y - P) / (P * (1 - P)) * dP, at.nl) - th / 4.0
        h = np.bincount(l, dP * dP / (P * (1 - P)), at.nl) + 1 / 4.0
        th = th + np.clip(g / h, -2, 2)
    return th


def prepare(l, k, i, y, x, a, b, c, d, beta, K):
    """Rows sorted by (learner, component); cells and learners as contiguous runs."""
    o = np.lexsort((k, l))
    l, k, i, y, x = l[o], k[o], i[o], y[o].astype(float), x[o]
    key = l.astype(np.int64) * (K + 1) + k
    cst = np.r_[True, key[1:] != key[:-1]]
    cell = np.cumsum(cst) - 1
    cell_start = np.flatnonzero(cst)
    cell_l, cell_k = l[cell_start], k[cell_start]
    lst = np.r_[True, cell_l[1:] != cell_l[:-1]]
    _, lidx = np.unique(cell_l, return_inverse=True)
    return {"k": k, "i": i, "x": x, "a": a[i], "off": a[i] * (beta * x - b[i]), "c": c[i], "dc": d[i] - c[i], "y": y,
            "cell": cell,
            "cell_start": cell_start, "cell_k": cell_k, "cell_l": lidx, "lcell_start": np.flatnonzero(lst),
            "nl": int(lidx.max()) + 1, "nc": len(cell_start), "K": K, "n": len(y)}


def _chunks(S, rows_per=ROWS_PER):
    """Learner chunks: (cell range, row range, learner range)."""
    ls = S["lcell_start"]
    ce = np.r_[S["cell_start"], S["n"]]
    out = []
    lbounds = np.r_[ls, S["nc"]]
    j = 0
    while j < len(ls):
        j1 = j + 1
        while j1 < len(ls) and ce[lbounds[j1 + 1]] - ce[lbounds[j]] <= rows_per:
            j1 += 1
        out.append((lbounds[j], lbounds[j1], ce[lbounds[j]], ce[lbounds[j1]], j, j1))
        j = j1
    return out


_W: dict = {}


def _estep(args):
    """One learner chunk's E-step and its M-step sums (S, the parameters and the node sets in _W)."""
    (c0, c1, r0, r1, l0, l1) = args
    S, mu, lam, s, tg, wg, tz, wz, gm, gs, first, newton_z = (_W[k] for k in (
        "S", "mu", "lam", "s", "tg", "wg", "tz", "wz", "gm", "gs", "first", "NEWTON_Z"))
    K = S["K"]
    Qg = len(tg)
    sl = slice(r0, r1)
    kk, ar, off, cr, dcr, y = S["k"][sl], S["a"][sl], S["off"][sl], S["c"][sl], S["dc"][sl], S["y"][sl]
    cell = S["cell"][sl] - c0
    cst = S["cell_start"][c0:c1] - r0                                         # cells are contiguous runs of rows
    cl = S["cell_l"][c0:c1] - l0
    lst = np.r_[0, np.flatnonzero(cl[1:] != cl[:-1]) + 1]                     # learners are contiguous runs of cells
    lm, lsd = (np.zeros(l1 - l0), np.ones(l1 - l0)) if first else (gm[l0:l1], gs[l0:l1])
    G = lm[:, None] + lsd[:, None] * tg[None, :]                              # (nl, Qg)
    lwg = np.log(wg)[None, :] + _lphi(G) - _lphi(tg)[None, :] + np.log(lsd)[:, None]
    Gr = G[cl[cell]]                                                          # (R, Qg)
    base = ar[:, None] * (mu[kk][:, None] + lam[kk][:, None] * Gr) + off[:, None]
    ask = ar * s[kk]
    yb = y[:, None] > 0.5
    zc = np.zeros((c1 - c0, Qg))
    for it in range(newton_z + 1):
        L = _sig(base + ask[:, None] * zc[cell])
        P = np.clip(cr[:, None] + dcr[:, None] * L, 1e-12, 1 - 1e-12)
        dP = dcr[:, None] * L * (1 - L)
        q = dP * dP / (P * (1 - P))
        hz = np.add.reduceat(q * (ask ** 2)[:, None], cst, axis=0) + 1.0
        if it == newton_z:
            break
        e = (y[:, None] - P) / (P * (1 - P)) * dP
        gz = np.add.reduceat(e * ask[:, None], cst, axis=0) - zc
        zc = zc + np.clip(gz / hz, -3, 3)
    zsd = 1.0 / np.sqrt(hz)
    Z = zc[:, :, None] + zsd[:, :, None] * tz[None, None, :]                  # (nc, Qg, Qz)
    lwz = np.log(wz)[None, None, :] + _lphi(Z) - _lphi(tz)[None, None, :] + np.log(zsd)[:, :, None]
    Zr = Z[cell]
    L = _sig(base[:, :, None] + ask[:, None, None] * Zr)
    P = np.clip(cr[:, None, None] + dcr[:, None, None] * L, 1e-12, 1 - 1e-12)
    lp = np.where(yb[:, :, None], np.log(P), np.log(1 - P))
    cll = np.add.reduceat(lp, cst, axis=0) + lwz
    cmax = cll.max(2, keepdims=True)
    cz = np.log(np.exp(cll - cmax).sum(2)) + cmax[:, :, 0]                    # (nc, Qg)
    wcz = np.exp(cll - cz[:, :, None])
    lg = np.add.reduceat(cz, lst, axis=0) + lwg
    lmx = lg.max(1, keepdims=True)
    lmarg = np.log(np.exp(lg - lmx).sum(1)) + lmx[:, 0]
    pg = np.exp(lg - lmarg[:, None])
    m1 = (pg * G).sum(1)
    sd1 = np.sqrt(np.maximum((pg * (G - m1[:, None]) ** 2).sum(1), 1e-6))
    Wr = (pg[cl][:, :, None] * wcz)[cell]                                    # (R, Qg, Qz)
    dPf = dcr[:, None, None] * L * (1 - L)
    ef = Wr * ((y[:, None, None] - P) / (P * (1 - P)) * dPf * ar[:, None, None])
    qf = Wr * (dPf * dPf / (P * (1 - P)) * (ar ** 2)[:, None, None])
    Gx = Gr[:, :, None]
    grad = np.zeros((K, 3))
    info = np.zeros((K, 3, 3))
    e0, eg, ez = ef.sum((1, 2)), (ef * Gx).sum((1, 2)), (ef * Zr).sum((1, 2))
    for u, v_ in enumerate((e0, eg, ez)):
        grad[:, u] = np.bincount(kk, v_, K)
    terms = {(0, 0): qf.sum((1, 2)), (0, 1): (qf * Gx).sum((1, 2)), (0, 2): (qf * Zr).sum((1, 2)),
             (1, 1): (qf * Gx * Gx).sum((1, 2)), (1, 2): (qf * Gx * Zr).sum((1, 2)), (2, 2): (qf * Zr * Zr).sum((1, 2))}
    for (u, v_), t in terms.items():
        h = np.bincount(kk, t, K)
        info[:, u, v_] = h
        info[:, v_, u] = h
    return l0, l1, float(lmarg.sum()), m1, sd1, grad, info


def fit(S, mu, lam, D, iters=ITERS, QG=QG, QG0=QG0, QZ=QZ, NEWTON_Z=NEWTON_Z, rows_per=ROWS_PER, log=None, tol=TOL,
        workers=1):
    """EM from the start (mu, lam, D) on prepare's S. Returns (mu, lam, D, trace of the marginal log likelihood,
    {"g_mean", "g_sd", "iters"}). workers > 1 runs the E-step's learner chunks in forked processes (same result)."""
    K = S["K"]
    mu, lam, s = mu.astype(float).copy(), lam.astype(float).copy(), np.sqrt(D.astype(float))
    n_k = np.bincount(S["cell_k"], None, K)
    thin = n_k < MIN_CELLS
    tz, wz = _gh(QZ)
    gm, gs = np.zeros(S["nl"]), np.ones(S["nl"])
    trace = []
    chunks = _chunks(S, rows_per)
    itn = -1
    for itn in range(iters):
        tg, wg = _gh(QG0 if itn == 0 else QG)
        _W.update(S=S, mu=mu, lam=lam, s=s, tg=tg, wg=wg, tz=tz, wz=wz, gm=gm, gs=gs, first=itn == 0,
                  NEWTON_Z=NEWTON_Z)
        if workers > 1:
            import multiprocessing as mp
            with mp.get_context("fork").Pool(workers) as pool:
                res = pool.map(_estep, chunks, chunksize=1)
        else:
            res = [_estep(c) for c in chunks]
        grad = np.zeros((K, 3))
        info = np.zeros((K, 3, 3))
        ll_tot = 0.0
        gm, gs = gm.copy(), gs.copy()
        for l0, l1, ll, m1, sd1, gr, inf in res:
            gm[l0:l1], gs[l0:l1] = m1, sd1
            grad += gr
            info += inf
            ll_tot += ll
        trace.append(ll_tot)
        # penalties (fit_dense's regularisers)
        lbar = lam[~thin].mean() if (~thin).any() else 0.0
        Dm = float(np.median((s ** 2)[~thin])) if (~thin).any() else float(np.median(s ** 2))
        grad[:, 1] += -(lam - lbar) / TAU_W ** 2
        info[:, 1, 1] += 1 / TAU_W ** 2
        # 0.5 * D_PSEUDO * (-log D - Dm / D) with D = s^2
        grad[:, 2] += 0.5 * D_PSEUDO * (-2 / s + 2 * Dm / s ** 3)
        info[:, 2, 2] += 2 * D_PSEUDO / Dm          # the penalty's curvature at its mode (s^2 = Dm), kept positive
        info[:, 0, 0] += 1e-6
        step = np.linalg.solve(info, grad[..., None])[..., 0]
        step = np.clip(step, -0.5, 0.5)
        step[thin] = 0.0                          # thin components take the pooled values below
        mu, lam, s = mu + step[:, 0], lam + step[:, 1], np.abs(s + step[:, 2])
        s = np.sqrt(np.clip(s ** 2, D_LO, D_HI))
        if (~thin).any():
            lam[thin] = lam[~thin].mean()
            mu[thin] = np.median(mu[~thin])
            s[thin] = math.sqrt(float(np.median((s ** 2)[~thin])))
        if log and (itn % 5 == 4 or itn == iters - 1):
            log(f"      MML iter {itn + 1}: marginal loglik {ll_tot:,.1f}; max step {np.abs(step).max():.4f}")
        if itn > 2 and abs(trace[-1] - trace[-2]) < tol * abs(trace[-1]) and np.abs(step).max() < 1e-3:
            break
    return mu, lam, s ** 2, trace, {"g_mean": gm, "g_sd": gs, "iters": itn + 1}


def prior_mml(at, a, b, c, d, K, beta, start, log=None, workers=1, iters=ITERS):
    """calibrate's stage 2 by MML: the prior on at's (single-component) answers with the items held at (a, b, c, d,
    beta), started from `start` (the default stage 2's prior, fit_dense's output), with the factor-sign anchor.
    Returns (e3_core.Prior dense r = 1, {"iters", "loglik"})."""
    S = prepare(at.l, at.k, at.i, at.y, at.x, a, b, c, d, beta, K)
    mu, lam, D, tr, info = fit(S, start.mu, start.W[:, 0], start.D, iters=iters, log=log, workers=workers)
    if np.median(lam) < 0:
        lam = -lam
    pr = GS.Prior("dense", mu, D, W=lam[:, None].copy(), name="dense r=1 (MML)")
    return pr, {"iters": int(info["iters"]), "loglik": float(tr[-1])}
