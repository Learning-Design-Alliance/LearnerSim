"""Computational lens probe (synthetic only; reads no corpus): can a per-series step-vs-gradual test separate the
classes at short Bernoulli series lengths like XES3G5M's per learner x KC?

Classes (each series n trials, one learner x KC; item difficulty offset per trial ~ N(0, sd_item) on the logit):
  STEP   : logit p = a0 before tau, a1 after (a0 = logit .35, a1 = logit .85), tau ~ U(1, n-1)
  SMOOTH : AFM-like, logit p = a0 + b t with b chosen so p goes .35 -> .85 over the series (gradual)
  R      : smooth latent x_t = t / n read through a steep threshold, p = .35 + .5 sigmoid(12 (x - m)), m ~ U(.2, .8)
Tests:
  BIC    : step model (2 levels + changepoint, 3 params) vs logistic-in-t (2 params); share preferring step
  SG     : Suppes-Ginsberg: among trials before the last error (>= 4 of them), slope of correctness on trial index
           (one-sided, permutation of order within the pre-criterion segment); share with p < .05
"""
import numpy as np

rng = np.random.default_rng(7)
L = lambda p: np.log(p / (1 - p))
S = lambda x: 1 / (1 + np.exp(-x))


def gen(cls, n, sd_item):
    t = np.arange(n)
    if cls == "STEP":
        tau = rng.integers(1, n)
        lg = np.where(t < tau, L(.35), L(.85))
    elif cls == "SMOOTH":
        lg = L(.35) + (L(.85) - L(.35)) * t / (n - 1)
    else:
        m = rng.uniform(.2, .8)
        p = .35 + .5 * S(12 * (t / (n - 1) - m))
        lg = L(p)
    p = S(lg + rng.normal(0, sd_item, n))
    return (rng.random(n) < p).astype(float)


def ll_bern(y, p):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return np.sum(y * np.log(p) + (1 - y) * np.log(1 - p))


def fit_logistic(y):
    t = np.arange(len(y)) / max(1, len(y) - 1)
    best = -1e18
    for a in np.linspace(-3, 3, 25):
        for b in np.linspace(-2, 6, 33):
            best = max(best, ll_bern(y, S(a + b * t)))
    return best


def fit_step(y):
    n = len(y); best = -1e18
    for tau in range(1, n):
        p0 = np.clip(y[:tau].mean(), .02, .98); p1 = np.clip(y[tau:].mean(), .02, .98)
        best = max(best, ll_bern(y[:tau], p0) + ll_bern(y[tau:], p1))
    return best


def sg(y, perms=200):
    errs = np.where(y == 0)[0]
    if len(errs) == 0:
        return None
    pre = y[:errs[-1]]  # trials before the last error
    if len(pre) < 4:
        return None
    t = np.arange(len(pre)); obs = np.corrcoef(t, pre)[0, 1] if pre.std() > 0 else 0
    null = []
    for _ in range(perms):
        q = rng.permutation(pre); null.append(np.corrcoef(t, q)[0, 1] if q.std() > 0 else 0)
    return np.mean(np.array(null) >= obs)


for sd_item in (0.0, 0.8):
    for n in (6, 10, 20, 40):
        row = []
        for cls in ("STEP", "SMOOTH", "R"):
            K = 400
            bic_step = 0; sgp = []; usable = 0
            for _ in range(K):
                y = gen(cls, n, sd_item)
                d = (2 * fit_step(y) - 3 * np.log(n)) - (2 * fit_logistic(y) - 2 * np.log(n))
                bic_step += d > 0
                p = sg(y)
                if p is not None:
                    usable += 1; sgp.append(p < .05)
            row.append(f"{cls}: BIC-step {bic_step / K:.2f}, SG usable {usable / K:.2f}, SG trend {np.mean(sgp) if sgp else float('nan'):.2f}")
        print(f"sd_item {sd_item} n {n:>2} | " + " | ".join(row))
