"""Weighted estimators with replicate-weight variance and multiple-imputation (plausible value) pooling.

Moved here from model/ on 2026-11-04 (a shim stays there), when
became its second user. Used by pisa_targets.py, hsls_targets.py,
hsls_time_targets.py and a separate programme study. Every statistic is computed once per (imputation, weight
column): column 0 is the full analysis weight, the rest are replicates. Sampling variance is
c * sum_r (theta_r - theta_0)^2, with c = 1 / (R (1 - k)^2) for Fay's BRR (PISA: R = 80, k = .5, c = 1/20)
and c = 1/R for plain BRR (HSLS: R = 200). Imputations (PISA plausible values, HSLS theta imputations)
are pooled by Rubin's rules: point = mean over m; total variance = mean sampling variance + (1 + 1/M) x
between-imputation variance. Intervals are normal (df are in the thousands for every pooled estimate here).

TIMSS / PIRLS jackknife repeated replication (JK2), added 2026-11-04 for a separate programme study. Source:
Foy, P., & LaRoche, S. (2020). Estimating standard errors in the TIMSS 2019 results. In M. O. Martin,
M. von Davier & I. V. S. Mullis (Eds.), Methods and Procedures: TIMSS 2019 Technical Report (ch. 14,
pp. 14.1-14.8), TIMSS & PIRLS International Study Center, Boston College
(https://timssandpirls.bc.edu/timss2019/methods/pdf/T19_MP_Ch14-estimating-standard-errors.pdf):
75 sampling zones (JKZONE), two schools per zone (JKREP, the indicator u_hi coded 0/1). Replicate
(h, i) multiplies TOTWGT by k_hi = 2 for students in school i of zone h, 0 for the other school of
zone h, and 1 for every other zone (eq. 14.1-14.2), giving 150 replicates; Var_jrr = 1/2 sum_h sum_i
(t_hi - t_0)^2 (eq. 14.3), i.e. rep_var(est, c=0.5). Plausible values: Var_imp = (6/5) sum (t_m -
t_0)^2 / 4 (eq. 14.5), Var_tot = mean_m Var_jrr(t_m) + Var_imp (eq. 14.6-14.8), which is rubin() with
M = 5. A zone a country did not use gives two replicates equal to the full sample and adds zero.
The TIMSS 2019 User Guide for the International Database (2nd ed., Fishbein, Foy & Yin, 2021, ch. 2,
Exhibit 2.13) names the variables: JKZONE, JKREP, TOTWGT. Checked against Appendix 14A/14C of the
same chapter (every country's mean mathematics proficiency, jackknife sampling variance and
imputation variance) by that study before use.
"""
from __future__ import annotations

import numpy as np

Z95 = 1.959963984540054


def wcorr_reps(X: np.ndarray, W: np.ndarray) -> np.ndarray:
    """Weighted correlation matrices, one per weight column: X (n, k), W (n, R) -> (R, k, k)."""
    s = W.sum(0)
    mu = (W.T @ X) / s[:, None]
    m2 = np.einsum("nr,ni,nj->rij", W, X, X, optimize=True) / s[:, None, None]
    cov = m2 - mu[:, :, None] * mu[:, None, :]
    sd = np.sqrt(np.diagonal(cov, axis1=1, axis2=2))
    return cov / (sd[:, :, None] * sd[:, None, :])


def std_beta(R: np.ndarray, y: int, xs: list[int]) -> np.ndarray:
    """Standardised OLS coefficients of column y on columns xs, from correlation matrices (..., k, k)."""
    Rxx = R[..., xs, :][..., :, xs]
    Rxy = R[..., xs, y]
    return np.linalg.solve(Rxx, Rxy[..., None])[..., 0]


def partial_r(R: np.ndarray, i: int, j: int, given: list[int]) -> np.ndarray:
    """Partial correlation of columns i and j given `given`, from correlation matrices (..., k, k)."""
    idx = [i, j] + list(given)
    P = np.linalg.inv(R[..., idx, :][..., :, idx])
    return -P[..., 0, 1] / np.sqrt(P[..., 0, 0] * P[..., 1, 1])


JK2_C = 0.5
JK2_ZONES = 75


def jk2_weights(w: np.ndarray, jkzone: np.ndarray, jkrep: np.ndarray, zones: int = JK2_ZONES) -> np.ndarray:
    """TIMSS JK2 weights: (n, 1 + 2*zones), column 0 the full weight, then for each zone h the replicate
    keeping JKREP == 0 doubled and JKREP == 1 dropped, then the reverse (Foy & LaRoche 2020, eq. 14.1).
    Use with rep_var(est, JK2_C)."""
    w = np.asarray(w, float)
    z = np.asarray(jkzone).astype(int)
    r = np.asarray(jkrep).astype(int)
    if not np.isin(r, (0, 1)).all():
        raise ValueError("JKREP must be 0 or 1")
    if z.min() < 1 or z.max() > zones:
        raise ValueError(f"JKZONE outside 1..{zones}")
    W = np.repeat(w[:, None], 1 + 2 * zones, axis=1)
    rows = np.arange(len(w))
    for i in (0, 1):
        col = 1 + 2 * (z - 1) + i
        W[rows, col] = w * np.where(r == i, 2.0, 0.0)
    return W


def rep_var(est: np.ndarray, c: float) -> np.ndarray:
    """Replicate variance: est (..., R+1) with the full-weight estimate first."""
    return c * ((est[..., 1:] - est[..., :1]) ** 2).sum(-1)


def rubin(points: np.ndarray, variances: np.ndarray) -> tuple[float, float]:
    """Pool M imputations: returns (point, standard error)."""
    M = len(points)
    q = float(np.mean(points))
    b = float(np.var(points, ddof=1)) if M > 1 else 0.0
    return q, float(np.sqrt(np.mean(variances) + (1 + 1 / M) * b))


def pooled(est_mr: np.ndarray, c: float) -> dict:
    """est_mr (M, R+1): Rubin-pooled point, SE and 95% CI."""
    q, se = rubin(est_mr[:, 0], rep_var(est_mr, c))
    return {"est": q, "se": se, "ci": [q - Z95 * se, q + Z95 * se]}


def wlogit(X: np.ndarray, y: np.ndarray, w: np.ndarray, b0: np.ndarray | None = None,
           iters: int = 50, tol: float = 1e-10) -> np.ndarray:
    """Weighted logistic regression by IRLS; X includes the intercept column."""
    b = np.zeros(X.shape[1]) if b0 is None else b0.copy()
    for _ in range(iters):
        eta = np.clip(X @ b, -30, 30)
        p = 1 / (1 + np.exp(-eta))
        v = w * p * (1 - p)
        H = X.T @ (X * v[:, None])
        g = X.T @ (w * (y - p))
        step = np.linalg.solve(H, g)
        b = b + step
        if np.max(np.abs(step)) < tol:
            break
    return b


def wz(x: np.ndarray, w: np.ndarray) -> np.ndarray:
    """Standardise with the analysis weight."""
    m = np.average(x, weights=w)
    return (x - m) / np.sqrt(np.average((x - m) ** 2, weights=w))


def band_a(point: float, lo: float, hi: float, log: bool = False) -> list[float]:
    """K35/K37 band rule (a): the 95% CI widened outward by half its half-width (x1.5 about the point)."""
    if log:
        p, l, h = np.log(point), np.log(lo), np.log(hi)
        return [float(np.exp(p - 1.5 * (p - l))), float(np.exp(p + 1.5 * (h - p)))]
    return [point - 1.5 * (point - lo), point + 1.5 * (hi - point)]
